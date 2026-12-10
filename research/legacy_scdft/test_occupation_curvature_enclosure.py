from decimal import Decimal, localcontext
from fractions import Fraction as F
import math
import unittest

from occupation_curvature_enclosure import curvature_upper


def independent_derivative(x, d, beta):
    with localcontext() as ctx:
        ctx.prec=80
        x,d,beta=map(lambda v:Decimal.from_float(float(v)),(x,d,beta))
        e=(x*x+d*d).sqrt();a=beta/2
        if not e:return Decimal(1)
        def thermal(y):
            q=(-beta*abs(y)).exp()
            return (1-q)/(1+q),4*q/(1+q)**2
        t,s=thermal(e)
        denominator=a if not x else thermal(x)[0]/abs(x)
        return ((x/e)**2*t/e+a*(d/e)**2*s)/denominator


class OccupationCurvatureTest(unittest.TestCase):
    def test_finite_derivative_changes_independent_decimal(self):
        cases=0
        for beta in (.5,4.,40.,20000.):
            for x in (0.,1e-12,.0001,-.2,2.):
                for gap in (0.,1e-10,.00001,.3):
                    for step in (1e-12,.000003,.2):
                        changed=gap-step;bound=curvature_upper(x,beta)
                        with localcontext() as ctx:
                            ctx.prec=80
                            delta=abs(independent_derivative(x,changed,beta)-independent_derivative(x,gap,beta))
                            radius=abs(F(changed)-F(gap));allowance=Decimal.from_float(bound)*Decimal(radius.numerator)/Decimal(radius.denominator)
                            self.assertLessEqual(delta,allowance)
                        cases+=1
        self.assertEqual(cases,240)

    def test_exact_rational_envelope_and_extreme_binary64(self):
        for x,beta in ((0.,1.),(4.5,10.),(-4.5,10.),(1e308,1e308),(0.,1e308),(0.,math.ulp(0.))):
            bound=curvature_upper(x,beta)
            exact=min(F(beta)/2,F(3,2)/abs(F(x))) if x else F(beta)/2
            self.assertGreaterEqual(F(bound),exact)
            self.assertLess(F(math.nextafter(bound,-math.inf)),exact)
            self.assertGreater(bound,0.)
            self.assertEqual(bound,curvature_upper(-x,beta))

    def test_invalid_temperature_or_nonfinite_context(self):
        for args in ((math.nan,1.),(math.inf,1.),(0.,0.),(0.,-1.),(0.,math.inf),(True,1.),(0.,'1')):
            with self.assertRaises(ValueError):curvature_upper(*args)
