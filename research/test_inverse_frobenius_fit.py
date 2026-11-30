from fractions import Fraction as F
import unittest

from inverse_frobenius_fit import fit,product,transpose


def add(a,b,scale=1):
    return [[x+scale*y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def square(a):
    return sum((x*x for row in a for x in row),F(0))


class FrobeniusFitTests(unittest.TestCase):
    def test_nonsymmetric_dense_nonorthogonal_basis_and_global_optimum(self):
        a=[[F(1,4),F(1,7),F(-1,9)],
           [F(2,5),F(-1,3),F(1,8)],
           [F(1,6),F(3,11),F(1,10)]]
        z=[[F(2),F(1)],[F(0),F(1)],[F(1),F(-1)]]
        h=product(transpose(z),z);v=product(transpose(z),a)
        c=product(v,transpose(v));t=product(v,z)
        result=fit(square(a),h,c,t);k=result['correction']
        identity=[[F(i==j) for j in range(3)] for i in range(3)]
        j=add(identity,a,-1)
        def defect(candidate):
            b=add(identity,product(product(z,candidate),transpose(z)))
            return square(add(identity,product(b,j),-1))
        optimum=defect(k)
        self.assertEqual(optimum,result['minimum_squared_frobenius'])
        self.assertLess(optimum,square(a))
        for delta in ([[F(1),F(0)],[F(0),F(0)]],
                      [[F(0),F(-3,7)],[F(2,9),F(1)]]):
            curvature=product(product(product(h,delta),result['row_residual_gram']),transpose(delta))
            self.assertEqual(defect(add(k,delta))-optimum,sum(curvature[i][i] for i in range(2)))
            self.assertGreater(defect(add(k,delta)),optimum)
        self.assertFalse(result['material_norm_certified'])

    def test_scalar_exact_inverse_and_zero_action(self):
        self.assertEqual(fit(F(1,4),[[1]],[[F(1,4)]],[[F(1,2)]])['correction'],[[F(1)]])
        self.assertEqual(fit(0,[[1]],[[0]],[[0]])['minimum_squared_frobenius'],0)

    def test_singular_row_residual_does_not_silently_regularize(self):
        # AD=I: J=0; an inverse correction cannot create an invertible J.
        with self.assertRaisesRegex(ValueError,'Positive-definite'):
            fit(1,[[1]],[[1]],[[1]])

    def test_invalid_moments_reject(self):
        cases=[(1,[[0]],[[1]],[[0]]),
               (0,[[1]],[[1]],[[0]]),
               (1,[[float('nan')]],[[1]],[[0]]),
               (1,[[True]],[[1]],[[0]]),
               (1,[[1]],[[1,2]],[[0]]),
               (-1,[[1]],[[1]],[[0]])]
        for args in cases:
            with self.subTest(args=args),self.assertRaises(ValueError):fit(*args)


if __name__=='__main__':unittest.main()
