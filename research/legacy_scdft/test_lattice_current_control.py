import math
import unittest
from lattice_current_control import band,gap_field,condensation,evaluate


class LatticeCurrentTests(unittest.TestCase):
    def test_band_derivatives_periodicity_and_even_phase_energy(self):
        x,y=.43,1.17;xi,v,h=band(x,y);step=1e-4
        plus=band(x+step,y)[0];minus=band(x-step,y)[0]
        self.assertAlmostEqual((plus-minus)/(2*step),v,delta=1e-8)
        self.assertAlmostEqual((plus-2*xi+minus)/step**2,h,delta=1e-7)
        for a,b in zip(band(x+2*math.pi,y),band(x,y)):self.assertAlmostEqual(a,b,delta=2e-15)
        self.assertAlmostEqual(condensation(x,y,.01,4.,.4),condensation(x,y,-.01,4.,.4),delta=1e-15)

    def test_uniform_and_normal_independent_lattice_limit(self):
        normal=evaluate(64,4.,'normal');self.assertEqual(normal['twice_hartree_slope'],0.)
        row=evaluate(64,4.,'uniform')
        self.assertAlmostEqual(row['twice_hartree_slope'],row['conventional_form'],delta=1e-9)
        self.assertEqual(row['gap_gradient_term'],0.)

    def test_varying_gap_requires_gradient_and_matches_free_energy(self):
        row=evaluate(64,4.,'varying',(.02,.01))
        self.assertGreater(abs(row['gap_gradient_term']),1e-5)
        self.assertLess(abs(row['integrated_identity_error']),1e-9)
        a,b=(row['phase_stiffness'][str(q)] for q in (.02,.01))
        self.assertAlmostEqual((4*b-a)/3,row['twice_hartree_slope'],delta=2e-7)
        x,y=.7,.2;step=1e-5
        self.assertAlmostEqual((gap_field(x+step,y,'varying')[0]-gap_field(x-step,y,'varying')[0])/(2*step),gap_field(x,y,'varying')[1],delta=1e-10)

    def test_invalid_model_context(self):
        for nodes,beta,kind in ((0,4.,'uniform'),(64,0.,'uniform'),(64,float('nan'),'uniform'),(64,4.,'unknown')):
            with self.assertRaises(ValueError):evaluate(nodes,beta,kind)


if __name__=='__main__':unittest.main()
