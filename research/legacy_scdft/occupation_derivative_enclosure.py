"""Enclose phi'(gap) for exact stored xi/gap/beta; no operator/input error.

phi(d)=d*h(sqrt(xi²+d²))/h(abs(xi)), h(E)=tanh(beta*E/2)/E.
The positive two-term derivative avoids subtracting nearly equal terms.
"""
from decimal import Context, Decimal
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward, multiply
from thermal_weight_enclosure import _tanh_half


def _sqrt_interval(value):
    context = Context(prec=60)
    x = context.divide(Decimal(value.numerator), Decimal(value.denominator))
    # Division and sqrt each round: two neighbors cover both operations.
    lo = context.next_minus(context.next_minus(context.sqrt(x)))
    hi = context.next_plus(context.next_plus(context.sqrt(x)))
    low, high = F(lo), F(hi)
    if not 0 < low <= high or not low*low <= value <= high*high:
        raise ArithmeticError('Square-root enclosure failed exact square check')
    return low, high


def derivative_interval(xi, gap, beta):
    """Outward binary64 endpoints for the normalized occupation derivative.

    Exact rational arithmetic transports positive factors and monotone tanh
    endpoints. Stored D0 is deliberately not an input or assumed equal to D.
    """
    if (any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (xi, gap, beta))
            or not all(math.isfinite(v) for v in (xi, gap, beta)) or beta <= 0):
        raise ValueError('Finite binary64 xi/gap and positive beta required')
    x, d, b = (F.from_float(float(v)) for v in (xi, gap, beta))
    if d == 0:
        return [1., 1.]
    e2 = x*x+d*d
    elo, ehi = _sqrt_interval(e2)
    tlo = _tanh_half(b*elo)[0]
    thi = _tanh_half(b*ehi)[1]
    # D*h(|xi|) = xi²/E³*tanh(beta E/2)
    #                 + beta*d²/(2E²)*sech²(beta E/2).
    first = multiply((x*x/(e2*ehi), x*x/(e2*elo)), (tlo, thi))
    second = (b*d*d/(2*e2)*(1-thi*thi), b*d*d/(2*e2)*(1-tlo*tlo))
    if x:
        hlo, hhi = (v/abs(x) for v in _tanh_half(b*abs(x)))
    else:
        hlo = hhi = b/2
    low = (first[0]+second[0])/hhi
    high = (first[1]+second[1])/hlo
    return [outward(low, False), outward(high, True)]
