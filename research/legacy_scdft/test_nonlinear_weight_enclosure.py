"""Analytic limits, odd symmetry and independent high-precision weights."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
import math
import unittest

from nonlinear_weight_enclosure import nonlinear_weight_interval


class NonlinearWeightTest(unittest.TestCase):
    def test_zero_gap_and_zero_quadrature_are_exact(self):
        for x in (0., -1., 1e308):
            self.assertEqual(nonlinear_weight_interval(x, 0., 2., 1.), [0., 0.])
            self.assertEqual(nonlinear_weight_interval(x, 3., 0., 1.), [0., 0.])

    def test_independent_110_digit_direct_formula_and_odd_symmetry(self):
        cases = ((0., .001, .02, 78943.75620101669),
                 (.003, .0001, .005, 78943.75620101669),
                 (-.04, 1e-6, .01, 1.25),
                 (1e-30, 2e-30, 1e-100, 1e-20),
                 (1., .125, 3., 1e5), (1e100, 1e-100, 1e100, 1e-100),
                 (1e-300, 2e-300, 1e-100, 1e100), (0., 1e-308, 1., 1.))
        for args in cases:
            with self.subTest(args=args), localcontext() as ctx:
                ctx.prec = 110
                x, d, w, b = map(Decimal.from_float, args)
                energy = (x*x+d*d).sqrt()
                tail = (-b*energy).exp()
                ref = w/2*d/energy*(1-tail)/(1+tail)
                # The very small-argument reference uses an independent series
                # to avoid subtracting two equal110digit exponentials.
                if abs(b*energy) < Decimal('1e-40'):
                    y = b*energy/2
                    ref = w/2*d/energy*(y-y**3/3+2*y**5/15)
                lo, hi = nonlinear_weight_interval(*args)
                self.assertLessEqual(Decimal.from_float(lo), ref)
                self.assertLessEqual(ref, Decimal.from_float(hi))
                neg = nonlinear_weight_interval(args[0], -args[1], args[2], args[3])
                self.assertEqual(neg, [-hi, -lo])
                self.assertLessEqual(F(hi), F(args[2])/2)

    def test_extreme_finite_occupation_boundary_and_subnormal_output(self):
        for x, d, w, b in ((1e308, 1e308, 1e308, 1e308),
                            (0., 1e-300, 5e-324, 1e-300)):
            lo, hi = nonlinear_weight_interval(x, d, w, b)
            self.assertTrue(math.isfinite(lo) and math.isfinite(hi))
            self.assertLessEqual(0, lo)
            self.assertLessEqual(lo, hi)
            # Binary64 outward rounding may pass dk/2 by one representable step.
            self.assertGreaterEqual(F(hi), 0)
        self.assertEqual(nonlinear_weight_interval(0., 1e-300, 5e-324, 1e-300), [0., 5e-324])

    def test_invalid_domain_rejects(self):
        for args in ((True, 1., 1., 1.), (0., math.nan, 1., 1.),
                     (0., 1., math.inf, 1.), (0., 1., -1., 1.),
                     (0., 1., 1., 0.), (0., 1., 1., -1.)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                nonlinear_weight_interval(*args)


if __name__ == '__main__':
    unittest.main()
