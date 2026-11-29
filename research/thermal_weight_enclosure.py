"""Outward thermal weights for exact stored binary64 inputs; not a kernel bound.

Uses correctly rounded Decimal.exp (Python decimal contract), adjacent decimal
values, exact rational algebra and analytic small/large argument inequalities.
Does not assume the platform libm tanh is correctly rounded.
"""
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as F
import math
from block_frobenius_enclosure import outward


def _tanh_half(x):
    """Rational endpoints enclosing tanh(x/2), x>=0."""
    if x == 0:return F(0), F(0)
    if x <= F(1, 2**40):
        # tanh(y)<=y; derivative of tanh(y)-y+y^3/3 is y²-tanh²(y)>=0.
        return x/2-x**3/24, x/2
    if x >= 128:
        # e>2 implies exp(-x)<=2^-128. Avoid unbounded decimal exponents.
        q = F(1, 2**128)
        return (1-q)/(1+q), F(1)
    down = Context(prec=50, rounding=ROUND_FLOOR)
    up = Context(prec=50, rounding=ROUND_CEILING)
    nearest = Context(prec=50)
    numerator, denominator = Decimal(x.numerator), Decimal(x.denominator)
    low = down.divide(numerator, denominator)
    high = up.divide(numerator, denominator)
    # exp is nearest/even regardless of context rounding; one adjacent value
    # each way safely encloses exact exp at the respective argument endpoint.
    qlow = F(nearest.next_minus(nearest.exp(high.copy_negate())))
    qhigh = F(nearest.next_plus(nearest.exp(low.copy_negate())))
    return (1-qhigh)/(1+qhigh), (1-qlow)/(1+qlow)


def weight_interval(xi, dk, beta):
    """Enclose dk/2 * tanh(beta*abs(xi)/2)/abs(xi), with its xi=0 limit.

    Inputs denote EXACT stored finite binary64 values, not uncertain physical
    data. Positive beta and nonnegative quadrature weight are domain invariants.
    """
    if (not all(math.isfinite(x) for x in (xi, dk, beta)) or dk < 0 or beta <= 0):
        raise ValueError('Finite xi, nonnegative dk and positive beta required')
    xi, dk, beta = (F.from_float(float(x)) for x in (xi, dk, beta))
    if xi == 0:
        value = dk*beta/4
        return [outward(value, False), outward(value, True)]
    low, high = _tanh_half(beta*abs(xi))
    scale = dk/(2*abs(xi))
    return [outward(scale*low, False), outward(scale*high, True)]


def normalization_interval(xi, dk, z, beta):
    """Enclose -weight/(1+z) for exact stored inputs; kernel factor excluded."""
    if not math.isfinite(z) or z <= -1:
        raise ValueError('Finite z with 1+z positive required')
    low, high = map(F.from_float, weight_interval(xi, dk, beta))
    denominator = 1+F.from_float(float(z))
    return [outward(-high/denominator, False), outward(-low/denominator, True)]
