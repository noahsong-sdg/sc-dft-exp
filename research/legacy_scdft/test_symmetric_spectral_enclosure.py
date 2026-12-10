from fractions import Fraction as F
import itertools
import math
import unittest

from symmetric_spectral_enclosure import positive_definite, spectral_upper


def point(a):
    return [[[float(x), float(x)] for x in row] for row in a]


class SymmetricSpectralTest(unittest.TestCase):
    def test_fraction_free_sylvester_and_singular_boundary(self):
        self.assertTrue(positive_definite([[F(1, 3), F(1, 7)], [F(1, 7), F(2, 5)]]))
        for a in ([[0]], [[-1]], [[1, 1], [1, 1]], [[1, 2], [2, 1]],
                  [[1, 0, 0], [0, 0, 1], [0, 1, 0]]):
            self.assertFalse(positive_definite(a))
        with self.assertRaises(ValueError): positive_definite([[1, 2], [0, 1]])
        with self.assertRaises(ValueError): positive_definite([])

    def test_known_spectrum_correlated_dense_matrix(self):
        # Walsh-rotated known spectrum: entries are exactly dyadic even though
        # the normalized orthogonal basis has irrational1/sqrt(8) entries.
        eigenvalues = [1, 7, 3, 4, 5, 2, 6, 8]
        signs = [[(-1)**((i & j).bit_count()) for j in range(8)] for i in range(8)]
        a = [[sum(F(signs[i][k]*eigenvalues[k]*signs[j][k], 8)
                  for k in range(8)) for j in range(8)] for i in range(8)]
        result = spectral_upper(point(a))
        self.assertGreaterEqual(F(result['eigenvalue_upper']), 8)
        self.assertLess(result['eigenvalue_upper'], 8+1e-10)
        self.assertGreater(result['gershgorin_upper'], 8.5)
        self.assertFalse(result['full_space_norm_certified'])
        self.assertGreater(result['successful_shift_tests'], 0)

    def test_every_symmetric_interval_corner_independent_two_by_two_psd(self):
        pairs = [[[1., 1.125], [-0.375, -0.25]], [[-0.5, -0.25], [0.5, 0.75]]]
        result = spectral_upper(pairs)
        u = F(result['eigenvalue_upper'])
        for a, b, c in itertools.product(pairs[0][0], pairs[0][1], pairs[1][1]):
            a, b, c = map(F, (a, b, c))
            self.assertGreaterEqual(u-a, 0)
            self.assertGreaterEqual(u-c, 0)
            self.assertGreaterEqual((u-a)*(u-c)-b*b, 0)
        self.assertGreater(result['interval_error_norm_upper'], 0)
        self.assertLessEqual(result['eigenvalue_upper'], result['gershgorin_upper'])

    def test_all_three_by_three_corners_independent_principal_minors(self):
        pairs = [[[1., 1.0625], [-0.25, -0.1875], [0.125, 0.1875]],
                 [[-0.25, -0.1875], [2., 2.0625], [0.25, 0.3125]],
                 [[0.125, 0.1875], [0.25, 0.3125], [3., 3.0625]]]
        u = F(spectral_upper(pairs)['eigenvalue_upper'])
        positions = [(i, j) for i in range(3) for j in range(i, 3)]
        for endpoints in itertools.product((0, 1), repeat=6):
            b = [[F(0) for _ in range(3)] for _ in range(3)]
            for (i, j), end in zip(positions, endpoints):
                b[i][j] = b[j][i] = (u if i == j else F(0))-F(pairs[i][j][end])
            for i in range(3):
                self.assertGreaterEqual(b[i][i], 0)
                for j in range(i):
                    self.assertGreaterEqual(b[i][i]*b[j][j]-b[i][j]**2, 0)
            determinant = (b[0][0]*b[1][1]*b[2][2]+2*b[0][1]*b[0][2]*b[1][2]
                           -b[0][0]*b[1][2]**2-b[1][1]*b[0][2]**2-b[2][2]*b[0][1]**2)
            self.assertGreaterEqual(determinant, 0)

    def test_signed_zero_degenerate_underflow_and_iteration_budget(self):
        for a, expected in (([[0.]], 0.), ([[-2.]], -2.), ([[3., 0.], [0., 3.]], 3.)):
            for steps in (1, 40, 64):
                r = spectral_upper(point(a), steps=steps)
                self.assertEqual(r['eigenvalue_upper'], expected)
        tiny = math.ulp(0.)
        r = spectral_upper([[[tiny, tiny]]])
        self.assertGreaterEqual(F(r['eigenvalue_upper']), F(tiny))
        # Indefinite matrices are allowed; no PSD trace shortcut.
        r = spectral_upper(point([[-3., 0.], [0., -1.]]))
        self.assertGreaterEqual(r['eigenvalue_upper'], -1.)

    def test_permutation_and_maximum_dimension(self):
        a = [[float(i+1) if i == j else 0. for j in range(64)] for i in range(64)]
        self.assertEqual(spectral_upper(point(a), steps=1)['eigenvalue_upper'], 64.)
        a = [[2., -0.25, 0.5], [-0.25, 1., 0.125], [0.5, 0.125, 3.]]
        r = spectral_upper(point(a))
        p = [2, 0, 1]
        s = spectral_upper(point([[a[i][j] for j in p] for i in p]))
        self.assertEqual(r['eigenvalue_upper'], s['eigenvalue_upper'])

    def test_invalid_input_rejects_no_symmetry_repair(self):
        for a in ([], [[[-1., 1.]], [[0., 0.]]], [[[2., 1.]]], [[[0., math.inf]]],
                  [[[1., 1.], [1., 1.]], [[0., 0.], [1., 1.]]]):
            with self.assertRaises(ValueError): spectral_upper(a)
        for steps in (0, 65, True, 1.5):
            with self.assertRaises(ValueError): spectral_upper([[[1., 1.]]], steps=steps)


if __name__ == '__main__': unittest.main()
