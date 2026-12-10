import math
import unittest
from band7_thermal_reconstruction import missing_bound,summary
from anisotropic_moment_analysis import coefficients


class Band7ThermalTests(unittest.TestCase):
    def test_missing_bound_encloses_coefficients_with_signed_absolute_weights(self):
        for beta in (1.,100.,19613.355577892344):
            for xi in (0.,-1e-4,.01):
                for gap in (1e-6,.01,1.):
                    value=coefficients(xi,gap,beta)[0]
                    self.assertGreaterEqual(value,0.)
                    self.assertLessEqual(3*value,missing_bound(beta,xi,3.))
        self.assertAlmostEqual(coefficients(0.,math.log(3)/6,6.)[0],1.5)

    def test_zero_weight_and_underflow_have_distinct_bounds(self):
        self.assertEqual(missing_bound(100.,1.,0.),0.)
        self.assertGreater(missing_bound(100.,100.,1.),0.)
        self.assertGreater(missing_bound(19613.,.011,1.),0.)
        for args in ((0.,1.,1.),(1.,1.,-1.),(1.,float('nan'),1.)):
            with self.assertRaises(ValueError):missing_bound(*args)

    def test_energy_cancellation_retains_absolute_scale_and_missing_interval(self):
        def row(value):
            return dict(coefficient_interpolation=value,gap_interpolation=2*value,
                        coefficient_absolute_sum=abs(value),gap_absolute_sum=2*abs(value))
        result=summary([[row(1e8),row(2.)],[row(-1e8),row(3.)],[row(1.),row(4.)]],[.01,.02])
        self.assertEqual(result['coefficient_interpolation']['totals'],[1.,9.])
        for method,data in result.items():
            for total,(lower,upper) in zip(data['totals'],data['intervals']):
                self.assertLess(lower,total-.03)
                self.assertGreater(upper,total+.03)
        with self.assertRaises(ValueError):summary([[row(0),row(0)]],[])


if __name__=='__main__':unittest.main()
