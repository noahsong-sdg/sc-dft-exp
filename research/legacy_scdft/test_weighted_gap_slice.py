import unittest
from weighted_gap_slice import stencil,contract,compare_reference
from anisotropic_moment_analysis import coefficients


class WeightedSliceTests(unittest.TestCase):
    def test_native_order_dyadic_weights_and_shifted_boundary(self):
        self.assertEqual(stencil(0,0),[(0,1.),(1,0.),(8,0.),(9,0.),(64,0.),(65,0.),(72,0.),(73,0.)])
        self.assertEqual(stencil(0,1),[(511,.125),(504,.125),(455,.125),(448,.125),
                                             (63,.125),(56,.125),(7,.125),(0,.125)])
        for side in (0,1):
            for point in (1,31,32,1023,1024,32767):
                nodes=stencil(point,side)
                self.assertEqual(sum(w for _,w in nodes),1.)
                self.assertTrue(all(0<=i<512 and 0<=w<=1 for i,w in nodes))

    def test_constant_field_and_signed_weights(self):
        weights=[0.]*32768;weights[1]=2.;weights[31]=-.5
        gaps=[[.01]*512,[.01]*512];want=1.5*coefficients(.02,.01,100.)[0]
        for row in contract(weights,gaps,.02,100.):
            self.assertAlmostEqual(row['coefficient_interpolation'],want)
            self.assertAlmostEqual(row['gap_interpolation'],want)
            self.assertEqual(row['nonzero_weight_points'],2)

    def test_nonlinearity_is_measured_without_filling_missing_nodes(self):
        weights=[0.]*32768;weights[1]=1.
        left=[.01]*512;left[1]=.02
        result=contract(weights,[left,[.01]*512],.02,100.)
        self.assertNotEqual(result[0]['coefficient_interpolation'],result[0]['gap_interpolation'])
        with self.assertRaises(ValueError):contract(weights,[left[:-1],left],.02,100.)

    def test_stale_nonfinite_and_reference_bound_reject(self):
        with self.assertRaises(ValueError):stencil(-1,0)
        with self.assertRaises(ValueError):contract([0.],[[],[]],.02,100.)
        self.assertEqual(compare_reference(1.,1.,1.)['error'],0.)
        with self.assertRaises(ValueError):compare_reference(1.001,1.,1.)
        with self.assertRaises(ValueError):compare_reference(float('nan'),1.,1.)


if __name__=='__main__':unittest.main()
