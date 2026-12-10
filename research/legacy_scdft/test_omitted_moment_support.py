from decimal import Decimal, localcontext
from fractions import Fraction as F
import math
import unittest

from omitted_moment_support import coefficient_bounds, omitted_summary


class OmittedMomentSupportTest(unittest.TestCase):
    def test_uniform_bounds_against_independent_decimal_coefficients(self):
        with localcontext() as ctx:
            ctx.prec = 80
            def tanh(x):
                e = (-2*abs(x)).exp()
                return (1-e)/(1+e) * (1 if x >= 0 else -1)
            cases = 0
            for beta in (.5, 4., 20000.):
                for x in (0., 1e-10, -.0001, .2):
                    for gap in (0., 1e-12, -.0003, .1, 10.):
                        b, d, xi = map(Decimal.from_float, (beta, gap, x))
                        e = (xi*xi+d*d).sqrt()
                        tx, te = tanh(b*xi/2), tanh(b*e/2)
                        thermal = b*(te*te-tx*tx)
                        curvature = 4*(tx-xi/e*te) if e else Decimal(0)
                        t, h = coefficient_bounds(x, beta)
                        self.assertLessEqual(abs(thermal), Decimal.from_float(t))
                        self.assertLessEqual(abs(curvature), Decimal.from_float(h))
                        cases += 1
            self.assertEqual(cases, 60)

    def test_native_support_boundary_signed_terms_and_single_cell(self):
        dims = [3, 6, 6, 1, 2]
        raw = dict(xi0=[0., .5, -1.], dx0=[1., -2., 3.],
                   second=[1., -2., 3., 4., 5., -6.], curvature=[8., 2., -3., 4., -5., 6.])
        avg = dict(dos=[math.nextafter(1e-12, math.inf), 2., 1e-12, 2., -4., 0.])
        for side, indices, single in ((0, [2], 0), (1, [3, 4, 5], 1)):
            result = omitted_summary(dims, raw, avg, side, 4., 3., 2.)
            exact = sum(abs(F(raw['dx0'][i%3])*F(raw['second'][i]))*F(coefficient_bounds(raw['xi0'][i%3], 4.)[0])
                        + abs(F(raw['dx0'][i%3])*F(raw['curvature'][i]))*F(coefficient_bounds(raw['xi0'][i%3], 4.)[1])
                        for i in indices)/12
            self.assertEqual(F(int(result['exact_upper_numerator']), int(result['exact_upper_denominator'])), exact)
            self.assertEqual(result['single_cell_band_pairs'], single)
            self.assertEqual(result['omitted_entries'], len(indices))
            self.assertGreaterEqual(F(result['absolute_response_upper']), exact)
            self.assertLess(F(math.nextafter(result['absolute_response_upper'], -math.inf)), exact)
        with self.assertRaises(ValueError):
            omitted_summary(dims, {**raw, 'second': raw['second'][:-1]}, avg, 0, 4., 3., 2.)

    def test_retained_tail_zero_curvature_and_invalid_domains(self):
        self.assertGreater(coefficient_bounds(1e308, 1.)[0], 0.)
        self.assertEqual(coefficient_bounds(0., 4.), (4., 0.))
        self.assertEqual(coefficient_bounds(-1., 4.), coefficient_bounds(1., 4.))
        for x, beta in ((math.nan, 1.), (1., 0.), (True, 1.), (1., math.inf)):
            with self.assertRaises(ValueError):
                coefficient_bounds(x, beta)
