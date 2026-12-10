import contextlib
import io
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import updated_spectrum_run as owner
from inverse_material_run import identity
from test_resolved_inverse_rows import fixture,put
from updated_spectrum_readback import check


class UpdatedSpectrumTest(unittest.TestCase):
    def prepare(self,base):
        f=fixture(base);n=132;r=11;reference=base/'reference';reference.mkdir();tiles=base/'tiles';tiles.mkdir()
        put(reference/'enriched-c.bin',[f['c'][i][j] for j in range(n) for i in range(r)])
        put(reference/'enriched-rows.bin',[f['expected'][1][i][j] for j in range(n) for i in range(9)])
        put(reference/'enriched-norms.bin',[math.fsum(map(abs,row)) for rows in f['expected'] for row in rows])
        for tile in (1,2):
            first=32*(tile-1)
            put(tiles/f'compact-kernel-{tile}.bin',[((13*(i+1)+7*(j+1))%23-11)/256 if side==0 else ((17*(i+1)+5*(j+1))%29-14)/256 for side in range(2) for j in range(first,first+32) for i in range(67)])
        code=base/'code';code.mkdir();sdk=base/'sdk';sdk.write_text('fixture SDK')
        for name in ('defect_row_spectrum.f90','updated_spectrum_readback.py','macos_native_guard_v2.py'):shutil.copy2(owner.RESEARCH/name,code/name)
        (code/'defect_row_spectrum001_manifest.json').write_text(json.dumps(dict(counts=f['counts'],compact=str(f['compact']),tiles=str(tiles))))
        parent=dict(counts=f['counts'],compact=str(f['compact']),trials=str(f['trials']),full=str(f['full']),cwd=str(reference),sdk=str(sdk))
        pins={str(p):identity(p) for p in base.rglob('*') if p.is_file()}
        with patch.object(owner,'RESEARCH',code),patch.object(owner,'accepted',return_value=(parent,dict(inverse_adopted=False,full_space_norm_measured=False),pins)):
            m=owner.stage(base/'parent-manifest',base/'parent-result',base/'analysis')
        return f,m,code

    def test_native_updated_training_rows_and_stale_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve();f,m,code=self.prepare(base);root=Path(m['cwd'])
            self.assertEqual(m['counts'],[65,67,11])
            self.assertEqual((Path(m['compact'])/'compact-q.bin').read_bytes(),(f['compact']/'compact-q.bin').read_bytes()+(f['trials']/'trial-inputs.bin').read_bytes())
            source=code/'defect_row_spectrum.f90';exe=root/'spectrum.x'
            subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(source),'-llapack','-lblas','-o',str(exe)],check=True,capture_output=True)
            done=subprocess.run([str(exe)],cwd=root,text=True,capture_output=True);self.assertEqual(done.returncode,0,done.stderr)
            checked=check(root,*(m[k] for k in ('compact','defect','tiles','counts','reference')))
            self.assertTrue(checked['training_only']);self.assertFalse(checked['adopted_directions']);self.assertLess(checked['training_reference_element_max_error'],1e-12)
            reference=Path(m['reference'])/'enriched-rows.bin';put(reference,[123.]*(9*132))
            with self.assertRaisesRegex(ValueError,'training row element'):check(root,*(m[k] for k in ('compact','defect','tiles','counts','reference')))

    def test_owner_stale_control_console_final_pins(self):
        for fault in ('none','owner','stale','control','console','pin'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                base=Path(directory).resolve();f,m,code=self.prepare(base);root=Path(m['cwd'])
                if fault=='owner':
                    with self.assertRaises(ValueError):owner.run(root)
                    continue
                if fault=='stale':(root/'row-spectrum.txt').write_text('stale')
                if fault=='control':(root/'spectrum-control.in').write_text('old control')
                def native(*args,**kwargs):
                    for name in owner.OUTPUTS:
                        if name!='spectrum-build-command.json':(root/name).write_text('fixture output')
                    if fault=='pin':Path(m['sdk']).write_text('changed')
                    return SimpleNamespace(stdout='bad' if fault=='console' else 'RETAINED_ROW_SPECTRUM_COMPLETE; no new kernels or adopted directions\n',stderr='')
                with contextlib.chdir(root),patch.object(owner,'RESEARCH',code),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'check',return_value=dict(training_only=True,adopted_directions=False)),contextlib.redirect_stdout(io.StringIO()):
                    if fault=='none':self.assertFalse(owner.run(root)['terminal_guard_pass'])
                    else:
                        with self.assertRaises(ValueError):owner.run(root)
                        self.assertFalse((root/'spectrum-readback.json').exists())
