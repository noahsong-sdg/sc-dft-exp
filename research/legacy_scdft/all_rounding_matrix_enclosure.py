"""Stored I-CDU enclosure without retrospectively assuming nearest rounding.

Caller proves the archived strict scalar/DGEMM sequence and actual input extrema.
C/D/U nonzero inputs and CD/CDU products must stay normal (validated below).
Four IEEE directions and FTZ/DAZ partial sums are covered; not arbitrary math.
"""
from fractions import Fraction as F
import math
import sys

from block_frobenius_enclosure import outward

EPS=F(1,2**52)
TINY=F(1,2**1022)
ABSOLUTE=3*TINY


def matrix_interval(center,count,maxima,minima,diagonal):
    """Enclose exact delta_ij-sum C_i D_i U_i about archived stored M.

    Sequence: rounded CD, ascending zero-initialized negative product/sum,
    then one diagonal +1. No FMA/reassociation/overflow. Extrema correspond
    to ALL stored C/D/U factors, not samples. Zero minima mean all-zero factor.
    """
    if (not isinstance(count,int) or isinstance(count,bool) or count<1
            or not isinstance(diagonal,bool) or len(maxima)!=3 or len(minima)!=3
            or isinstance(center,bool) or not isinstance(center,(float,int)) or not math.isfinite(center)
            or any(isinstance(x,bool) or not isinstance(x,(float,int)) or not math.isfinite(x)
                   for x in (*maxima,*minima))):
        raise ValueError('Finite binary64 factors, count and diagonal flag required')
    hi=list(map(lambda x:F.from_float(float(x)),maxima))
    lo=list(map(lambda x:F.from_float(float(x)),minima))
    if any(not 0<=a<=b or (b>0 and a<TINY) for a,b in zip(lo,hi)):
        raise ValueError('Complete normal-or-zero input extrema required')
    value=F.from_float(float(center))
    cd_error=EPS*hi[0]*hi[1]+ABSOLUTE
    cd_max=hi[0]*hi[1]+cd_error
    if cd_max>F.from_float(sys.float_info.max):
        raise ValueError('Finite CD intermediate range not proved')
    if not all(hi):
        if value!=int(diagonal):raise ValueError('All-zero contraction differs from exact matrix')
        return [float(value),float(value)]
    if lo[0]*lo[1]<4*TINY or lo[0]*lo[1]*lo[2]<8*TINY:
        raise ValueError('Normal CD and CDU products must be proved by extrema')
    q=2*count
    if q*EPS>=1:raise ValueError('Operation error budget must be below one')
    magnitude=count*cd_max*hi[2]
    arithmetic=(q*EPS*magnitude+q*ABSOLUTE)/(1-q*EPS)
    if magnitude+arithmetic+1>F.from_float(sys.float_info.max):
        raise ValueError('Finite archived intermediate range not proved')
    error=arithmetic+count*cd_error*hi[2]
    if diagonal:error+=(EPS*abs(value)+ABSOLUTE)/(1-EPS)
    return [outward(value-error,False),outward(value+error,True)]
