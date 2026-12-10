"""Energy-aware finite-ball sensitivity of the fixed stored-moment functional.

All gaps may vary independently, including sign changes. No gap-radius,
response-evaluation, state/grid or physical uncertainty is supplied.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def _exact(value):
    if (isinstance(value, bool) or not isinstance(value, (int, float, F))
            or isinstance(value, float) and not math.isfinite(value)):
        raise ValueError('Finite numeric or exact rational response input required')
    return F(value)


def derivative_bounds(xi, beta):
    """Outward |dT/dd|,|dH/dd| bounds, uniform in real gap d."""
    x, beta = abs(_exact(xi)), _exact(beta)
    if beta <= 0:raise ValueError('Positive beta required')
    # e>2 implies exp(-beta*x)<=2^-floor(beta*x). Clamp weakens, never drops tails.
    exponent = min(1075, int(beta*x))
    thermal = min(F(2,5)*beta*beta, 4*beta*beta/F(2**exponent))
    curvature = min(beta, F(8,5)/x) if x else beta
    return outward(thermal, True), outward(curvature, True)


def lipschitz_upper(terms, beta, volume, qnorm):
    """Enclose L for |delta S|<=L*||delta gap||inf, streaming exact stored terms.

    Each term is (xi,w,m2,h); signed w/m2/h are retained via absolute products.
    Resolved: w=dx0,m2=raw second,h=raw curvature. Single: w=dk,m2=dxq²,h=d2xq.
    The target uses exact V*Q² normalization of these fixed moments.
    """
    beta, volume, qnorm = map(_exact, (beta, volume, qnorm))
    if min(beta, volume, qnorm) <= 0:raise ValueError('Positive beta/volume/qnorm required')
    total = F(0)
    for xi, weight, second, curvature in terms:
        t, h = derivative_bounds(xi, beta)
        weight, second, curvature = map(_exact, (weight, second, curvature))
        total += abs(weight*second)*F(t)+abs(weight*curvature)*F(h)
    return outward(total/(volume*qnorm*qnorm), True)
