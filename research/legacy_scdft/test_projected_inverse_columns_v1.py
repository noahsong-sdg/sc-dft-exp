from fractions import Fraction as F
import itertools
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm, transpose, add, scale, eye, diagonal
import projected_inverse_columns_v1 as core


def box(a):
    return [[[float(x), float(x)] for x in row] for row in a]


class ProjectedInverseColumnsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.exe = Path(cls.tmp.name)/'interval'
        subprocess.run(['cc', '-std=c11', '-O2', '-fno-fast-math', '-ffp-contract=off',
                        '-frounding-math', str(Path(__file__).with_name('interval_tile_product.c')),
                        '-lm', '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def enclosed(self, pair, exact):
        self.assertLessEqual(F(pair[0]), exact)
        self.assertGreaterEqual(F(pair[1]), exact)

    def test_unequal_sides_nonorthogonal_basis_nonsymmetric_inverse(self):
        n, left, rank = 7, 3, 4
        a = [[F((i*5+j*3)%11-5, 32) if (i < left) != (j < left) else F(0)
              for j in range(n)] for i in range(n)]
        z = [[F(0) for _ in range(rank)] for _ in range(n)]
        for i in range(n):
            block = 0 if i < left else 2
            z[i][block], z[i][block+1] = F(i+1, 8), F((i*3)%7-3, 16)
        k = [[F((i*5+j)%7-3, 16) for j in range(rank)] for i in range(rank)]
        d = [F(j+1, 16) for j in range(n)]
        b = add(eye(n), mm(mm(z, k), transpose(z)))
        ba = mm(b, a)
        defect = add(eye(n), scale(mm(b, add(eye(n), scale(mm(a, diagonal(d)), -1))), -1))
        raw = [[float(sum(row[j]**2 for row in a))]*2 for j in range(n)]
        out = core.bounds(self.exe, raw, box(mm(transpose(z), a)), box(transpose(z)),
                          box(mm(transpose(z), z)), [[float(x) for x in row] for row in k],
                          [[float(x)]*2 for x in d], timeout_s=5)
        for key, dense in (('preconditioned_column_squares', ba), ('defect_column_squares', defect)):
            for j, pair in enumerate(out[key]):
                self.enclosed(pair, sum(row[j]**2 for row in dense))
        self.assertFalse(out['full_space_norm_certified'])

    def test_116_directions_use_only_58_wide_native_products(self):
        n, p = 116, 58
        scales = [F(1) if i < p else F(2) for i in range(n)]
        k = [[F((i*3+j*5)%7-3, 512) for j in range(n)] for i in range(n)]
        # Build dense B independently of the projected-column formulas.
        b = [[F(i == j)+scales[i]*k[i][j]*scales[j] for j in range(n)] for i in range(n)]
        columns = [0, p+1]
        a = [[F((i*7+j)%11-5, 128) if (i < p) != (j < p) else F(0)
              for j in columns] for i in range(n)]
        v = [[scales[i]*x for x in row] for i, row in enumerate(a)]
        z = [[scales[i] if i == j else F(0) for j in columns] for i in range(n)]
        gram = diagonal([x*x for x in scales])
        derivatives = [F(1, 2), F(3, 4)]
        raw = [[float(sum(row[j]**2 for row in a))]*2 for j in range(2)]
        calls = []
        original = core.product
        def product(exe, aa, bb, **kwargs):
            calls.append((len(aa), len(aa[0]), len(bb[0])))
            return original(exe, aa, bb, **kwargs)
        with patch.object(core, 'product', side_effect=product):
            out = core.bounds(self.exe, raw, box(v), box(z), box(gram),
                              [[float(x) for x in row] for row in k],
                              [[float(x)]*2 for x in derivatives], timeout_s=5)
        self.assertEqual(calls, [(58, 58, 2)]*12)
        ba = mm(b, a)
        jcols = [[F(i == original_column)-derivatives[j]*a[i][j]
                  for j, original_column in enumerate(columns)] for i in range(n)]
        bj = mm(b, jcols)
        for j, original_column in enumerate(columns):
            self.enclosed(out['preconditioned_column_squares'][j], sum(row[j]**2 for row in ba))
            self.enclosed(out['defect_column_squares'][j],
                          sum((F(i == original_column)-bj[i][j])**2 for i in range(n)))

    def test_interval_corners_and_zero_inverse(self):
        v = [[[.125, .25]], [[-.25, -.125]]]
        z = [[[.25, .5]], [[0., .125]]]
        h = [[[1., 1.25], [0., 0.]], [[0., 0.], [1.5, 2.]]]
        k = [[.25, -.125], [.5, .125]]
        d = [[.5, .75]]
        out = core.bounds(self.exe, [[2., 3.]], v, z, h, k, d, timeout_s=5)
        leaves = [[2., 3.], v[0][0], v[1][0], z[0][0], z[1][0], h[0][0], h[1][1], d[0]]
        for corner in itertools.product(*leaves):
            s, v0, v1, z0, z1, h0, h1, derivative = map(F, corner)
            vv, zz = [[v0], [v1]], [[z0], [z1]]
            kk = [[F(x) for x in row] for row in k]
            w = add(scale(vv, derivative), scale(zz, -1))
            kv, kw = mm(kk, vv), mm(kk, w)
            ba = s+2*mm(transpose(vv), kv)[0][0]+h0*kv[0][0]**2+h1*kv[1][0]**2
            e = derivative**2*s+2*derivative*mm(transpose(vv), kw)[0][0]+h0*kw[0][0]**2+h1*kw[1][0]**2
            self.enclosed(out['preconditioned_column_squares'][0], ba)
            self.enclosed(out['defect_column_squares'][0], e)
        zero = core.bounds(self.exe, [[2., 3.]], v, z, h, [[0., 0.], [0., 0.]],
                           [[.5, .5]], timeout_s=5)
        # The frozen native interval product rounds even zero products outward.
        for key, ends in (('preconditioned_column_squares', (F(2), F(3))),
                          ('defect_column_squares', (F(1, 2), F(3, 4)))):
            pair = zero[key][0]
            for value in ends:
                self.enclosed(pair, value)
            self.assertLess(float(ends[0])-pair[0], 1e-13)
            self.assertLess(pair[1]-float(ends[1]), 1e-13)

    def test_two_64_direction_blocks_and_oversized_inputs(self):
        def args(rank, width=1):
            return dict(raw_square=[[1., 1.]]*width,
                        v=[[[0., 0.]]*width for _ in range(rank)],
                        z=[[[0., 0.]]*width for _ in range(rank)],
                        gram=box(eye(rank)), k=[[0.]*rank for _ in range(rank)],
                        derivative=tuple([[1., 1.]]*width), timeout_s=5)
        out = core.bounds(self.exe, **args(128))
        self.enclosed(out['defect_column_squares'][0], F(1))
        self.assertLess(out['defect_column_squares'][0][1]-out['defect_column_squares'][0][0], 1e-13)
        with patch.object(core, 'product', side_effect=AssertionError('oversized native call')):
            for data in (args(130), args(2, 257)):
                with self.assertRaises(ValueError):
                    core.bounds(self.exe, **data)

    def test_reject_inconsistent_squared_norm_and_invalid_domains(self):
        def run(**changes):
            args = dict(raw_square=[[1., 1.]], v=[[[0., 0.]], [[0., 0.]]],
                        z=[[[0., 0.]], [[0., 0.]]], gram=[[[1., 1.], [0., 0.]], [[0., 0.], [1., 1.]]],
                        k=[[0., 0.], [0., 0.]], derivative=[[1., 1.]], timeout_s=5)
            args.update(changes)
            return core.bounds(self.exe, **args)
        for changes in (dict(raw_square=[[-1., 1.]]), dict(derivative=[[-1., 0.]]),
                        dict(z=[[[0., 0.]]]), dict(v=[[[0., 0.]]]),
                        dict(k=[[True, 0.], [0., 0.]]), dict(k=[[float('nan'), 0.], [0., 0.]]),
                        dict(gram=[[[1., 1.], [0., .1]], [[0., 0.], [1., 1.]]]),
                        dict(derivative=[[1., 1.], [1., 1.]]), dict(timeout_s=0)):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                run(**changes)
        with self.assertRaisesRegex(ValueError, 'negative squared'):
            run(raw_square=[[0., 0.]], v=[[[1., 1.]], [[0., 0.]]], k=[[-1., 0.], [0., 0.]])


if __name__ == '__main__':
    unittest.main()
