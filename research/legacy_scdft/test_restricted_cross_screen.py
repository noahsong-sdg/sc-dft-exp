from fractions import Fraction as F
import math
import unittest
from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal,squared_frobenius
from restricted_cross_screen import screen


class RestrictedCrossScreenTest(unittest.TestCase):
    def test_rank_two_exact_direct_columns_and_imperfect_inverse(self):
        a=[[F(1,4),F(-1,2),F(3,8)],[F(-3,4),F(1,8),F(1,2)]]
        u=[[F(1,2),F(-1,4)],[F(3,4),F(1,8)]]
        cr=[[F(1,4),F(-1,8)],[F(-1,2),F(3,8)]]
        cl=[[F(-1,2),F(1,4),F(1,8)],[F(3,8),F(-1,4),F(1,2)]]
        dr,dl=[F(1,2),F(3,4)],[F(1,2),F(0),F(1,8)]
        w=[[F(1),F(1,4)],[F(-1,8),F(3,4)]]
        cd=mm(cr,diagonal(dr));m=add(eye(2),scale(mm(cd,u),-1))
        h,g,gram=mm(cd,a),mm(transpose(u),a),mm(transpose(u),u)
        raw=squared_frobenius(mm(a,diagonal(dl)))
        point=lambda rows:[[float(x) for x in row] for row in rows]
        actual=screen(*(point(x) for x in (h,g,cl,w,m,gram)),list(map(float,dl)),float(raw))
        t=add(eye(2),mm(mm(u,w),cd))
        direct=mm(mm(t,add(a,mm(u,cl))),diagonal(dl))
        expected=squared_frobenius(direct)
        self.assertEqual(actual['squared_frobenius_point'],float(expected))
        self.assertGreater(actual['stored_inverse_residual_max'],0)
        self.assertFalse(actual['outward_certified']);self.assertFalse(actual['full_space_norm_measured'])
        # The ideal-inverse formula is wrong for this stored W.
        ideal=mm(add(a,mm(u,mm(w,add(h,cl)))),diagonal(dl))
        self.assertNotEqual(squared_frobenius(ideal),expected)

    def test_cancellation_is_not_clamped(self):
        with self.assertRaisesRegex(ValueError,'do not clamp'):
            screen([[0.]],[[1.]],[[-1.]],[[1.]],[[1.]],[[1.]],[1.],0.)
        result=screen([[0.]],[[1.]],[[-1.]],[[1.]],[[1.]],[[1.]],[1.],1.)
        self.assertEqual(result['squared_frobenius_point'],0.)

    def test_bad_shape_sign_nonfinite_and_overflow(self):
        good=[[[0.]],[[0.]],[[0.]],[[1.]],[[1.]],[[1.]],[1.],0.]
        for index,bad in ((0,[]),(1,[[0.,0.]]),(3,[[math.nan]]),(6,[-1.]),(7,-1.),(7,math.inf)):
            args=list(good);args[index]=bad
            with self.assertRaises(ValueError):screen(*args)
        args=list(good);args[0]=[[1e308]];args[3]=[[1e308]]
        with self.assertRaises(ValueError):screen(*args)


if __name__=='__main__':unittest.main()
