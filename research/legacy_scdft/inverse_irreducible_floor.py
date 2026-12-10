"""Conditional Frobenius floor for B=I+Z K Z^T; no material IO.

Caller must qualify R=||L||F^2, C=(Z^T L)(Z^T L)^T and the spectral
lower bound a for the actual H=Z^T Z. No exact whitening is assumed.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import interval,outward


def lower_floor(raw_square,projected_square,gram_lower):
    """Every fixed K has ||I-(I+ZKZ^T)(I-L)||F^2 >= returned floor.

    P=Z H^-1 Z^T, so the squared norm is at least ||(I-P)L||F^2
    = R-tr(H^-1 C). Since C is PSD and H>=aI>0,
    tr(H^-1 C)<=tr(C)/a. Interval endpoints are exact rationals here.
    This rules out only this family's Frobenius certificate when floor>=1.
    """
    n=len(projected_square)
    if not 1<=n<=32 or any(len(row)!=n for row in projected_square):
        raise ValueError('One to32 square selected moment directions required')
    if (isinstance(gram_lower,bool) or not isinstance(gram_lower,(int,float,F))
            or not math.isfinite(gram_lower) or gram_lower<=0):
        raise ValueError('Qualified positive finite Gram lower bound required')
    raw=interval(raw_square);c=[[interval(x) for x in row] for row in projected_square]
    if raw[1]<0 or any(c[i][i][1]<0 for i in range(n)):
        raise ValueError('Squared norm and Gram diagonal cannot be negative')
    for i in range(n):
        for j in range(i):
            if max(c[i][j][0],c[j][i][0])>min(c[i][j][1],c[j][i][1]):
                raise ValueError('Projected Gram intervals contradict symmetry')
    lower=max(F(0),raw[0]-sum((c[i][i][1] for i in range(n)),F(0))/F(gram_lower))
    return dict(squared_frobenius_lower=outward(lower,False),
                family_frobenius_certificate_excluded=lower>=1,
                input_moment_and_gram_provenance_required=True,
                operator_norm_failure_proved=False,physical_response_verified=False)
