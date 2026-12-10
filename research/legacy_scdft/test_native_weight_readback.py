import array
from fractions import Fraction as F
from pathlib import Path
import tempfile
import unittest
from native_weight_readback import check


class NativeWeightReadbackTest(unittest.TestCase):
    def write(self,path,values):path.write_bytes(array.array('d',values).tobytes())

    def test_all_endpoint_and_interior_errors_enclosed_even_outside_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory);native=p/'native';reference=p/'reference'
            self.write(native,[.1,.6]);self.write(reference,[.09,.11,.5,.55])
            errors,report=check(native,reference,2)
            for j,(v,lo,hi) in enumerate([(.1,.09,.11),(.6,.5,.55)]):
                for true in (F(lo),(F(lo)+F(hi))/2,F(hi)):
                    self.assertGreaterEqual(F(errors[j]),abs(F(v)-true))
            self.assertEqual(report['native_points_outside_reference_intervals'],1)
            self.assertIsNotNone(report['maximum_relative_error_upper'])
            self.assertFalse(report['physical_response_verified'])

    def test_zero_bounds_do_not_create_relative_claim(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory);self.write(p/'n',[0.]);self.write(p/'r',[0.,0.])
            errors,report=check(p/'n',p/'r',1)
            self.assertEqual(errors.tolist(),[0.]);self.assertIsNone(report['maximum_relative_error_upper'])

    def test_stale_shape_nonfinite_and_invalid_intervals_reject(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)
            for native,reference in [([1.],[]),([float('nan')],[0.,1.]),([1.],[2.,1.]),([-1.],[0.,1.]),([1.],[-1.,1.])]:
                self.write(p/'n',native);self.write(p/'r',reference)
                with self.assertRaises(ValueError):check(p/'n',p/'r',1)
            with self.assertRaises(ValueError):check(p/'n',p/'r',True)
