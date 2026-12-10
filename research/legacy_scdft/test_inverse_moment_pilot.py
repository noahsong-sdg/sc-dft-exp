from array import array
import contextlib
import copy
from fractions import Fraction as F
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm,transpose,diagonal,squared_frobenius
from inverse_material_run import identity
import inverse_moment_pilot as owner


class InverseMomentPilotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.exe=Path(cls.tmp.name)/'interval'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(owner.R/'interval_tile_product.c'),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def fixture(self,base,counts=(2,3)):
        left,right=counts;n=left+right;paths={}
        values=dict(state=[.125]*n+[.1]*n+[.2]*n+[0.]*n+[.5]*n,
                    derivative=[.25]*(2*n),g=[right/8]*left+[left/8]*right,
                    amax=[.125]*n,**{'column-square':[right/64]*left+[left/64]*right})
        for name,data in values.items():
            path=base/(name+'.bin');path.write_bytes(array('d',data).tobytes());paths[name]=str(path)
        upath=base/'u.bin';upath.write_bytes(array('d',[1.]*n).tobytes());umax=[]
        for i in range(2):
            path=base/f'umax{i}.bin';path.write_bytes(array('d',[1.]).tobytes());umax.append(str(path))
        pins=[Path(p) for p in (*paths.values(),*umax,str(upath),str(self.exe))]
        return dict(counts=list(counts),rank=1,paths=paths,umax=umax,upath=str(upath),weight_error=0.,
                    executable=str(self.exe),transforms=[[[1.]],[[1.]]],pins={str(p):identity(p) for p in pins})

    def stage(self,base):
        args=[]
        for name in ('proof-m','proof-r','selection'):
            path=base/(name+'.json');path.write_text('{}');args.append(path)
        return owner.stage(*args,base/'run',native_total_before_s=0,native_cap_s=180)

    def terminal(self,m):
        root=Path(m['cwd']);out=root/'results/moment';out.mkdir(parents=True)
        receipt=dict(status='PASS',exit=0,error=None,cwd=m['cwd'],command=m['command'],guard_source_sha256=m['guard_source_sha256'],
                     continuous_deadline_s=180,wall_s=5,max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
        (out/'receipt.json').write_text(json.dumps(receipt));(out/'console.log').write_text('INVERSE_MOMENT_PILOT_COMPLETE 5\n')
        (root/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
        return out,receipt

    def test_complete_small_dense_io_and_independent_moments(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);root=base/'out';root.mkdir();result=owner.engine(data,root)
            n,left=5,2;a=[[F(1,8) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
            l=mm(a,diagonal([F(1,4)]*n));z=[[F(i<left),F(i>=left)] for i in range(n)]
            v=mm(transpose(z),l);zt=transpose(z);target=dict(projected_square=mm(v,transpose(v)),projected_action=mm(v,z))
            for key in target:
                for i in range(2):
                    for j in range(2):
                        lo,hi=result[key][i][j];self.assertLessEqual(F(lo),target[key][i][j]);self.assertGreaterEqual(F(hi),target[key][i][j])
            lo,hi=result['raw_square'];self.assertLessEqual(F(lo),squared_frobenius(l));self.assertGreaterEqual(F(hi),squared_frobenius(l))
            values=array('d');values.frombytes((root/owner.OUTPUTS[0]).read_bytes())
            for j in range(n):
                for view,exact in enumerate((v,zt)):
                    for i in range(2):
                        lo,hi=values[j*8+view*4+2*i:j*8+view*4+2*i+2]
                        self.assertLessEqual(F(lo),exact[i][j]);self.assertGreaterEqual(F(hi),exact[i][j])
            self.assertEqual(result['exact_entry_controls'],8);self.assertFalse(result['full_input_coverage'])

    def test_limited_both_side_coverage_and_no_full_fit_claim(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base,(257,259));root=base/'out';root.mkdir();result=owner.engine(data,root)
            self.assertEqual(result['completed_input_columns'],512)
            self.assertEqual(result['ranges'],[(0,0,256),(1,257,513)])
            self.assertFalse(result['full_input_coverage']);self.assertFalse(result['material_norm_certified'])

    def test_parent_original_u_is_pinned_and_context_matches(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);native=base/'native.json';native.write_text(json.dumps(dict(upath=data['upath'],counts=data['counts'],rank=1)))
            manifest=base/'proof.json';manifest.write_text(json.dumps(dict(native_manifest=str(native))))
            with patch.object(owner.parent,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                self.assertEqual(owner.parents(manifest,'result','selection')['upath'],data['upath'])
                native.write_text(json.dumps(dict(upath=data['upath'],counts=[3,2],rank=1)))
                with self.assertRaises(ValueError):owner.parents(manifest,'result','selection')
            missing=copy.deepcopy(data);del missing['pins'][data['upath']]
            with patch.object(owner.parent,'parents',return_value=missing),self.assertRaises(ValueError):
                owner.parents(manifest,'result','selection')

    def test_terminal_saved_replay_and_stale_scope_receipt_inputs_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base)
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=self.stage(base);root=Path(m['cwd']);mp=root/'run-manifest.json'
                with contextlib.redirect_stdout(io.StringIO()):owner.run(mp)
                out,receipt=self.terminal(m);good=owner.analyze(mp)
                self.assertEqual(good['independent_persisted_column_checks'],5)
                self.assertEqual(good['independent_exact_entry_controls'],8)
                for change in ('scope','raw-moment','coverage','controls','saved','receipt','guard-source','console','watcher','progress','manifest','input','source','fresh-output'):
                    target=None;before=None
                    try:
                        if change in ('scope','raw-moment','coverage','controls'):
                            target=root/'moment-result.json';before=target.read_bytes();bad=json.loads(before)
                            if change=='scope':bad['full_input_coverage']=True
                            if change=='raw-moment':bad['raw_square'][1]+=1
                            if change=='coverage':bad['completed_input_columns']=4
                            if change=='controls':bad['exact_entry_controls']=0
                            target.write_text(json.dumps(bad))
                        elif change=='saved':
                            target=root/'moment-columns.bin';before=target.read_bytes();bad=array('d');bad.frombytes(before);bad[0]+=1;target.write_bytes(bad.tobytes())
                        elif change=='receipt':
                            target=out/'receipt.json';before=target.read_bytes();bad=dict(receipt);bad['status']='FAIL';target.write_text(json.dumps(bad))
                        elif change=='guard-source':
                            target=out/'receipt.json';before=target.read_bytes();bad=dict(receipt);bad['guard_source_sha256']='0'*64;target.write_text(json.dumps(bad))
                        elif change=='console':target=out/'console.log';before=target.read_bytes();target.write_text('wrong\n')
                        elif change=='watcher':target=root/'campaign_launch_watch.json';before=target.read_bytes();target.write_text('{"phase":"running"}')
                        elif change=='progress':target=root/'moment-progress.jsonl';before=target.read_bytes();target.write_bytes(before.splitlines(keepends=True)[0])
                        elif change=='manifest':target=mp;before=target.read_bytes();bad=json.loads(before);bad['guard_seconds']=181;target.write_text(json.dumps(bad))
                        elif change=='input':target=Path(data['upath']);before=target.read_bytes();target.write_bytes(before[:-8])
                        elif change=='source':
                            target=mp;before=target.read_bytes();bad=json.loads(before);bad['files']=[p for p in bad['files'] if Path(p['path']).name!='inverse_moment_tile.py'];target.write_text(json.dumps(bad))
                        if change=='fresh-output':
                            with self.assertRaises(ValueError):owner.engine(data,root)
                        else:
                            with self.subTest(change=change),self.assertRaises(ValueError):owner.analyze(mp)
                    finally:
                        if target is not None:target.write_bytes(before)

    def test_budget_and_stale_prepare_reject(self):
        for before,cap in ((1,180),(0,360001),(True,180),(float('nan'),180)):
            with self.assertRaises(ValueError):owner.reserve(before,cap)
        with tempfile.TemporaryDirectory() as directory:
            data=self.fixture(Path(directory));p=Path(data['paths']['derivative']);p.write_bytes(p.read_bytes()[:-8])
            with self.assertRaises(ValueError):owner.prepare(data)


if __name__=='__main__':unittest.main()
