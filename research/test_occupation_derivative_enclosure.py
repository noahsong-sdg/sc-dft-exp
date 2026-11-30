from decimal import Decimal as D, localcontext
import math
import unittest

from occupation_derivative_enclosure import derivative_interval, _sqrt_interval
from fractions import Fraction as F


def independent(x, d, b):
    x,d,b=map(D.from_float,(x,d,b))
    if not d:return D(1)
    e=(x*x+d*d).sqrt()
    def tanh(z):
        q=(-2*z).exp()
        return (1-q)/(1+q)
    q=(-b*e).exp()
    t=(1-q)/(1+q)
    sech2=4*q/(1+q)**2
    h=tanh(b*abs(x)/2)/abs(x) if x else b/2
    return (x*x*t/(e**3)+b*d*d/(2*e*e)*sech2)/h


class DerivativeEnclosureTest(unittest.TestCase):
    def test_independent_high_precision_positive_derivative(self):
        with localcontext() as c:
            c.prec=110
            for x in (0.,1e-12,-1e-5,.03):
                for d in (0.,1e-14,-1e-7,.001,.1):
                    for b in (.125,128.,78943.75620101669):
                        lo,hi=derivative_interval(x,d,b)
                        value=independent(x,d,b)
                        self.assertLessEqual(D.from_float(lo),value)
                        self.assertLessEqual(value,D.from_float(hi))
                        self.assertGreaterEqual(lo,0)

    def test_limits_symmetry_and_extreme_square_check(self):
        for x in (0.,1.,-1.,1e300,1e-300):
            self.assertEqual(derivative_interval(x,0.,2.),[1.,1.])
        self.assertEqual(derivative_interval(0.,.25,2.),derivative_interval(-0.,-.25,2.))
        for value in (F(1,10**1200),F(10**1200),F(2),F(1,3)):
            lo,hi=_sqrt_interval(value)
            self.assertLessEqual(lo*lo,value);self.assertLessEqual(value,hi*hi)
        lo,hi=derivative_interval(0.,1.,2.)
        with localcontext() as c:
            c.prec=100
            q=D(-2).exp();exact=4*q/(1+q)**2
            self.assertLessEqual(D.from_float(lo),exact)
            self.assertLessEqual(exact,D.from_float(hi))

    def test_invalid_domain(self):
        for args in ((True,0.,1.),(0.,False,1.),(0.,0.,True),(math.nan,0.,1.),(0.,math.inf,1.),(0.,0.,0.),(0.,0.,-1.)):
            with self.assertRaises(ValueError):derivative_interval(*args)


if __name__=='__main__':unittest.main()
