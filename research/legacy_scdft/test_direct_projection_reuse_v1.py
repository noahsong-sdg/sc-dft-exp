"""Compare unchanged reduction order across point-factor locality variants."""
import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import test_direct_projection_v1 as original

R = Path(__file__).resolve().parent


class DirectReuseTest(unittest.TestCase):
    def test_both_paths_bitwise_rank_tiles_tails_and_stale_boundaries(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'fixture.f90').write_text(original.DRIVER)
            executables = []
            for label, source in [('old', 'direct_projection_v1.f90'), ('new', 'direct_projection_reuse_v1.f90')]:
                build = root/label; build.mkdir()
                exe = build/'fixture.x'; executables.append(exe)
                subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                    '-fcheck=all', '-ffree-line-length-none', str(R/source),
                    str(root/'fixture.f90'), '-o', str(exe)],
                    cwd=build, check=True, capture_output=True)
            for left, right, rank in [(1, 3, 1), (33, 37, 58), (35, 39, 64), (65, 257, 58)]:
                outputs = []
                for index, exe in enumerate(executables):
                    run = root/f'{left}-{right}-{rank}-{index}'; run.mkdir()
                    done = subprocess.run([str(exe), *map(str, (left, right, rank, 0))],
                                          cwd=run, capture_output=True, text=True)
                    self.assertEqual(done.returncode, 0, done.stderr)
                    outputs.append((run/'g.bin').read_bytes())
                self.assertEqual(outputs[0], outputs[1])
                # Independent Python sums, preserving the defined scalar order.
                expected = [0.]*(rank*(left+right))
                for j in range(1, left+1):
                    for i in range(1, right+1):
                        # Match native normalization grouping: weight division happens first.
                        a01 = -((13*i+7*j) % 23-11)/19*(((left+i) % 7-3)/11)/(1+(j % 3)/7)
                        a10 = -((17*i+5*j) % 29-14)/31*((j % 7-3)/11)/(1+((left+i) % 3)/7)
                        for k in range(1, rank+1):
                            expected[rank*(left+i-1)+k-1] += ((7*j+3*k) % 17-8)/13*a01
                            expected[rank*(j-1)+k-1] += ((7*(left+i)+3*k) % 17-8)/13*a10
                self.assertEqual(outputs[1], array.array('d', expected).tobytes())
            for mode in range(1, 7):
                run = root/f'invalid-{mode}'; run.mkdir()
                done = subprocess.run([str(executables[1]), '35', '39', '58', str(mode)],
                                      cwd=run, capture_output=True)
                self.assertNotEqual(done.returncode, 0)
                self.assertFalse((run/'g.bin').exists())
