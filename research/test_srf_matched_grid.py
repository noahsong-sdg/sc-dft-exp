"""Protect retained numerical evidence before any seed loading or native work."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class MatchedGridReceiptTests(unittest.TestCase):
    def test_stale_receipts_survive_without_seed_inputs(self):
        for script,args,output in [
            ('matched_grid_probe.py',['--case','bulk'],'matched_bulk_005.json'),
            ('matched_grid_probe.py',['--case','stack'],'matched_stack_005.json'),
            ('depth_control_005.py',[],'depth_control_005.json'),
            ('angular_control_006.py',[],'angular_control_006.json'),
            ('angular_bracket_006.py',[],'angular_bracket_006.json'),
            ('fine_angular_007.py',[],'fine_angular_007.json'),
            ('finish_mode_008.py',[],'finish_mode_008.json'),
            ('local_crossing_008.py',[],'local_crossing_008.json'),
            ('frequency_control_008.py',[],'frequency_control_008.json'),
            ('frequency_lower_008.py',[],'frequency_lower_008.json'),
            ('coating_mode_008.py',[],'coating_mode_008.json'),
            ('coating_retry_008.py',[],'coating_retry_008.json'),
            ('matched_controls_009.py',[],'matched_controls_009.json'),
            ('neighbor_modes_009.py',[],'neighbor_modes_009.json'),
            ('cutoff_control_010.py',[],'cutoff_control_010.json'),
            ('domain_control_010.py',[],'domain_control_010.json'),
            ('nb_reference_011.py',[],'nb_reference_011.json'),
            ('nb_modes_012.py',[],'nb_modes_012.json'),
            ('nb_refinement_013.py',[],'nb_refinement_013.json'),
            ('nb_upper_014.py',[],'nb_upper_014.json'),
            ('nb_finish_014.py',[],'nb_finish_014.json'),
            ('nb_angular_015.py',[],'nb_angular_015.json'),
            ('nb_mode_015.py',[],'nb_mode_015.json'),
            ('nb_modes_016.py',[],'nb_modes_016.json'),
            ('nb_angles_017.py',[],'nb_angles_017.json'),
            ('nb_lower_018.py',[],'nb_lower_018.json'),
            ('nb_modes_019.py',[],'nb_modes_019.json'),
            ('nb_joint_020.py',[],'nb_joint_020.json'),
            ('nb_joint_021.py',[],'nb_joint_021.json'),
            ('nb_mode_022.py',[],'nb_mode_022.json'),
            ('nb_search_023.py',[],'nb_search_023.json'),
            ('nb_order_023.py',[],'nb_order_023.json'),
            ('nb_order_024.py',[],'nb_order_024.json'),
            ('stack_modes_025.py',[],'stack_modes_025.json'),
            ('substrate_026.py',[],'substrate_026.json'),
        ]:
            with self.subTest(script=script,args=args),tempfile.TemporaryDirectory() as directory:
                target=Path(directory)
                for name in [script,'stability.py']:
                    (target/name).write_bytes((Path(__file__).parent/'srf'/name).read_bytes())
                receipt=target/output
                stale=b'{"old_schema":true,"status":"unfinished"}\n'
                receipt.write_bytes(stale)
                result=subprocess.run([sys.executable,str(target/script),*args],capture_output=True,text=True,timeout=10)
                self.assertNotEqual(result.returncode,0)
                self.assertIn('Existing receipt retained',result.stderr)
                self.assertEqual(receipt.read_bytes(),stale)
                self.assertEqual(sorted(p.name for p in target.iterdir() if p.suffix=='.json'),[output])

    def test_field_wave_search_reuses_persisted_zero_wave(self):
        import contextlib
        import io
        import json
        import runpy
        import types
        import numpy as np
        from unittest.mock import patch

        root=Path(__file__).parent/'srf'
        parent=json.loads((root/'nb_reference_011.json').read_text())
        retained=parent['trace'][0]
        class FakeTransport:
            def __init__(self,*args):pass
            def signature(self,matrix):return 1,0.
        class FakeHalfSpace:
            bulk=1.
            def __init__(self,transport,*args):self.transport=transport
            def stability(self,profile,wave):return None
            def solve(self,qs,seed):
                return dict(field=1.,gap=np.array(retained['gap']),q=np.array(retained['q']),state=seed,history=[0.])
        module=types.SimpleNamespace(HalfSpace=FakeHalfSpace,Transport=FakeTransport,KAPPA=parent['kappa0'])
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['nb_search_023.py','stability.py','response.f90','nb_reference_011.json',
                         'nb_modes_012.json','nb_search_023_failed.json']:
                (target/name).write_bytes((root/name).read_bytes())
            # This is synthetic runner plumbing, not reuse of scientific results
            # with a changed operator. Repin only the temporary mocked fixtures.
            import hashlib
            names=['nb_reference_011.json','nb_modes_012.json']
            pins={name:hashlib.sha256((target/name).read_bytes()).hexdigest()
                  for name in ['stability.py','response.f90']}
            for name in names:
                fixture=json.loads((target/name).read_text())
                fixture['sources'].update(pins)
                if name==names[1]:
                    fixture['seed_sha256']=hashlib.sha256((target/names[0]).read_bytes()).hexdigest()
                (target/name).write_text(json.dumps(fixture))
            baseline=target/'nb_search_023_failed.json'
            fixture=json.loads(baseline.read_text());fixture['sources'].update(pins)
            fixture['inputs']={name:hashlib.sha256((target/name).read_bytes()).hexdigest() for name in names}
            baseline.write_text(json.dumps(fixture))
            with patch.dict(sys.modules,{'stability':module}),patch('subprocess.run'),patch('signal.signal'),patch('signal.alarm'),contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(target/'nb_search_023.py'),run_name='__main__')
            receipt=json.loads((target/'nb_search_023.json').read_text())
            self.assertNotIn('failure',receipt)
            self.assertEqual(len(receipt['states']),3)
            for row in receipt['states']:
                self.assertEqual([mode['wave'] for mode in row['modes']], [0,.015625,.03125,.0625,.125,.25,.5,1,2])
            for row in [receipt['states'][0],receipt['states'][2]]:
                self.assertTrue(row['modes'][0]['reused'])
                self.assertEqual(row['modes'][0]['wave'],0)
            # A pre-change persisted receipt must still fail operator admission.
            (target/'nb_search_023.json').unlink()
            (target/'response.f90').write_text('changed operator')
            with patch.dict(sys.modules,{'stability':module}),self.assertRaisesRegex(ValueError,'Changed retained operator'):
                runpy.run_path(str(target/'nb_search_023.py'),run_name='__main__')

    def test_native_worker_deadline_terminates_owned_process(self):
        import runpy
        import types
        from unittest.mock import patch

        module=types.SimpleNamespace(Stack=None,Transport=None)
        with patch.dict(sys.modules,{'stability':module}):
            namespace=runpy.run_path(str(Path(__file__).parent/'srf'/'stack_modes_025.py'))
        status=namespace['run_with_deadline']([sys.executable,'-c','import time; time.sleep(10)'],.1)
        self.assertEqual(status,124)


if __name__=='__main__':unittest.main()
