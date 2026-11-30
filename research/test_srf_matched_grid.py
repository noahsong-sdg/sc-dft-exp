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
