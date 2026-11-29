from fractions import Fraction as F
import itertools
import math
import unittest
from block_frobenius_enclosure import outward
from stored_kernel_normalization_error import entry_error


class NormalizationErrorTest(unittest.TestCase):
    def test_actual_rounded_operations_and_exact_targets(self):
        epsilon=2.**-40
        cases=[(.1,.3,.2),(-.7,.9,-.5),(1e-300,1e-20,math.nextafter(-1.,0.)),
               (math.ulp(0.),.5,0.),(1e300,1e-300,1e308),(0.,1.,1.)]
        for k,what,z in cases:
            q=1+F(z);p=float(-F(k)*F(what));ahat=float(F(p)/F(float(q)))
            bound=entry_error(abs(ahat),outward(q,False),epsilon)
            for sign in (-1,1):
                w=F(what)/(1+sign*F(epsilon));exact=-F(k)*w/q
                self.assertGreaterEqual(F(bound),abs(F(ahat)-exact),(k,what,z))

    def test_all_independent_relative_and_underflow_error_corners(self):
        u,eta,epsilon=F(1,2**53),F(1,2**1075),F(1,2**40)
        q,a0=F(1,2**53),F(-1,32)
        for signs in itertools.product((-1,1),repeat=6):
            dp,dq,da,ep,ea,dw=signs
            p=a0*q*(1+dp*u)+ep*eta
            ahat=p/(q*(1+dq*u))*(1+da*u)+ea*eta
            true=a0/(1+dw*epsilon)
            bound=entry_error(outward(abs(ahat),True),float(q),float(epsilon))
            self.assertGreaterEqual(F(bound),abs(ahat-true))

    def test_underflow_is_retained_without_weight_error(self):
        tiny=math.ulp(0.)
        # Product rounds to zero while exact normalization is positive.
        exact=F(tiny)/2/F(2.**-53)
        self.assertGreaterEqual(F(entry_error(0.,2.**-53,0.)),exact)
        self.assertGreater(entry_error(0.,1.,0.),0.)

    def test_invalid_domain_and_overflow_rejected(self):
        for args in ((-1.,1.,0.),(1.,0.,0.),(1.,2.**-54,0.),(1.,1.,-1.),
                     (1.,1.,1.),(math.nan,1.,0.),(1.,math.inf,0.)):
            with self.assertRaises(ValueError):entry_error(*args)
        with self.assertRaises(ValueError):entry_error(1e308,1.,math.nextafter(1.,0.))
