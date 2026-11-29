"""Exact nonsymmetric correction/cancellation, deficient factors and singular rejection."""
import array
from fractions import Fraction as F
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from block_resolvent_readback import check

R = Path(__file__).resolve().parent


class BlockResolventTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name); cls.exe = cls.base/'resolvent.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
            str(R/'block_resolvent.f90'), '-llapack', '-lblas', '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def fixture(self, name, singular=False, deficient=False):
        root = self.base/name; root.mkdir(); n, rank = 4, 2
        u = [[F(1, 2), F(-1, 4)], [F(1, 4), F(3, 4)], [F(-1, 2), F(1, 4)], [F(3, 4), F(1, 8)]]
        c = [[F(1, 8), F(-1, 4), F(1, 4), F(1, 8)], [F(-1, 4), F(1, 8), F(1, 8), F(-1, 4)]]
        d = [F(1, 2), F(3, 4), F(1, 4), F(1)]; rhs = [F(1, 8), F(-1, 4), F(3, 8), F(1, 4)]
        if deficient:
            for row in u:row[1] = 2*row[0]
        if singular:
            u = [[F(i%2 == k) for k in range(rank)] for i in range(n)]
            c = [[F(j%2 == k) for j in range(n)] for k in range(rank)]; d = [F(1)]*n
        paths = [root/name for name in ('u', 'c', 'd', 'rhs')]
        for path, values in zip(paths, ([u[i][k] for k in range(rank) for i in range(n)],
                                      [c[k][j] for j in range(n) for k in range(rank)], d, rhs)):
            with path.open('wb') as stream:array.array('d', map(float, values)).tofile(stream)
        (root/'block-resolvent-control.in').write_text('saved-block-resolvent-v1\n'+'\n'.join(map(str, paths))+'\n2 2 2\n')
        done = subprocess.run([str(self.exe)], cwd=root, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return root, paths, u, c, d, rhs

    def test_exact_woodbury_cancels_same_blocks_without_hiding_cross_blocks(self):
        for deficient in (False, True):
            root, paths, u, c, d, rhs = self.fixture('deficient' if deficient else 'nonsymmetric', deficient=deficient)
            result = check(root, *paths[:2], d, rhs, [2, 2], 2)
            self.assertTrue(result['all_blocks_invertible']); self.assertTrue(result['full_matrix_replayed'])
            t = [[F(i == j) for j in range(4)] for i in range(4)]; e = [[F(0) for j in range(4)] for i in range(4)]
            for first in (0, 2):
                m = [[F(i == j)-sum(c[i][k]*d[k]*u[k][j] for k in range(first, first+2)) for j in range(2)] for i in range(2)]
                det = m[0][0]*m[1][1]-m[0][1]*m[1][0]
                w = [[m[1][1]/det, -m[0][1]/det], [-m[1][0]/det, m[0][0]/det]]
                native = array.array('d'); native.frombytes((root/f'block-{1+first//2}-inverse.bin').read_bytes())
                for i in range(2):
                    for j in range(2):self.assertAlmostEqual(native[i+j*2], float(w[i][j]), delta=1e-14)
                for i in range(first, first+2):
                    for j in range(first, first+2):
                        e[i][j] = sum(u[i][a]*c[a][j]*d[j] for a in range(2))
                        t[i][j] += sum(u[i][a]*w[a][b]*c[b][j]*d[j] for a in range(2) for b in range(2))
            for i in range(4):
                for j in range(4):
                    if i//2 != j//2:e[i][j] = F((3*i+5*j)%7-3, 16)
            new = [[F(i == j)-sum(t[i][k]*(F(k == j)-e[k][j]) for k in range(4)) for j in range(4)] for i in range(4)]
            for i in range(4):
                for j in range(4):
                    expected = F(0) if i//2 == j//2 else sum(t[i][k]*e[k][j] for k in range(4) if k//2 == i//2)
                    self.assertEqual(new[i][j], expected)
            self.assertTrue(any(new[i][j] for i in range(4) for j in range(4)))
            image = root/'block-1-corrected.bin'
            with image.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError, 'correction mismatch'):check(root, *paths[:2], d, rhs, [2, 2], 2)

    def test_singular_small_system_is_negative_evidence_not_a_fallback_inverse(self):
        root, paths, _, _, d, rhs = self.fixture('singular', singular=True)
        result = check(root, *paths[:2], d, rhs, [2, 2], 2)
        self.assertFalse(result['all_blocks_invertible']); self.assertIsNone(result['corrected_preconditioned_residual_infinity'])
        self.assertFalse((root/'corrected-residual.bin').exists()); self.assertFalse((root/'block-1-inverse.bin').exists())
        (root/'corrected-residual.bin').write_bytes(bytes(32))
        with self.assertRaisesRegex(ValueError, 'Singular blocks'):check(root, *paths[:2], d, rhs, [2, 2], 2)
