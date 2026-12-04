import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).parent/'srf'))
from london_comparison import screening,penetration_depth


class LondonComparisonTests(unittest.TestCase):
    def test_screening_homogeneous_and_zero_thickness_limits(self):
        c1,c2=screening(np.array([0.,100.,500.]),100.,100.)
        np.testing.assert_allclose(c1,1.,atol=2e-15)
        np.testing.assert_allclose(c2,np.exp(np.array([0.,1.,5.])))
        c1,c2=screening(0.,160.,32.)
        self.assertAlmostEqual(c1,5.)
        self.assertEqual(c2,1.)

    def test_born_stiffness_recovers_existing_material_calibration(self):
        lam,_=penetration_depth(89.,3.095321319166544,1.85/18)
        self.assertAlmostEqual(lam,160.,delta=.001)
        clean,_=penetration_depth(89.,0.,.025)
        self.assertAlmostEqual(clean,89.,delta=.001)


if __name__=='__main__':unittest.main()
