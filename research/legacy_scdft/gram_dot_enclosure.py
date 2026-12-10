"""Roundoff enclosure for direct saved-binary64 Gram dot products.

Requires finite, nonoverflowing binary64 nearest arithmetic with gradual
underflow, no extra precision, and at most two rounded operations per term.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def radius(count,max_left,max_right):
    if (not isinstance(count,int) or isinstance(count,bool) or count<1
            or not all(math.isfinite(x) and x>=0 for x in (max_left,max_right))):
        raise ValueError('Positive count and finite nonnegative maxima required')
    operations=2*count;unit=F(1,2**53);eta=F(1,2**1075)
    denominator=1-operations*unit
    if denominator<=0:raise ValueError('Roundoff operation bound must be below one')
    absolute=count*F.from_float(float(max_left))*F.from_float(float(max_right))
    return (operations*unit*absolute+operations*eta)/denominator


def enclosure(center,count,max_left,max_right):
    if not math.isfinite(center):raise ValueError('Finite computed Gram center required')
    center=F.from_float(float(center));error=radius(count,max_left,max_right)
    return outward(center-error,False),outward(center+error,True)
