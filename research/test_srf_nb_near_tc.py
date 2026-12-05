"""Public near-Tc experiment CLIs preserve incompatible historical outputs."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class NbNearTcReplayTests(unittest.TestCase):
    def test_stale_outputs_preserved_before_loading_inputs(self):
        sources = Path(__file__).parent/'srf'
        cases = [('nb_gl_wave.py', [], 'nb_gl_wave.json'),
                 ('nb_near_tc.py', [], 'nb_near_tc.json'),
                 ('nb_near_tc_dispersion.py', [], 'nb_near_tc_dispersion.json'),
                 ('nb_near_tc_dispersion.py', ['--refine'], 'nb_near_tc_dispersion_refined.json'),
                 ('nb_near_tc_dispersion.py', ['--reference-only'], 'nb_near_tc_dispersion_reference.json')]
        for script, flags, output in cases:
            with self.subTest(script=script, flags=flags), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                (root/script).write_bytes((sources/script).read_bytes())
                stale = b'{"old_schema":true,"status":"unfinished"}\n'
                (root/output).write_bytes(stale)
                result = subprocess.run([sys.executable, str(root/script), *flags],
                    env=dict(os.environ, PYTHONPATH=str(sources.resolve()), OPENBLAS_NUM_THREADS='1'),
                    capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('FileExistsError', result.stderr)
                self.assertEqual((root/output).read_bytes(), stale)

    def test_invalid_temperature_rejected_before_loading_reference(self):
        sources = Path(__file__).parent/'srf'
        with tempfile.TemporaryDirectory() as temporary:
            script = Path(temporary)/'nb_near_tc.py'
            script.write_bytes((sources/script.name).read_bytes())
            result = subprocess.run([sys.executable, str(script), '--ratio', '0'],
                env=dict(os.environ, PYTHONPATH=str(sources.resolve()), OPENBLAS_NUM_THREADS='1'),
                capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('ValueError', result.stderr)
            self.assertNotIn('FileNotFoundError', result.stderr)


if __name__ == '__main__':
    unittest.main()
