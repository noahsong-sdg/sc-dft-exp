from fractions import Fraction as F
import math
import unittest

from column_curvature_bound import column_lipschitz_upper


class ColumnCurvatureTest(unittest.TestCase):
    def test_exact_endpoint_and_frobenius_improvement(self):
        for squares, ell in (([25., 4.], [2., 9.]), ([0., 0.], [1., 3.]),
                             ([2., 7.], [.3, .4]), ([5e-324], [5e-324])):
            k=column_lipschitz_upper(squares, ell)
            target=max(F(s)*F(e)**2 for s,e in zip(squares,ell))
            self.assertGreaterEqual(F(k)**2,target)
        # Identical columns: Frobenius is sqrt(n) too large for this nonlinear bound.
        self.assertEqual(column_lipschitz_upper([1.]*1024,[1.]*1024),1.)
        self.assertEqual(math.sqrt(sum([1.]*1024)),32.)

    def test_independent_bilinear_action_and_attained_bound(self):
        columns=((3,4),(0,2),(-3,-4))
        ell=(2,3,2)
        k=column_lipschitz_upper([sum(x*x for x in c) for c in columns],ell)
        for e in ((1,0,0),(0,1,0),(1,-2,3),(-4,3,1)):
            for v in ((1,0,0),(0,0,1),(2,-1,3),(-1,3,2)):
                # Constant second derivatives ell_j attain the scalar envelope.
                image=[sum(c[i]*l*a*b for c,l,a,b in zip(columns,ell,e,v)) for i in range(2)]
                self.assertLessEqual(sum(F(x)**2 for x in image),
                                     F(k)**2*sum(x*x for x in e)*sum(x*x for x in v))
        self.assertEqual(k,10.)  # e=v=(1,0,0) attains this value.

    def test_missing_mismatched_and_invalid_bounds_rejected(self):
        for s,e in (([],[]),([1.],[]),([1.,2.],[1.]),([-1.],[1.]),
                    ([1.],[-1.]),([math.inf],[1.]),([1.],[math.nan]),
                    ([True],[1.]),([1.],['1'])):
            with self.assertRaises(ValueError):column_lipschitz_upper(s,e)


if __name__ == '__main__':unittest.main()
