import unittest
from fractions import Fraction as F
from block_frobenius_algebra import fixture, projected_squared_frobenius, squared_frobenius


class BlockFrobeniusAlgebraTest(unittest.TestCase):
    def test_exact_inverse_unequal_rank_two(self):
        result = fixture()
        self.assertEqual((result['left'], result['right'], result['rank']), (3, 4, 2))
        self.assertTrue(all(x == 0 for row in result['correction'] for x in row))
        self.assertEqual(result['direct'], result['base'])
        for record in result['records']:
            self.assertGreater(record['squared_norm'], 0)
            self.assertEqual(record['raw']+record['cross']+record['low'], record['squared_norm'])

    def test_imperfect_inverse_requires_residual_correction(self):
        result = fixture(imperfect=True)
        self.assertNotEqual(result['direct'], result['base'])
        self.assertTrue(any(x != 0 for row in result['correction'] for x in row))
        # Same-side blocks are nonzero for an imperfect inverse too.
        self.assertTrue(any(result['direct'][i][j] != 0 for i in range(3) for j in range(3)))

    def test_negative_cross_term_and_exact_cancellation(self):
        a, u, low, weights = [[F(2), F(-3)]], [[F(1)]], [[F(-2), F(3)]], [F(1, 2), F(2, 3)]
        raw, cross, correction = projected_squared_frobenius(a, u, low, weights)
        self.assertLess(cross, 0)
        self.assertGreater(raw, 0)
        self.assertEqual(raw+cross+correction, 0)
        self.assertEqual(squared_frobenius([[F(0), F(0)]]), 0)

    def test_zero_input_weights(self):
        terms = projected_squared_frobenius([[F(2)]], [[F(3)]], [[F(-1)]], [F(0)])
        self.assertEqual(terms, (0, 0, 0))


if __name__ == '__main__':
    unittest.main()
