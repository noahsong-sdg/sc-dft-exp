from decimal import localcontext, ROUND_UP
from fractions import Fraction as F
import math
import unittest
from thermal_weight_enclosure import weight_interval, normalization_interval


class ThermalWeightTest(unittest.TestCase):
    def contains(self, pair, low, high=None):
        if high is None:high=low
        self.assertLessEqual(F(pair[0]),low);self.assertGreaterEqual(F(pair[1]),high)

    def test_independent_rational_exponential_series(self):
        # exp(1) from positive Taylor terms, remainder <=2/81!.
        e=sum((F(1,math.factorial(k)) for k in range(81)),F(0))
        eh=e+F(2,math.factorial(81))
        low,high=(e-1)/(e+1),(eh-1)/(eh+1)
        self.contains(weight_interval(.5,1.,2.),low,high)
        self.contains(normalization_interval(.5,1.,.25,2.),-high/F(5,4),-low/F(5,4))
        self.assertEqual(weight_interval(.5,1.,2.),weight_interval(-.5,1.,2.))

    def test_zero_small_and_subnormal_limits(self):
        self.assertEqual(weight_interval(0.,.5,2.),[.25,.25])
        for xi in (math.ulp(0.),2.**-42,2.**-41):
            x=F(2)*F(xi);scale=F(1)/(2*F(xi))
            # Analytic cubic bound, including values that round below minsubnormal.
            self.contains(weight_interval(xi,1.,2.),scale*(x/2-x**3/24),scale*x/2)
        self.assertEqual(weight_interval(1.,0.,2.),[0.,0.])

    def test_large_argument_tail_and_global_decimal_context_isolation(self):
        q=F(1,2**128);lo=(1-q)/(1+q)
        self.contains(weight_interval(1.,2.,128.),lo,F(1))
        self.contains(weight_interval(1e308,2.,1e308),lo/F(1e308),F(1)/F(1e308))
        baseline=weight_interval(.125,.3,3.)
        with localcontext() as ctx:
            ctx.prec=2;ctx.rounding=ROUND_UP
            self.assertEqual(weight_interval(.125,.3,3.),baseline)

    def test_invalid_domain_and_finite_endpoint_overflow(self):
        for args in ((0.,-1.,2.),(0.,1.,0.),(math.nan,1.,2.),(1.,math.inf,2.)):
            with self.assertRaises(ValueError):weight_interval(*args)
        for z in (-1.,-2.,math.inf,math.nan):
            with self.assertRaises(ValueError):normalization_interval(1.,1.,z,2.)
        with self.assertRaises(ValueError):weight_interval(0.,1e308,1e308)


if __name__=='__main__':unittest.main()
