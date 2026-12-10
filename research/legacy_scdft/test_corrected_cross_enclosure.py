from fractions import Fraction as F
import itertools
import math
import unittest
from block_frobenius_algebra import mm, transpose, add, scale, eye, diagonal, squared_frobenius
from corrected_cross_enclosure import corrected_square


def boxes(rows):return [[[float(x), float(x)] for x in row] for row in rows]


class CorrectedCrossEnclosureTest(unittest.TestCase):
    def contains(self, pair, x):
        self.assertLessEqual(F(pair[0]), x);self.assertGreaterEqual(F(pair[1]), x)

    def test_direct_dense_imperfect_inverse(self):
        a=[[F(1,4), F(-1,2)], [F(-3,4), F(1,8)], [F(1,8),F(1,2)]]
        u=[[F(1,2),F(-1,4)], [F(3,4),F(1,8)], [F(1,8), F(1,4)]]
        co=[[F(1,4),F(-1,8),F(1,2)], [F(-1,2),F(3,8),F(1,4)]]
        ci=[[F(-1,2),F(1,4)], [F(3,8),F(-1,4)]]
        do,di=[F(1,2),F(3,4),F(1,8)],[F(1,2),F(1,8)]
        w=[[F(1),F(1,4)], [F(-1,8),F(3,4)]]
        cd=mm(co,diagonal(do));m=add(eye(2),scale(mm(cd,u),-1))
        h,g,k=mm(cd,a),mm(transpose(u),a),mm(transpose(u),u)
        raw=squared_frobenius(mm(a,diagonal(di)))
        result=corrected_square([float(raw)]*2,*(boxes(x) for x in (h,g,ci,w,m,k)),[[float(x)]*2 for x in di])
        t=add(eye(3),mm(mm(u,w),cd))
        expected=squared_frobenius(mm(mm(t,add(a,mm(u,ci))),diagonal(di)))
        self.contains(result['signed_squared_frobenius_interval'],expected)
        ideal=squared_frobenius(mm(add(a,mm(u,mm(w,add(h,ci)))),diagonal(di)))
        self.assertNotEqual(expected,ideal)
        self.assertFalse(result['material_norm_certified'])

    def test_uncertain_scalar_corners_and_interiors(self):
        ranges=[(-.5,.25),(.25,.5),(-.25,.5),(.5,.75),(.75,1.),(.5,1.),(0.,.5)]
        h,g,c,w,m,k,d=ranges
        result=corrected_square([1.,1.],[[h]],[[g]],[[c]],[[w]],[[m]],[[k]],[d])
        samples=[[F(a),(F(a)+F(b))/2,F(b)] for a,b in ranges]
        for hh,gg,cc,ww,mm,kk,dd in itertools.product(*samples):
            low=ww*(hh+cc)+(1-ww*mm)*cc
            self.contains(result['low_intervals'][0][0],low)
            self.contains(result['signed_squared_frobenius_interval'],1+2*dd**2*low*gg+dd**2*low**2*kk)

    def test_signed_negative_not_clamped(self):
        r=corrected_square([0.,0.],[[[0.,0.]]],[[[1.,1.]]],[[[-1.,-1.]]],[[[1.,1.]]],[[[1.,1.]]],[[[1.,1.]]],[[1.,1.]])
        self.assertEqual(r['signed_squared_frobenius_interval'],[-1.,-1.])

    def test_invalid_missing_stale_shapes_and_nonfinite(self):
        args=[[0.,0.]]+[[[[1.,1.]]]]*6+[[[1.,1.]]]
        for index,bad in ((1,[]),(2,[[[0.,math.inf]]]),(3,[[[2.,1.]]]),(4,[[]]),(5,[[[math.nan,1.]]]),(6,[]),(7,[[-1.,1.]])):
            changed=list(args);changed[index]=bad
            with self.assertRaises(ValueError):corrected_square(*changed)
        with self.assertRaises(TypeError):corrected_square(*args[:-1])


if __name__=='__main__':unittest.main()
