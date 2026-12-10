import math
import unittest

from paired_coefficient_moments import collect, summary, split
from anisotropic_moment_analysis import coefficients


class PairedCoefficientMomentTests(unittest.TestCase):
    def test_signed_cancelling_marginal_and_symmetric_product_identity(self):
        left=summary([(1.,2.,3.),(2.,5.,-3.)])
        right=summary([(2.,3.,-1.),(1.,7.,4.)])
        self.assertEqual(left['moment'],0.)
        parts=split(left,right)
        self.assertAlmostEqual(sum(parts[k] for k in ('moment_marginal','mean_coefficient','centered_product','unmatched')),left['response']-right['response'])
        reverse=split(right,left)
        for k in ('moment_marginal','mean_coefficient','centered_product'):
            self.assertAlmostEqual(parts[k],-reverse[k])
        scaled=summary([(10.,2.,3.),(20.,5.,-3.)])
        self.assertEqual(scaled['mean_coefficient'],left['mean_coefficient'])
        self.assertEqual(scaled['centered'],left['centered'])

    def test_isolated_effects_unmatched_and_invalid_weights(self):
        a=summary([(1.,2.,3.),(1.,2.,4.)]);b=summary([(1.,2.,1.),(1.,2.,2.)])
        self.assertEqual(split(a,b)['mean_coefficient'],0.)
        self.assertEqual(split(a,b)['centered_product'],0.)
        c=summary([(1.,3.,3.),(1.,3.,4.)])
        self.assertEqual(split(a,c)['moment_marginal'],0.)
        self.assertEqual(split(a,None)['unmatched'],a['response'])
        self.assertEqual(split(None,a)['unmatched'],-a['response'])
        for samples in ([],[(0.,1.,2.)],[(-1.,1.,2.)],[(1.,float('nan'),2.)]):
            with self.assertRaises(ValueError):summary(samples)

    def test_native_energy_band_layout_and_single_state_exclusion(self):
        dims=[2,1,1,1,2];physical=[.01,10.];counts=[3,3,3]
        raw=dict(xi0=[-.01,.01],dx0=[.5,.5],second=[4.,5.,6.,7.],curvature=[3.,2.,1.,0.])
        averaged=dict(dos=[1.,2.,3.,4.])
        state=dict(xi=[-.01,.01,.2]*2,kindx=[1]*6,bindx=[1,1,2]*2)
        gap=[.0001]*6;groups=collect(dims,physical,raw,averaged,counts,state,gap,1000.)
        self.assertEqual(len(groups),4)
        for (band,xi,term),sides in groups.items():
            self.assertEqual(band,1);ix=raw['xi0'].index(xi)
            for side,samples in enumerate(sides):
                self.assertEqual(len(samples),1)
                w,c,m=samples[0];j=ix+2*side
                expected=coefficients(xi,.0001,1000.)[0 if term=='thermal' else 1]
                self.assertEqual(w,.5*averaged['dos'][j]);self.assertEqual(c,expected)
                field='second' if term=='thermal' else 'curvature'
                self.assertEqual(m,.5*raw[field][j]/.001)
                self.assertTrue(math.isfinite(c*m))
