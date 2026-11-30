"""Uniform curvature bound for the temperature-bound normalized occupation.

phi(d)=d*h(hypot(xi,d))/h(abs(xi)), h(E)=tanh(beta*E/2)/E, h(0)=beta/2.
No operator norm, nonlinear root radius or native derivative error supplied.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def curvature_upper(xi, beta):
    """Outward upper on sup_real_d |phi''(d)| from exact stored xi/beta.

    The positive Matsubara mixture gives |phi''| <=3/(2*a0),
    a0=sqrt(xi²+(pi/beta)²). Since pi>3, min(beta/2,3/(2|xi|)) is an upper.
    This rational envelope avoids evaluating pi/sqrt or a truncated series.
    """
    if (any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (xi, beta))
            or not all(math.isfinite(v) for v in (xi, beta)) or beta <= 0):
        raise ValueError('Finite binary64 xi and positive beta required')
    x, beta = abs(F.from_float(float(xi))), F.from_float(float(beta))
    bound = min(beta/2, F(3,2)/x) if x else beta/2
    return outward(bound, True)
