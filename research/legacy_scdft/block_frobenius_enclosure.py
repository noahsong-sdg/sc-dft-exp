"""Exact-endpoint reference enclosure for the signed projected norm formula.

Small-fixture oracle only: no material loader, kernel arithmetic or bulk runner.
Input interval endpoints denote exact finite binary64 values. Missing input
uncertainty cannot be supplied by this calculation.
"""
from fractions import Fraction as F
import math


def interval(pair):
    if len(pair) != 2 or not all(math.isfinite(x) for x in pair) or pair[0] > pair[1]:
        raise ValueError('Ordered finite binary64 endpoints required')
    return tuple(F.from_float(float(x)) for x in pair)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def multiply(a, b):
    corners = [x*y for x in a for y in b]
    return min(corners), max(corners)


def square(a):
    high = max(a[0]*a[0], a[1]*a[1])
    low = F(0) if a[0] <= 0 <= a[1] else min(a[0]*a[0], a[1]*a[1])
    return low, high


def outward(value, upward):
    try:
        result = float(value)
    except OverflowError as error:
        raise ValueError('Enclosure exceeds finite binary64 range') from error
    if not math.isfinite(result):
        raise ValueError('Enclosure exceeds finite binary64 range')
    if (upward and F.from_float(result) < value) or (not upward and F.from_float(result) > value):
        result = math.nextafter(result, math.inf if upward else -math.inf)
    if not math.isfinite(result):
        raise ValueError('Enclosure exceeds finite binary64 range')
    return result


def projected_square(raw, low, projection, gram, weights):
    """Enclose raw + 2 sum v² L G + sum v² L^T K L.

    L/G have shape rank x inputs; K rank x rank; weights length inputs.
    All leaves, including raw, are independently justified interval pairs.
    The result is a SIGNED squared-norm expression: do not clamp either endpoint.
    """
    rank, inputs = len(low), len(weights)
    if (not rank or not inputs or len(projection) != rank or len(gram) != rank
            or any(len(row) != inputs for row in low+projection)
            or any(len(row) != rank for row in gram)):
        raise ValueError('Nonempty matching projection, Gram and weight shapes required')
    total = interval(raw)
    l = [[interval(x) for x in row] for row in low]
    g = [[interval(x) for x in row] for row in projection]
    k = [[interval(x) for x in row] for row in gram]
    v2 = [square(interval(x)) for x in weights]
    for j in range(inputs):
        for r in range(rank):
            cross = multiply(v2[j], multiply(l[r][j], g[r][j]))
            total = add(total, (2*cross[0], 2*cross[1]))
            for s in range(rank):
                term = multiply(multiply(v2[j], k[r][s]), multiply(l[r][j], l[s][j]))
                total = add(total, term)
    return outward(total[0], False), outward(total[1], True)


def sqrt_upper(squared_upper):
    """Finite upward binary64 sqrt, checked by an exact rational square."""
    if not math.isfinite(squared_upper) or squared_upper < 0:
        raise ValueError('Finite nonnegative squared upper bound required')
    value = F.from_float(float(squared_upper))
    result = math.sqrt(squared_upper)
    if F.from_float(result)**2 < value:
        result = math.nextafter(result, math.inf)
    if F.from_float(result)**2 < value:
        raise ArithmeticError('Square root failed exact upward check')
    return result
