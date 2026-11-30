from decimal import Decimal, localcontext
from fractions import Fraction as F
import math
import unittest

from moment_response_gap_transport import lipschitz_upper


def response(x, gap, w, second, curvature, beta):
    with localcontext() as ctx:
        ctx.prec=80
        x,gap,w,second,curvature,beta=map(lambda v:Decimal.from_float(float(v)),(x,gap,w,second,curvature,beta))
        e=(x*x+gap*gap).sqrt()
        def thermal(z):
            q=(-beta*abs(z)).exp()
            return (1-q)/(1+q),4*q/(1+q)**2
        tx,sx=thermal(x);te,se=thermal(e)
        h=Decimal(0) if not e else 4*((tx if x>=0 else -tx)-x/e*te)
        return w*(beta*(sx-se)*second+h*curvature)


class MomentGapTransportTest(unittest.TestCase):
    def test_finite_perturbations_signed_second_moments(self):
        cases=0
        for beta in (.5,4.,40.,20000.):
            for x in (0.,1e-12,.0001,-.2,2.):
                for gap in (0.,1e-10,.00001,.3):
                    for radius in (1e-12,.000003,.2):
                        bound=lipschitz_upper(abs(F(-.7)*F(-.3)),abs(F(-.7)*F(.4)),beta,1.,1.)
                        difference=abs(response(x,gap-radius,-.7,-.3,.4,beta)-response(x,gap,-.7,-.3,.4,beta))
                        self.assertLessEqual(difference,Decimal.from_float(bound)*Decimal.from_float(radius))
                        cases+=1
        self.assertEqual(cases,240)

    def test_exact_summary_scaling_and_outward_endpoints(self):
        for second,curvature,beta,volume,qnorm in ((F(1,3),F(1,7),F(5,3),F(11),F(3)),(F(1,2**1074),F(0),F(1),F(1),F(1))):
            exact=(F(2,5)*beta**2*second+beta*curvature)/(volume*qnorm**2)
            upper=lipschitz_upper(second,curvature,beta,volume,qnorm)
            self.assertGreaterEqual(F(upper),exact)
            self.assertLess(F(math.nextafter(upper,-math.inf)),exact)
        self.assertEqual(lipschitz_upper(0,0,2,3,4),0.)
        self.assertEqual(lipschitz_upper(5,2,3,4,2),lipschitz_upper(5,2,3,16,1))

    def test_invalid_summaries_and_overflow_rejected(self):
        for args in ((-1,0,1,1,1),(0,-1,1,1,1),(0,0,0,1,1),(1,1,1,0,1),(1,1,1,1,0),
                     (math.nan,1,1,1,1),(1,1,math.inf,1,1),(True,0,1,1,1),('1',0,1,1,1),(1e308,1,1e308,1,1)):
            with self.assertRaises(ValueError):lipschitz_upper(*args)
