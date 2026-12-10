from fractions import Fraction as F
import unittest

from block_frobenius_algebra import mm,transpose,diagonal,squared_frobenius
from inverse_irreducible_floor import lower_floor


class InverseIrreducibleFloorTest(unittest.TestCase):
    def test_nonorthogonal_basis_nonsymmetric_model_every_candidate(self):
        z=[[F(2),F(0)],[F(0),F(3)],[F(0),F(0)]]
        l=[[F(0),F(1,3),F(1,2)],[F(2,5),F(0),F(1,7)],[F(3,2),F(1,4),F(1,5)]]
        v=mm(transpose(z),l);c=mm(v,transpose(v));raw=squared_frobenius(l)
        # Binary-exact outward endpoints around the rational target.
        def box(x):
            import math
            y=float(x);return [math.nextafter(y,-math.inf),math.nextafter(y,math.inf)]
        result=lower_floor(box(raw),[[box(x) for x in row] for row in c],4)
        floor=F(result['squared_frobenius_lower']);self.assertGreater(floor,0)
        for k in ([[F(0)]*2 for _ in range(2)],diagonal([F(-1),F(1,2)]),[[F(1),F(2)],[F(-3),F(4)]]):
            w=[[v[i][j]-transpose(z)[i][j] for j in range(3)] for i in range(2)]
            correction=mm(mm(z,k),w);e=[[l[i][j]+correction[i][j] for j in range(3)] for i in range(3)]
            self.assertLessEqual(floor,squared_frobenius(e))
        complement=sum((x*x for x in l[2]),F(0))
        self.assertLessEqual(floor,complement)
        self.assertFalse(result['operator_norm_failure_proved'])

    def test_boundary_interval_extremes_and_scope(self):
        self.assertTrue(lower_floor([3,4],[[[2,2]]],1)['family_frobenius_certificate_excluded'])
        self.assertFalse(lower_floor([3,4],[[[2,2.01]]],1)['family_frobenius_certificate_excluded'])
        self.assertEqual(lower_floor([0,2],[[[2,3]]],.5)['squared_frobenius_lower'],0)
        r=lower_floor([5,6],[[[1,2]]],2)
        self.assertEqual(r['squared_frobenius_lower'],4)
        self.assertTrue(r['input_moment_and_gram_provenance_required'])
        self.assertFalse(r['physical_response_verified'])

    def test_frobenius_obstruction_does_not_imply_operator_failure(self):
        # L=.75 I_3, Z=e1: the uncorrected operator norm is .75<1,
        # while the unavoidable two complementary rows have Frobenius²=1.125.
        result=lower_floor([1.6875,1.6875],[[[.5625,.5625]]],1)
        self.assertEqual(result['squared_frobenius_lower'],1.125)
        self.assertTrue(result['family_frobenius_certificate_excluded'])
        self.assertFalse(result['operator_norm_failure_proved'])

    def test_invalid_domain_rejects(self):
        for a in (0,-1,True,float('inf'),float('nan')):
            with self.assertRaises(ValueError):lower_floor([1,2],[[[0,1]]],a)
        for c in ([],[[[0,1]],[[0,1]]],[[[-2,-1]]],[[[1,1],[2,3]],[[4,5],[1,1]]]):
            with self.assertRaises(ValueError):lower_floor([1,2],c,1)
        with self.assertRaises(ValueError):lower_floor([-2,-1],[[[0,1]]],1)
        with self.assertRaises(ValueError):lower_floor([2,1],[[[0,1]]],1)


if __name__=='__main__':unittest.main()
