import math
import unittest
from unittest.mock import patch
from temperature_residual_witness import witness, evaluate


class CompleteRowWitness(unittest.TestCase):
    def test_sign_and_renormalization(self):
        self.assertAlmostEqual(witness(1,6.,-2.,2.,0.)['residual_ry'],0.)
        self.assertAlmostEqual(witness(1,6.,2.,2.,0.)['residual_ry'],-4.)

    def test_single_failing_row_rejects(self):
        r=witness(64,1e-4,-8e-5,2.,2e-13)
        self.assertTrue(r['rejected'])
        self.assertGreater(r['infinity_norm_lower_bound_ry'],1e-5)

    def test_boundary_and_allowance(self):
        self.assertFalse(witness(1,0.,1e-10,0.,0.)['rejected'])
        self.assertFalse(witness(1,0.,2e-10,0.,1.1e-10)['rejected'])
        self.assertTrue(witness(1,0.,2e-10,0.,0.)['rejected'])

    def test_invalid_inputs(self):
        for index,action,gap,z,bound in ((0,0.,0.,0.,0.),(1,math.nan,0.,0.,0.),
                                       (1,0.,0.,-1.,0.),(1,0.,0.,0.,-1.)):
            with self.subTest(index=index,action=action,z=z,bound=bound):
                with self.assertRaises(ValueError):witness(index,action,gap,z,bound)

    def test_stale_or_wrong_phase_parent(self):
        for phase,temp in (('full',2),('qualification',8.05)):
            with self.subTest(phase=phase,temp=temp):
                m={'phase':phase,'temperature_kelvin':temp}
                with patch('temperature_residual_witness.accepted',return_value=(m,{'temperature_kelvin':2},{})):
                    with self.assertRaises(ValueError):evaluate('manifest','result')


if __name__=='__main__':unittest.main()
