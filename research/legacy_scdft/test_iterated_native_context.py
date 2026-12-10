import array
import contextlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import iterated_native_context as owner
from inverse_material_run import identity


def put(path,values):path.write_bytes(array.array('d',values).tobytes())


class IteratedNativeContextTest(unittest.TestCase):
    def prepare(self,base):
        n=20;oldr=2;rank=5
        paths={name:base/name for name in ('original','view','oldtrials','full','inverse','previous','trials','spectrum')}
        for p in paths.values():p.mkdir()
        for name in ('compact-q.bin','compact-u.bin'):
            put(paths['original']/name,[float(i==k) for k in range(oldr) for i in range(n)])
            extra=paths['oldtrials']/'trial-inputs.bin' if name=='compact-q.bin' else paths['full']/'enrichment-actions.bin'
            put(extra,[float(i==k) for k in range(oldr,rank) for i in range(n)])
            (paths['view']/name).write_bytes((paths['original']/name).read_bytes()+extra.read_bytes())
        put(paths['original']/'compact-state.bin',[0.]*60+[0.]*20+[1.]*20)
        shutil.copy2(paths['original']/'compact-state.bin',paths['view']/'compact-state.bin')
        meta=['compact-defect-state-v1; little-endian binary64 Fortran order','9 11 11 2','1.25','a'*64,'b'*64,'c'*64]
        (paths['original']/'compact-state.meta').write_text('\n'.join(meta)+'\n');meta[1]='9 11 11 5'
        (paths['view']/'compact-state.meta').write_text('\n'.join(meta)+'\n')
        put(paths['inverse']/'enriched-w.bin',[float(i==j) for j in range(rank) for i in range(rank)])
        put(paths['inverse']/'enriched-c.bin',[0.]*(rank*n))
        put(paths['trials']/'trial-inputs.bin',[float(i==k) for k in (17,18,19) for i in range(n)])
        put(paths['previous']/'compact-p.bin',range(oldr*n));put(paths['full']/'enrichment-p.bin',range(3*n))
        tm=base/'trial-manifest';im=base/'inverse-manifest'
        for p in (tm,im):p.write_text('fixture parent')
        (paths['spectrum']/'run-manifest.json').write_text(json.dumps(dict(parent_manifest=str(im),compact=str(paths['view']),reference=str(paths['inverse']))))
        trial=dict(counts=[9,11,5],spectrum=str(paths['spectrum']),compact=str(paths['view']),cwd=str(paths['trials']))
        inv=dict(counts=[9,11,2],compact=str(paths['original']),trials=str(paths['oldtrials']),full=str(paths['full']),cwd=str(paths['inverse']),previous=str(paths['previous']))
        pins={str(p):identity(p) for p in base.rglob('*') if p.is_file()}
        answers=[(trial,dict(extra_columns=3,A_actions_available=False,inverse_adopted=False),pins),(inv,dict(inverse_adopted=False),pins)]
        with patch.object(owner,'accepted',side_effect=answers):m=owner.stage(tm,base/'trial-result',im,base/'inverse-result',base/'context')
        return paths,m

    def test_context_native_reader_roundtrip_and_projection_composition(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve();paths,m=self.prepare(base);root=Path(m['cwd'])
            with contextlib.chdir(root):r=owner.run(root)
            self.assertEqual(r['projection_records_bitwise_equal'],20);self.assertFalse(r['inverse_adopted']);self.assertFalse(r['material_runtime_qualified'])
            expected=b''.join((paths['previous']/'compact-p.bin').read_bytes()[16*j:16*(j+1)]+(paths['full']/'enrichment-p.bin').read_bytes()[24*j:24*(j+1)] for j in range(20))
            self.assertEqual((root/'compact-p.bin').read_bytes(),expected)
            (base/'reader.f90').write_text('''program test
use compact_defect_io
use iso_fortran_env,only:dp=>real64
implicit none
real(dp),allocatable::q(:,:),u(:,:),state(:,:),w(:,:)
character(4096)::root
integer::f
call get_command_argument(1,root)
call read_compact_defect(trim(root),[9,11,11],5,1.25_dp,repeat('a',64),repeat('b',64),repeat('c',64),q,u,state,w)
open(newunit=f,file='echo.bin',status='new',access='stream',form='unformatted');write(f)q,u,state,w;close(f)
end program
''')
            subprocess.run([shutil.which('gfortran'),'-fcheck=all','-ffree-line-length-none',str(owner.RESEARCH/'compact_defect_io.f90'),'reader.f90','-o','reader.x'],cwd=base,check=True,capture_output=True)
            subprocess.run([str(base/'reader.x'),str(root)],cwd=base,check=True,capture_output=True)
            self.assertEqual((base/'echo.bin').read_bytes(),b''.join((root/name).read_bytes() for name in ('compact-q.bin','compact-u.bin','compact-state.bin','compact-w.bin')))

    def test_stale_owner_output_input_and_final_pin_rejection(self):
        for fault in ('cwd','stale','input','final-pin'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                paths,m=self.prepare(Path(directory).resolve());root=Path(m['cwd'])
                if fault=='cwd':
                    with self.assertRaises(ValueError):owner.run(root)
                    continue
                if fault=='stale':(root/'compact-p.bin').write_text('stale')
                if fault=='input':(paths['inverse']/'enriched-w.bin').write_text('stale')
                copy=shutil.copy2
                def copying(source,target):
                    answer=copy(source,target)
                    if fault=='final-pin':(paths['original']/'compact-q.bin').write_text('changed')
                    return answer
                with contextlib.chdir(root),patch.object(owner.shutil,'copy2',side_effect=copying),self.assertRaises(ValueError):owner.run(root)
                self.assertFalse((root/'trial-readback.json').exists())

    def test_projection_final_short_chunk_signed_zero_and_bad_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);n=2051;a=root/'a';b=root/'b';out=root/'out'
            put(a,[-0.,1.]*n);put(b,[2.]*3*n);owner.compose_p(a,b,out,n,2,er=3)
            expected=(array.array('d',[-0.,1.]+[2.]*3).tobytes())*n;self.assertEqual(out.read_bytes(),expected)
            b.write_bytes(b.read_bytes()[:-8])
            with self.assertRaises(ValueError):owner.compose_p(a,b,root/'bad',n,2,er=3)
            self.assertFalse((root/'bad').exists())

    def test_rank_and_unchanged_state_boundaries(self):
        for fault in ('rank','state','meta','basis'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                paths,m=self.prepare(Path(directory).resolve());root=Path(m['cwd'])
                if fault=='rank':m['counts'][2]=64
                else:
                    target=paths['view']/({'state':'compact-state.bin','meta':'compact-state.meta','basis':'compact-q.bin'}[fault])
                    if fault=='meta':target.write_text(target.read_text().replace('1.25','1.5'))
                    else:
                        data=bytearray(target.read_bytes());data[0]^=1;target.write_bytes(data)
                    m['files']=[identity(target) if i['path']==str(target) else i for i in m['files']]
                (root/'run-manifest.json').write_text(json.dumps(m))
                with contextlib.chdir(root),self.assertRaises(ValueError):owner.run(root)
                self.assertFalse((root/'trial-readback.json').exists())
