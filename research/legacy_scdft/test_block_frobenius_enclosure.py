from fractions import Fraction as F
import itertools
import math
import unittest
from block_frobenius_enclosure import projected_square, sqrt_upper


class BlockFrobeniusEnclosureTest(unittest.TestCase):
    def contains(self, bound, value):
        self.assertLessEqual(F.from_float(bound[0]), value)
        self.assertGreaterEqual(F.from_float(bound[1]), value)

    def test_independent_scalar_corners_and_interiors(self):
        boxes = [(0.7, 1.1), (-1.2, 0.3), (-0.8, -0.2), (0.9, 1.7), (-0.4, 0.6)]
        bound = projected_square(boxes[0], [[boxes[1]]], [[boxes[2]]], [[boxes[3]]], [boxes[4]])
        samples = [[F.from_float(a), (F.from_float(a)+F.from_float(b))/2, F.from_float(b)] for a,b in boxes]
        for raw, l, g, k, v in itertools.product(*samples):
            self.contains(bound, raw+2*v*v*l*g+v*v*l*k*l)

    def test_rank_two_nonsymmetric_gram_and_signed_weights(self):
        # Treat every dyadic leaf as exact. No symmetry shortcut is permissible.
        l = [[0.5, -0.25], [0.75, 0.125]]
        g = [[-0.25, 0.5], [0.125, -0.75]]
        k = [[1.0, -0.25], [0.5, 2.0]]
        v = [-0.5, 0.25]
        box = lambda rows: [[(x,x) for x in row] for row in rows]
        bound = projected_square((1.,1.), box(l), box(g), box(k), [(x,x) for x in v])
        exact = F(1)
        for j in range(2):
            exact += 2*sum(F(v[j])**2*F(l[r][j])*F(g[r][j]) for r in range(2))
            exact += sum(F(v[j])**2*F(l[r][j])*F(k[r][s])*F(l[s][j]) for r in range(2) for s in range(2))
        self.contains(bound, exact)
        self.assertEqual(bound, (float(exact), float(exact)))

    def test_matches_independent_dense_squared_norm(self):
        from block_frobenius_algebra import mm, transpose, add, diagonal, squared_frobenius
        a = [[F(1,4), F(-1,2), F(3,8)], [F(-3,4), F(1,8), F(1,2)]]
        u = [[F(1,2), F(-1,4)], [F(3,4), F(1,8)]]
        low = [[F(-1,2), F(1,4), F(1,8)], [F(3,8), F(-1,4), F(1,2)]]
        weights = [F(1,2), F(-3,4), F(1,8)]
        g, gram = mm(transpose(u), a), mm(transpose(u), u)
        raw = squared_frobenius(mm(a, diagonal(weights)))
        box = lambda rows: [[(float(x),float(x)) for x in row] for row in rows]
        bound = projected_square((float(raw),float(raw)), box(low), box(g), box(gram),
                                 [(float(x),float(x)) for x in weights])
        direct = squared_frobenius(mm(add(a, mm(u, low)), diagonal(weights)))
        self.contains(bound, direct)
        self.assertEqual(bound, (float(direct),float(direct)))

    def test_cancellation_and_negative_signed_result_are_not_clamped(self):
        self.assertEqual(projected_square((1.,1.), [[(-1.,-1.)]], [[(1.,1.)]], [[(1.,1.)]], [(1.,1.)]), (0.,0.))
        self.assertEqual(projected_square((0.,0.), [[(-1.,-1.)]], [[(1.,1.)]], [[(1.,1.)]], [(1.,1.)]), (-1.,-1.))
        with self.assertRaises(ValueError): sqrt_upper(-1.)

    def test_underflow_and_upward_square_root(self):
        tiny = math.ulp(0.)
        bound = projected_square((0.,0.), [[(tiny,tiny)]], [[(tiny,tiny)]], [[(0.,0.)]], [(0.5,0.5)])
        self.contains(bound, F(tiny)**2/2)
        self.assertEqual(bound, (0., tiny))
        for x in (0., tiny, 0.1, 2., 1e308):
            root = sqrt_upper(x)
            self.assertGreaterEqual(F(root)**2, F(x))
            if root: self.assertLess(F(math.nextafter(root, -math.inf))**2, F(x))

    def test_reject_shapes_nonfinite_reversed_and_overflow(self):
        valid = [(0.,0.), [[(1.,1.)]], [[(1.,1.)]], [[(1.,1.)]], [(1.,1.)]]
        for index, bad in ((0,(1.,0.)), (0,(0.,math.inf)), (1,[]), (2,[[]]), (3,[[]]), (4,[]), (0,(math.nan,1.))):
            args = list(valid); args[index] = bad
            with self.assertRaises(ValueError): projected_square(*args)
        with self.assertRaises(ValueError):
            projected_square((1e308,1e308), [[(1e308,1e308)]], [[(1e308,1e308)]], [[(1.,1.)]], [(1.,1.)])
        for x in (math.nan, math.inf):
            with self.assertRaises(ValueError): sqrt_upper(x)


if __name__ == '__main__': unittest.main()
