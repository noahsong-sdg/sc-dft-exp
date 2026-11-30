"""Nonlinear Euclidean bound from independently enclosed operator columns.

No material loading or coverage/provenance inference. Squared column-norm upper
bounds must cover the intended complete B*A operator, including input errors.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward, sqrt_upper


def column_lipschitz_upper(column_square_upper, curvature_upper):
    """Upper on K for ||M diag(phi'(g)-phi'(g0))||2 <= K ||g-g0||2.

    M is fixed, |phi_j''| <= ell_j, and ||M[:,j]||2² <= s_j.
    Then K <= max_j ell_j sqrt(s_j), by triangle and Cauchy-Schwarz.
    Inputs denote exact finite binary64 nonnegative upper endpoints.
    """
    if not column_square_upper or len(column_square_upper) != len(curvature_upper):
        raise ValueError('Nonempty matching column and curvature bounds required')
    largest = F(0)
    for squared, ell in zip(column_square_upper, curvature_upper):
        if (any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (squared, ell))
                or not all(math.isfinite(v) and v >= 0 for v in (squared, ell))):
            raise ValueError('Finite nonnegative binary64 upper endpoints required')
        largest = max(largest, F.from_float(float(squared))*F.from_float(float(ell))**2)
    return sqrt_upper(outward(largest, True))
