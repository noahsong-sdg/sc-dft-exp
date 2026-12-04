import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).parent/'srf'))
from gradient_screen import expansion,predict,mode_summary
from gradient_curvature import curvature,homogeneous_state
from stability import bulk_gap,matsubara_rule


class GradientScreenTests(unittest.TestCase):
    def test_signed_expansion_retains_odd_coupling_and_quadratic_dispersion(self):
        def kernel(p):
            x,y=p
            return np.array([[2+x*y,3*x],[4*y,1+x*x+2*y*y]])
        coefficients=expansion(kernel,[.3,.7],1/128)
        np.testing.assert_allclose(predict(coefficients),kernel([.3,.7]),atol=2e-11)
        np.testing.assert_allclose(predict(coefficients,-1),kernel([-.3,-.7]),atol=2e-11)

    def test_diffusive_denominator_exposes_high_wave_failure(self):
        kernel=lambda p:np.array([[1/(1+np.dot(p,p))]])
        coefficients=expansion(kernel,[0.,1.],1/256)
        self.assertLess(abs(predict(coefficients,.1)[0,0]-kernel([0,.1])[0,0]),1e-4)
        self.assertGreater(abs(predict(coefficients)[0,0]-kernel([0,1.])[0,0]),.49)
        with self.assertRaisesRegex(ValueError,'positive'):
            expansion(kernel,[0.,1.],0)

    def test_mode_units_and_missing_grid_are_explicit(self):
        case=dict(widths=[[1.,1.],[]]);mode=dict(layer=0,wave=1.,mode=[1.,1.,0.,2.,2.])
        s=mode_summary(case,mode)
        self.assertEqual(s['normal_rms'],0.)
        self.assertEqual(s['sample_cells'],[0,1])
        with self.assertRaisesRegex(ValueError,'Coating'):
            mode_summary(case,dict(mode,layer=1))

    def test_material_curvature_relaxes_gap_and_rejects_bad_energy_blocks(self):
        h=np.array([[2.,0.,1.],[0.,3.,0.],[1.,0.,.4]])
        r=np.zeros((4,3));r[0]=h[0];r[2:]=-2*np.sqrt(6)/np.pi*h[1:]
        self.assertAlmostEqual(curvature(r),-.1)
        r[0,0]=-1
        with self.assertRaisesRegex(ValueError,'positive'):
            curvature(r)

    def test_screen_bracket_handles_previous_high_momentum_failure(self):
        ratio=1.85/18;factor=2*ratio*np.exp(.5772156649015329);nodes,weights=matsubara_rule(8)
        state=homogeneous_state(1.7,6.190642638333088,factor*(nodes+.5),factor*weights,bulk_gap(ratio))
        self.assertLess(abs(state['residual']),1e-11)
        self.assertTrue(.6<state['gap']<1.)


if __name__=='__main__':unittest.main()
