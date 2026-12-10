"""Independent rational contraction, inverse control and bounded allocation."""
import array
from fractions import Fraction
from pathlib import Path
import tempfile
import tracemalloc
import unittest

from stream_inverse_action import apply
from stream_inverse_matrix import build


class StreamInverseMatrixTest(unittest.TestCase):
    def write(self, path, columns):
        with path.open('wb') as stream:
            for values in columns:
                array.array('d', values).tofile(stream)

    def test_nonsymmetric_rational_matrix_and_inverse(self):
        q = [[.5, .5, 0., 0.], [0., .25, .75, 0.]]
        u = [[.125, -.25, .5, 0.], [.5, .125, -.25, 0.]]
        d = [.5, .25, .75, 0.]
        expected = [float(Fraction(i == j)-sum(
            Fraction(q[i][k])*Fraction(d[k])*Fraction(u[j][k])
            for k in range(4))) for j in range(2) for i in range(2)]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'basis.bin'
            self.write(path, q+u)
            actual = build(path, d, 2)
            self.assertEqual(actual, expected)
            self.assertNotEqual(actual[1], actual[2])
            result = apply(path, d, actual, [[1., -2., 3., 0.]])
            self.assertLess(result['independent_action_max_errors'][0], 1e-14)
            # A stale diagonal must rebuild the matrix, not reuse the old M.
            changed = build(path, [.25, .5, .75, 0.], 2)
            self.assertNotEqual(changed, actual)
            with self.assertRaisesRegex(ValueError, 'action differs'):
                apply(path, d, changed, [[1., -2., 3., 0.]])

    def test_invalid_payloads_and_nonfinite_products(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'basis.bin'
            for values, diagonal, rank in (
                    ([1., 2., 3.], [1., 1.], 1),
                    ([1., 2., 3., 4., 5.], [1., 1.], 1),
                    ([1., 2., 3., 4.], [float('nan'), 1.], 1),
                    ([1., float('inf'), 3., 4.], [1., 1.], 1),
                    ([1., 2., 1e308, 4.], [1e308, 1.], 1),
                    ([1e308, 2., 1e308, 4.], [1., 1.], 1),
                    ([1., 2., 3., 4.], [1., 1.], True)):
                self.write(path, [values])
                with self.assertRaises(ValueError):
                    build(path, diagonal, rank)

    def test_memory_does_not_scale_as_full_basis(self):
        n, rank = 1024, 16
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'basis.bin'
            with path.open('wb') as stream:
                for scale in (1., .125):
                    for j in range(rank):
                        values = array.array('d', [0.])*n
                        values[j] = scale
                        values.tofile(stream)
            diagonal = array.array('d', [1.])*n
            tracemalloc.start()
            try:
                small = build(path, diagonal, rank)
                _, peak = tracemalloc.get_traced_memory()
            finally:
                tracemalloc.stop()
            self.assertEqual(small, [.875*float(i == j)
                                    for j in range(rank) for i in range(rank)])
            self.assertLess(peak, path.stat().st_size/2)
