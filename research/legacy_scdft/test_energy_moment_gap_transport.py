from decimal import Decimal, localcontext
from fractions import Fraction as F
import math
import unittest

from energy_moment_gap_transport import derivative_bounds, lipschitz_upper
from test_moment_response_gap_transport import response


class EnergyMomentGapTransportTest(unittest.TestCase):
    def test_finite_perturbations_against_independent_decimal_response(self):
        cases=0
        for beta in (.5,4.,40.,20000.):
            for x in (0.,1e-12,.0001,-.2,2.):
                for gap in (0.,1e-10,.00001,.3):
                    for radius in (1e-12,.000003,.2):
                        bound=lipschitz_upper(iter([(x,-.7,-.3,.4)]),beta,1.,1.)
                        with localcontext() as ctx:
                            ctx.prec=80
                            difference=abs(response(x,gap-radius,-.7,-.3,.4,beta)-response(x,gap,-.7,-.3,.4,beta))
                            self.assertLessEqual(difference,Decimal.from_float(bound)*Decimal.from_float(radius))
                        cases+=1
        self.assertEqual(cases,240)

    def test_exact_floor_boundary_signed_energy_and_retained_tails(self):
        for x in (0.,math.nextafter(4.,0.),4.,-4.,1e308):
            t,h=derivative_bounds(x,1.)
            n=min(1075,int(abs(F(x))))
            exact_t=min(F(2,5),F(4,2**n))
            exact_h=min(F(1),F(8,5)/abs(F(x))) if x else F(1)
            for upper,exact in ((t,exact_t),(h,exact_h)):
                self.assertGreaterEqual(F(upper),exact)
                self.assertLess(F(math.nextafter(upper,-math.inf)),exact)
            self.assertEqual((t,h),derivative_bounds(-x,1.))
        self.assertGreater(derivative_bounds(1e308,1.)[0],0.)
        self.assertLess(derivative_bounds(4.,1.)[0],derivative_bounds(math.nextafter(4.,0.),1.)[0])

    def test_streamed_sum_exact_containment_and_normalization(self):
        terms=[(4.,F(-1,3),F(-1,7),F(2,3)),(0.,F(1,5),F(3),F(-4))]
        exact=sum(abs(w*m)*F(derivative_bounds(x,2.)[0])+abs(w*h)*F(derivative_bounds(x,2.)[1]) for x,w,m,h in terms)/F(12)
        upper=lipschitz_upper(iter(terms),2.,3.,2.)
        self.assertGreaterEqual(F(upper),exact)
        self.assertLess(F(math.nextafter(upper,-math.inf)),exact)
        self.assertEqual(lipschitz_upper([],2.,1.,1.),0.)

    def test_invalid_domains_nonfinite_and_endpoint_overflow(self):
        for x,beta in ((math.nan,1.),(0.,0.),(0.,math.inf),(0.,1e308),(True,1.)):
            with self.assertRaises(ValueError):derivative_bounds(x,beta)
        for terms,beta,volume,q in (([],0,1,1),([],1,0,1),([],1,1,0),([(0,1,math.nan,1)],1,1,1),([(0,1,1)],1,1,1)):
            with self.assertRaises(ValueError):lipschitz_upper(terms,beta,volume,q)
