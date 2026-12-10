from fractions import Fraction as F
import math
from pathlib import Path
import subprocess
import tempfile
import unittest

from direct_basis_formation import transformed_tile
from joint_projected_tile import tile_covariance
from projected_gram_enclosure import projected_gram


class DirectBasisFormationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=tempfile.TemporaryDirectory();cls.exe=Path(cls.directory.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(Path(__file__).with_name('interval_tile_product.c')),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.directory.cleanup()

    def check_exact(self,columns,transform):
        result=transformed_tile(columns,transform)
        exact=[[sum((F(columns[k][j])*F(transform[k][i]) for k in range(len(columns))),F(0))
                for j in range(len(columns[0]))] for i in range(len(transform[0]))]
        for row,target in zip(result,exact):
            for (lo,hi),value in zip(row,target):
                self.assertLessEqual(F(lo),value);self.assertGreaterEqual(F(hi),value)
        return result,exact

    def test_cancellation_avoids_intermediate_gram_uncertainty(self):
        u=[[1.],[1.],[1.]];s=[[2.**54],[1.],[-2.**54]]
        bounded,exact=self.check_exact(u,s)
        self.assertEqual(bounded,[[[1.,1.]]])
        ordinary=0.
        for k in range(3):ordinary+=u[k][0]*s[k][0]
        self.assertEqual(ordinary,0.)
        old=projected_gram([[[1.-2**-50,1.+2**-50] for _ in range(3)] for _ in range(3)],s)
        self.assertFalse(old['positive_lower_bound'])
        gram=tile_covariance(self.exe,bounded,timeout_s=5)
        self.assertLessEqual(gram[0][0][0],1.)
        self.assertGreaterEqual(gram[0][0][1],1.)
        self.assertLess(gram[0][0][1]-gram[0][0][0],1e-14)
        self.assertTrue(projected_gram(gram,[[1.]])['positive_lower_bound'])

    def test_rectangular_layout_gram_and_unequal_state_counts(self):
        s=[[.3,1.],[-.7,.25],[.125,-.5]]
        for size in (3,5,137):
            u=[[((k+2)*(j+1)%11-5)/8 for j in range(size)] for k in range(3)]
            bounded,z=self.check_exact(u,s);gram=tile_covariance(self.exe,bounded,timeout_s=5)
            for i in range(2):
                for j in range(2):
                    value=sum((x*y for x,y in zip(z[i],z[j])),F(0))
                    self.assertLessEqual(F(gram[i][j][0]),value)
                    self.assertGreaterEqual(F(gram[i][j][1]),value)

    def test_subnormal_rounding_sign_and_cancelling_overflow(self):
        tiny=math.ulp(0.)
        bounded,_=self.check_exact([[tiny,-tiny]],[[.5]])
        self.assertEqual(bounded,[[[0.,tiny],[-tiny,-0.]]])
        self.assertEqual(transformed_tile([[2.**1023],[2.**1023]],[[4.],[-4.]]),[[[0.,0.]]])
        with self.assertRaises(ValueError):transformed_tile([[2.**1023]],[[4.]])

    def test_nonzero_norms_do_not_imply_independence(self):
        bounded,_=self.check_exact([[1.,0.],[0.,1.]],[[1.,1.],[0.,0.]])
        gram=tile_covariance(self.exe,bounded,timeout_s=5)
        self.assertFalse(projected_gram(gram,[[1.,0.],[0.,1.]])['positive_lower_bound'])

    def test_rejects_stale_shapes_nonpoints_and_protocol_overruns(self):
        cases=[([],[[1.]]),([[1.]],[]),([[1.],[2.,3.]],[[1.],[1.]]),
               ([[1.]],[[1.],[2.]]),([[True]],[[1.]]),([[math.nan]],[[1.]]),
               ([[1.]],[[math.inf]]),([[2**53+1]],[[1.]]),([[10**400]],[[1.]]),
               ([[1.]*257],[[1.]]),([[1.]],[[1.]*65]),([[1.]]*65,[[1.]]*65)]
        for u,s in cases:
            with self.subTest(u=str(u)[:30],s=str(s)[:30]):
                with self.assertRaises(ValueError):transformed_tile(u,s)
        self.assertEqual(len(transformed_tile([[1.]*256]*64,[[1.]*64]*64)),64)


if __name__=='__main__':unittest.main()
