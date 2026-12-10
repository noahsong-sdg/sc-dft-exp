import unittest
from provisional_response_comparison import constant_gap, response, energy_isotropic_gap
from linear_response import stiffness


class ProvisionalComparisonTest(unittest.TestCase):
    def test_constant_gap_uses_positive_weights_in_declared_window(self):
        self.assertEqual(constant_gap([0, .5, 2, 0], [3, 4, 100, 100], [1, 3, 5, -1], 1), (57/4)**.5)
        with self.assertRaises(ValueError):
            constant_gap([3], [2], [1], 1)

    def test_rows_match_independent_scalar_stiffness_and_normal_limit(self):
        rows = [(0, 0, .2, .3, -.1), (1, 1, -.4, .2, .05)]
        gap = [.1, .15]
        expected = [stiffness([(x, gap[i], 1., v**.5, c)], 7, 2) for _,i,x,v,c in rows]
        for a,b in zip(response(rows, gap, 7, 2), expected):
            self.assertAlmostEqual(a,b,places=15)
        self.assertEqual(response([(0,0,0.,1.,1.), (1,1,.2,1.,1.)], 0., 7, 2), [0.,0.])

    def test_uniform_gap_and_scaled_field_have_identical_response(self):
        rows = [(0,0,.1,.2,.3), (1,1,-.1,.4,.5)]
        self.assertEqual(response(rows,[.2,.2],8,2),response(rows,.2,8,2))
        self.assertEqual(response(rows,[.1,.1],8,2,2),response(rows,.2,8,2))

    def test_energy_isotropization_preserves_energy_profile_and_unique_states(self):
        field = energy_isotropic_gap([0,0,1,2], [3,4,5,6], [1,3,2,0])
        self.assertEqual(list(field), [(57/4)**.5,(57/4)**.5,5,6])

    def test_separate_shift_isotropization_preserves_each_shift_scale(self):
        field = energy_isotropic_gap([0,0,0,0], [3,4,5,6], [1,3,1,3], split=2)
        self.assertEqual(list(field), [(57/4)**.5]*2+[(133/4)**.5]*2)
