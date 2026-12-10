from fractions import Fraction as F
import json
import math
import unittest

from block_frobenius_algebra import mm, transpose
from projected_gram_enclosure import projected_gram


class ProjectedGramTest(unittest.TestCase):
    def test_exact_transformed_original_factor_and_gershgorin(self):
        u = [[F(1), F(1, 8)], [F(0), F(1)], [F(-1, 2), F(1, 4)]]
        k = mm(transpose(u), u)
        s = [[1., -0.25], [0.5, 1.]]
        z = mm(u, [[F(x) for x in row] for row in s])
        exact = mm(transpose(z), z)
        intervals = [[[float(x)-2**-20, float(x)+2**-20] for x in row] for row in k]
        result = projected_gram(intervals, s)
        for i in range(2):
            for j in range(2):
                lo, hi = result['gram_intervals'][i][j]
                self.assertLessEqual(F(lo), exact[i][j])
                self.assertGreaterEqual(F(hi), exact[i][j])
        # Exact characteristic-polynomial PSD test for H-aI and bI-H.
        a, b = F(result['gram_eigenvalue_lower']), F(result['gram_eigenvalue_upper'])
        for x, y in ((exact[0][0]-a, exact[1][1]-a), (b-exact[0][0], b-exact[1][1])):
            self.assertGreaterEqual(x, 0); self.assertGreaterEqual(y, 0)
            self.assertGreaterEqual(x*y-exact[0][1]**2, 0)
        self.assertTrue(result['positive_lower_bound'])
        self.assertFalse(result['full_space_norm_certified'])
        self.assertEqual(json.loads(json.dumps(result)), result)

    def test_rejects_uncertain_full_basis_but_certifies_selected_subspace(self):
        k = [[[1., 1.], [0., 0.]], [[0., 0.], [-2**-40, 2**-40]]]
        full = projected_gram(k, [[1., 0.], [0., 1.]])
        self.assertFalse(full['positive_lower_bound'])
        selected = projected_gram(k, [[1.], [0.]])
        self.assertEqual(selected['gram_eigenvalue_lower'], 1.)
        self.assertEqual(selected['gram_eigenvalue_upper'], 1.)

    def test_underflow_outward_and_symmetric_interval_intersection(self):
        tiny = math.ulp(0.)
        r = projected_gram([[[tiny, tiny]]], [[0.5]])
        self.assertEqual(r['gram_intervals'], [[[0., tiny]]])
        self.assertFalse(r['positive_lower_bound'])
        r = projected_gram([[[1., 1.], [-1., 1.]], [[0., 0.], [1., 1.]]], [[1., 0.], [0., 1.]])
        self.assertEqual(r['gram_eigenvalue_lower'], 1.)

    def test_invalid_shapes_nonfinite_and_contradictory_symmetry(self):
        for k, s in (([], []), ([[[1., 1.]]], []), ([[[1., 1.]]], [[]]),
                     ([[[1., 1.]]], [[math.nan]]), ([[[2., 1.]]], [[1.]]),
                     ([[[1., 1.], [1., 1.]], [[0., 0.], [1., 1.]]], [[1.], [0.]]),
                     ([[[1., 1.]]], [[1., 0.], [0.]])):
            with self.assertRaises(ValueError): projected_gram(k, s)


if __name__ == '__main__': unittest.main()
