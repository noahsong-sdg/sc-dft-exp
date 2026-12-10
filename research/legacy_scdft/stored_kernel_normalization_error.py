"""Bound native A normalization relative to exact thermal weights/stored kernel.

Kernel construction, uncertain xi/dk/Z/beta and D errors are outside this bound.
The native path must use nearest binary64, gradual underflow, no FMA/reordering,
finite intermediates: p=fl(-K*what), qhat=fl(1+Z), ahat=fl(p/qhat).
"""
from fractions import Fraction as F
import math
from block_frobenius_enclosure import outward


def entry_error(maximum, minimum_denominator, relative_weight_error):
    """Uniform |ahat - (-K*w/(1+Z))| upper, with K exact STORED binary64.

    maximum bounds |ahat| over stated coverage; minimum_denominator bounds exact
    1+stored Z from below. For finite binary64 Z>-1 this is at least2^-53, so
    the denominator addition cannot underflow. Weight premise is
    |what-w|<=relative_weight_error*w, w>0, error<1. All bounds are mandatory.
    """
    if (not all(math.isfinite(x) for x in (maximum, minimum_denominator, relative_weight_error))
            or maximum < 0 or minimum_denominator < 2.**-53
            or not 0 <= relative_weight_error < 1):
        raise ValueError('Finite maximum, stored-Z denominator bound and weight error<1 required')
    maximum, q, epsilon = map(lambda x:F.from_float(float(x)),
                              (maximum, minimum_denominator, relative_weight_error))
    u, eta = F(1,2**53), F(1,2**1075)
    gamma = 3*u/(1-3*u)
    alpha = eta*((1+u)/(q*(1-u))+1)
    relative_to_native = epsilon/(1-epsilon)
    error = ((gamma+relative_to_native)*maximum+(1+relative_to_native)*alpha)/(1-gamma)
    return outward(error,True)
