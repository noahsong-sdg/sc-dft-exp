from fractions import Fraction as F
import itertools
import math
import unittest
from contraction_summary_enclosure import dot_interval, square_sum_interval


class ContractionSummaryTest(unittest.TestCase):
    def test_signed_dot_and_all_formation_error_corners(self):
        x, y = [0.1, -0.7], [0.3, 0.9]
        center = 0.
        for a, b in zip(x, y): center = center+a*b
        lo, hi = dot_interval(center, 2, .7, .9, .125, .0625)
        for signs in itertools.product((-1, 1), repeat=4):
            exact = sum((F(x[j])+signs[j]*F(.125))*(F(y[j])+signs[2+j]*F(.0625)) for j in range(2))
            self.assertLessEqual(F(lo), exact); self.assertGreaterEqual(F(hi), exact)

    def test_positive_sum_posterior_bound_and_formation_error(self):
        values = [0.1, -0.7, 1e-170, 0.3]
        center = 0.
        for v in values: center = center+v*v
        lo, hi = square_sum_interval(center, len(values), .7, .0625)
        for signs in itertools.product((-1, 1), repeat=len(values)):
            exact = sum((F(v)+s*F(.0625))**2 for v, s in zip(values, signs))
            self.assertLessEqual(F(lo), exact); self.assertGreaterEqual(F(hi), exact)
        lo, hi = square_sum_interval(center, len(values), 1e100, 0.)
        exact = sum(F(v)**2 for v in values)
        self.assertLessEqual(F(lo), exact); self.assertGreaterEqual(F(hi), exact)
        self.assertLess(hi-lo, 1e-12)  # Huge safe maximum does not ruin recurrence bound.

    def test_underflow_and_invalid_or_excessive_operation_budget(self):
        tiny = math.ulp(0.)
        lo, hi = square_sum_interval(0., 3, tiny, 0.)
        self.assertEqual(lo, 0.); self.assertGreaterEqual(F(hi), 3*F(tiny)**2)
        for args in ((-1., 1, 1., 0.), (math.nan, 1, 1., 0.), (1., 0, 1., 0.),
                     (1., 1, -1., 0.), (1., 1, 1., -1.), (1., 2**51, 1., 0.)):
            with self.assertRaises(ValueError): square_sum_interval(*args)
        with self.assertRaises(ValueError): dot_interval(0., 1, 1., 1., math.inf, 0.)


if __name__ == '__main__': unittest.main()
