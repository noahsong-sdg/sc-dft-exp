from fractions import Fraction as F
import math
import unittest
from block_frobenius_algebra import mm,transpose,squared_frobenius
from projected_error_bound import operator_bound


class ProjectedErrorBoundTest(unittest.TestCase):
    def test_frobenius_above_one_and_operator_bound_below_one(self):
        # Exact dyadic E=diag(13/16,13/16,1/64), Z=(e1,e2).
        e=[[F(13,16),F(0),F(0)],[F(0),F(13,16),F(0)],[F(0),F(0),F(1,64)]]
        z=[[F(1),F(0)],[F(0),F(1)],[F(0),F(0)]]
        y=mm(transpose(z),e);total=squared_frobenius(e)
        self.assertGreater(total,1)
        report=operator_bound(float(total),float(F(13,16)**2),float(squared_frobenius(y)),1.,1.)
        exact=F(13,16)**2+F(1,64)**2
        self.assertEqual(report['operator_square_upper'],float(exact))
        self.assertLess(report['operator_upper'],1.)
        self.assertGreaterEqual(F(report['operator_upper'])**2,exact)
        self.assertFalse(report['material_norm_certified'])

    def test_nonorthogonal_basis_with_independent_gram_bounds(self):
        e=[[F(13,16),F(0),F(0)],[F(0),F(13,16),F(0)],[F(0),F(0),F(1,64)]]
        z=[[F(1),F(1,16)],[F(0),F(1)],[F(0),F(0)]]
        y=mm(transpose(z),e);gram=mm(transpose(z),z)
        # Exact Gershgorin eigenvalue enclosure and induced 1/inf norm bound.
        a=min(gram[i][i]-sum(abs(x) for j,x in enumerate(gram[i]) if j!=i) for i in range(2))
        b=max(gram[i][i]+sum(abs(x) for j,x in enumerate(gram[i]) if j!=i) for i in range(2))
        spectral=max(sum(abs(x) for x in col) for col in zip(*y))*max(sum(abs(x) for x in row) for row in y)
        total=squared_frobenius(e);yf=squared_frobenius(y)
        report=operator_bound(float(total),float(spectral),float(yf),float(a),float(b))
        exact=total+spectral/a-yf/b
        self.assertGreater(total,1);self.assertLess(report['operator_upper'],1.)
        self.assertGreaterEqual(F(report['operator_square_upper']),exact)
        self.assertGreaterEqual(report['operator_upper'],float(F(13,16)))

    def test_full_subspace_and_loose_subspace(self):
        exact=operator_bound(2.,1.,2.,1.,1.)
        self.assertEqual(exact['operator_upper'],1.)
        loose=operator_bound(2.,2.,0.,1.,1.)
        self.assertEqual(loose['operator_square_upper'],2.)
        self.assertFalse(loose['improves_frobenius'])

    def test_underflow_and_reject_invalid_or_inconsistent_bounds(self):
        tiny=math.ulp(0.)
        r=operator_bound(tiny,0.,0.,1.,1.)
        self.assertGreaterEqual(F(r['operator_upper'])**2,F(tiny))
        for args in ((1.,1.,1.,0.,1.),(1.,1.,1.,2.,1.),(-1.,1.,1.,1.,1.),
                     (1.,math.nan,1.,1.,1.),(1.,1.,math.inf,1.,1.),(0.,0.,1.,1.,1.)):
            with self.assertRaises(ValueError):operator_bound(*args)


if __name__=='__main__':unittest.main()
