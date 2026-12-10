"""Closed-form nonsymmetric, rank-deficient and zero saved-block singular controls."""
import array
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from block_factor_readback import check

R = Path(__file__).resolve().parent


class BlockFactorSpectrumTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name)
        cls.exe = cls.base/'spectrum.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
            '-ffree-line-length-none', str(R/'block_factor_spectrum.f90'), '-llapack', '-lblas', '-o', str(cls.exe)],
            check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def fixture(self, mode):
        root = self.base/mode; root.mkdir(); counts = [4, 5]; n = sum(counts); rank = 3
        d = [.25+.125*(j%4) for j in range(n)]; h = [.5+.25*j for j in range(n)]
        u = [[0.]*rank for _ in range(n)]; c = [[0.]*n for _ in range(rank)]; expected = []; first = 0
        for size in counts:
            if mode == 'rank-one':
                for j in range(first, first+size):
                    u[j] = [(j+1)/8, (j+1)/4, -(j+1)/16]
                    for k in range(rank):c[k][j] = ((3*j+5*k)%11-5)/16
                b = [(c[0][j]+2*c[1][j]-.5*c[2][j])*d[j]*h[j] for j in range(first, first+size)]
                expected.append(math.sqrt(math.fsum((u[j][0]/h[j])**2 for j in range(first, first+size))*math.fsum(x*x for x in b)))
            elif mode == 'full-rank':
                values = []
                for k in range(rank):
                    i = first+k; j = first+(k+1)%rank; u[i][k] = (k+1)/4; c[k][j] = (-1.)**k*(k+2)/8
                    values.append(abs(u[i][k]/h[i]*c[k][j]*d[j]*h[j]))
                expected.append(max(values))
            else:expected.append(0.)
            first += size
        paths = [root/name for name in ('u.bin', 'c.bin', 'd.bin', 'h.bin')]
        values = ([u[j][k] for k in range(rank) for j in range(n)], [c[k][j] for j in range(n) for k in range(rank)], d, h)
        for p, v in zip(paths, values):
            with p.open('wb') as stream:array.array('d', v).tofile(stream)
        control = root/'block-factor-control.in'
        control.write_text('saved-block-factor-spectrum-v1\n'+'\n'.join(map(str, paths))+'\n4 5 3\n')
        return root, paths, d, h, expected

    def test_closed_form_singular_norms_and_independent_witness_rejection(self):
        for mode in ('rank-one', 'full-rank', 'zero'):
            with self.subTest(mode=mode):
                root, paths, d, h, expected = self.fixture(mode)
                done = subprocess.run([str(self.exe)], cwd=root, text=True, capture_output=True)
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertIn('SAVED_BLOCK_FACTOR_SPECTRUM_PASS', done.stdout)
                result = check(root, *paths[:2], d, h, [4, 5], 3)
                for row, value in zip(result, expected):
                    self.assertAlmostEqual(row['largest_singular'], value, delta=1e-13)
                    self.assertFalse(row['outward_certified']); self.assertFalse(row['full_space_norm_measured'])
                    self.assertLess(row['original_action_max_error_over_bound'], .001)
                image = root/'block-1-image.bin'; original = image.read_bytes()
                with image.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
                with self.assertRaisesRegex(ValueError, 'action mismatch'):check(root, *paths[:2], d, h, [4, 5], 3)
                image.write_bytes(original)
                with self.assertRaisesRegex(ValueError, 'context'):check(root, *paths[:2], d, [0.]+h[1:], [4, 5], 3)
                vt = root/'block-1-factor-vt.bin'
                with vt.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
                with self.assertRaisesRegex(ValueError, 'Nonorthogonal'):check(root, *paths[:2], d, h, [4, 5], 3)

    def test_native_rejects_nonpositive_scaling_stale_shape_and_control(self):
        for name, mutation in (
            ('bad-h', lambda root, paths:paths[3].write_bytes(array.array('d', [0.]*9).tobytes())),
            ('bad-size', lambda root, paths:paths[1].write_bytes(bytes(8))),
            ('bad-control', lambda root, paths:(root/'block-factor-control.in').write_text('legacy\n'))):
            root, paths, _, _, _ = self.fixture(name); mutation(root, paths)
            done = subprocess.run([str(self.exe)], cwd=root, text=True, capture_output=True)
            self.assertNotEqual(done.returncode, 0)
            self.assertFalse((root/'block-1-singular.bin').exists())
