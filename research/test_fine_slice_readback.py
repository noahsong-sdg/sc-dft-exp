import unittest
from fine_slice_readback import compare


class SliceTests(unittest.TestCase):
    def test_signed_and_tiny_moment_scales(self):
        for scale in (1.,1e-24,1e-30):
            reference=[scale,-2*scale,0.]
            result=compare([scale*(1+1e-14),-2*scale,0.],reference)
            self.assertLess(result['max_error'],result['bound'])
            with self.assertRaises(ValueError):compare([scale*1.001,-2*scale,0.],reference)
        self.assertEqual(compare([0.],[0.])['bound'],0.)
        with self.assertRaises(ValueError):compare([1e-30],[0.])

    def test_stale_shape_and_nonfinite_reject(self):
        for got,ref in (([],[]),([1],[1,2]),([float('nan')],[1]),([1],[float('inf')])):
            with self.assertRaises(ValueError):compare(got,ref)


if __name__=='__main__':unittest.main()
