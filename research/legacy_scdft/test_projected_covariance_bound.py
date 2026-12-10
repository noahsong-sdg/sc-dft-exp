from fractions import Fraction as F
import itertools
import math
import unittest

from projected_covariance_bound import covariance_bounds


def centers(y):
    def dot(a, b):
        total = 0.
        for x, z in zip(a, b): total = total+x*z
        return total
    return [[dot(a, b) for b in y] for a in y]


class ProjectedCovarianceTest(unittest.TestCase):
    def test_exact_nondyadic_cancellation_covariance_and_norms(self):
        y = [[1e16, 1., -1e16], [0.1, -0.7, 0.3]]
        result = covariance_bounds(centers(y), 3, [max(map(abs, row)) for row in y], [0., 0.])
        exact = [[sum(F(x)*F(z) for x, z in zip(a, b)) for b in y] for a in y]
        for i in range(2):
            for j in range(2):
                low, high = result['covariance_intervals'][i][j]
                self.assertLessEqual(F(low), exact[i][j]); self.assertGreaterEqual(F(high), exact[i][j])
        upper = F(result['projected_spectral_square_upper'])
        self.assertGreaterEqual(upper-exact[0][0], 0)
        self.assertGreaterEqual(upper-exact[1][1], 0)
        self.assertGreaterEqual((upper-exact[0][0])*(upper-exact[1][1])-exact[0][1]**2, 0)
        self.assertLessEqual(F(result['projected_frobenius_square_lower']), exact[0][0]+exact[1][1])
        self.assertFalse(result['material_norm_certified'])

    def test_all_signed_formation_error_corners(self):
        y = [[1., -0.5], [0.25, 1.]]; errors = [0.125, 0.0625]
        result = covariance_bounds(centers(y), 2, [1., 1.], errors)
        for signs in itertools.product((-1, 1), repeat=4):
            perturbed = [[F(y[i][j])+signs[2*i+j]*F(errors[i]) for j in range(2)] for i in range(2)]
            exact = [[sum(x*z for x, z in zip(a, b)) for b in perturbed] for a in perturbed]
            for i in range(2):
                for j in range(2):
                    lo, hi = result['covariance_intervals'][i][j]
                    self.assertLessEqual(F(lo), exact[i][j]); self.assertGreaterEqual(F(hi), exact[i][j])

    def test_supplies_norm_inputs_to_stronger_operator_bound(self):
        from projected_error_bound import operator_bound
        y = [[13/16, 0., 0.], [0., 13/16, 0.]]
        norms = covariance_bounds(centers(y), 3, [13/16, 13/16], [0., 0.])
        total = 2*(13/16)**2+(1/64)**2
        self.assertGreater(total, 1.)
        bound = operator_bound(total, norms['projected_spectral_square_upper'],
                               norms['projected_frobenius_square_lower'], 1., 1.)
        self.assertLess(bound['operator_upper'], 1.)
        self.assertGreaterEqual(F(bound['operator_square_upper']), F(13, 16)**2+F(1, 64)**2)
        self.assertFalse(bound['material_norm_certified'])

    def test_underflow_and_zero_lower_bound(self):
        tiny = math.ulp(0.)
        result = covariance_bounds([[0.]], 1, [tiny], [tiny])
        self.assertGreaterEqual(F(result['projected_spectral_square_upper']), (2*F(tiny))**2)
        self.assertEqual(result['projected_frobenius_square_lower'], 0.)

    def test_invalid_count_shapes_errors_and_negative_covariance(self):
        for args in (([], 1, [], []), ([[1.]], 0, [1.], [0.]),
                     ([[1.]], True, [1.], [0.]), ([[1.]], 1, [1.], []),
                     ([[1.]], 1, [1.], [-1.]), ([[1.]], 1, [math.inf], [0.]),
                     ([[math.nan]], 1, [1.], [0.]), ([[-1.]], 1, [0.], [0.])):
            with self.assertRaises(ValueError): covariance_bounds(*args)


if __name__ == '__main__': unittest.main()
