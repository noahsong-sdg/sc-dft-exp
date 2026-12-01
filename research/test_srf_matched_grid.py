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


if __name__=='__main__':unittest.main()
