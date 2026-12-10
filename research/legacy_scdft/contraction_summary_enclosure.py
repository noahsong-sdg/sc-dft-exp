"""Conditional contraction endpoints from independently verified summaries.

Direct finite binary64 nearest/gradual recurrences only, no FMA/reordering.
Formation errors are mandatory and separate from arithmetic recurrence errors.
"""
from fractions import Fraction as F
import math
from block_frobenius_enclosure import outward
from gram_dot_enclosure import radius


def dot_interval(center, count, max_left, max_right, error_left, error_right):
    """Enclose a true dot when each stored factor has a uniform absolute error."""
    error = radius(count, max_left, max_right)
    if (not math.isfinite(center)
            or any(not math.isfinite(x) or x < 0 for x in (error_left, error_right))):
        raise ValueError('Finite center and nonnegative formation errors required')
    a, b, ea, eb = map(lambda x: F.from_float(float(x)), (max_left, max_right, error_left, error_right))
    error += count*(a*eb+ea*b+ea*eb)
    value = F.from_float(float(center))
    return [outward(value-error, False), outward(value+error, True)]


def square_sum_interval(center, count, maximum, formation_error):
    """Enclose sum true_v² from sum fl(stored_v*stored_v), ascending adds.

    Nonnegative terms permit a posteriori gamma bound using the observed sum,
    avoiding count*maximum² as a usually much looser roundoff magnitude bound.
    The maximum is still required for the entry-formation perturbation.
    """
    radius(count, maximum, maximum)  # validate count, maximum and operation budget
    if (not math.isfinite(center) or center < 0 or not math.isfinite(formation_error)
            or formation_error < 0):
        raise ValueError('Finite nonnegative squared center and formation error required')
    operations = 2*count
    ku = F(operations, 2**53)
    gamma = ku/(1-ku)
    if gamma >= 1:
        raise ValueError('A posteriori square-sum gamma must be below one')
    absolute = F(operations, 2**1075)/(1-ku)
    value = F.from_float(float(center))
    low, high = (value-absolute)/(1+gamma), (value+absolute)/(1-gamma)
    m, e = map(lambda x: F.from_float(float(x)), (maximum, formation_error))
    perturbation = count*(2*m*e+e*e)
    # Nonnegativity is an independent exact bound on a sum of squares.
    return [outward(max(F(0), low-perturbation), False), outward(high+perturbation, True)]
