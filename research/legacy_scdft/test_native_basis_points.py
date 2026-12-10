from fractions import Fraction as F
import math
import unittest

from direct_basis_formation import transformed_tile
from joint_summary_tile_enclosure import coefficients
from native_basis_points import point_tile


class NativeBasisPointsTest(unittest.TestCase):
    def test_formation_error_is_required_even_when_center_is_zero(self):
        tiny=math.ulp(0.);tile=point_tile([[[0.,tiny]]])
        self.assertEqual(tile,dict(points=[[0.]],maxima=[0.],formation_errors=[tiny]))
        a=F(2.**1000);target=F(tiny)*a
        old=coefficients(1,[0.],[0.])[0]
        new=coefficients(1,tile['maxima'],tile['formation_errors'])[0]
        self.assertGreater(target,old[0]*a+old[2])
        self.assertLessEqual(target,new[0]*a+new[2])

    def test_exact_formed_basis_and_uncertain_native_entries(self):
        u=[[1.,.25,-.5],[1.,.5,.125],[1.,-.75,.5]]
        s=[[2.**54,1.],[1.,-.25],[-2.**54,.5]]
        basis=transformed_tile(u,s);tile=point_tile(basis);a=[.25,-.5,.125]
        aerror=F(1,2**40);amax=max(map(abs,a))
        for row,(alpha,beta,constant) in enumerate(coefficients(
                len(a),tile['maxima'],tile['formation_errors'])):
            center=0.
            for x,y in zip(tile['points'][row],a):center+=x*y
            exact=[sum((F(u[k][j])*F(s[k][row]) for k in range(3)),F(0))
                   for j in range(len(a))]
            radius=alpha*F(amax)+beta*aerror+constant
            for signs in ((1,1,1),(-1,-1,-1),(1,-1,1)):
                target=sum((z*(F(x)+sign*aerror) for z,x,sign in zip(exact,a,signs)),F(0))
                self.assertLessEqual(abs(target-F(center)),radius)
            for j,z in enumerate(exact):
                self.assertLessEqual(abs(z-F(tile['points'][row][j])),F(tile['formation_errors'][row]))

    def test_overflow_safe_midpoints_and_exact_interval_coverage(self):
        largest=float.fromhex('0x1.fffffffffffffp+1023');adjacent=math.nextafter(1.,math.inf)
        basis=[[[largest,largest],[-largest,largest],[1.,adjacent],[-math.ulp(0.),0.]]]
        tile=point_tile(basis)
        for pair,p in zip(basis[0],tile['points'][0]):
            self.assertTrue(math.isfinite(p));self.assertLessEqual(pair[0],p);self.assertLessEqual(p,pair[1])
            for endpoint in pair:self.assertLessEqual(abs(F(endpoint)-F(p)),F(tile['formation_errors'][0]))
        self.assertEqual(tile['maxima'],[largest])
        self.assertEqual(tile['formation_errors'],[largest])
        self.assertEqual(point_tile([[[.125,.125],[-.25,-.25]]])['formation_errors'],[0.])

    def test_protocol_and_stale_interval_rejection(self):
        for basis in ([],[[]],[[[0.,0.]],[[0.,0.],[1.,1.]]],[[[1.,0.]]],
                      [[[0.]]],[[[False,0.]]],[[[0.,math.inf]]],[[[math.nan,0.]]],
                      [[[0.,2**53+1]]],[[[0.,0.]]]*65,[[[0.,0.]]*257]):
            with self.subTest(basis=str(basis)[:40]):
                with self.assertRaises(ValueError):point_tile(basis)
        result=point_tile([[[0.,0.]]*256 for _ in range(64)])
        self.assertEqual(result['formation_errors'],[0.]*64)


if __name__=='__main__':unittest.main()
