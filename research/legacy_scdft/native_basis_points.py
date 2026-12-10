"""Point factors and explicit formation errors for bounded native contractions.

Caller owns the interval basis, state layout, complete maxima aggregation and
native arithmetic/context premises. This helper adopts no material operator.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def point_tile(basis):
    """Convert directions-by-states intervals to points with row error maxima.

    Midpoints are formed exactly before binary64 rounding, including subnormals
    and intervals whose endpoint sum would overflow. Formation errors enclose
    every value in the supplied intervals, not just their midpoints.
    """
    if (not basis or not basis[0] or len(basis)>64 or len(basis[0])>256
            or any(len(row)!=len(basis[0]) for row in basis)):
        raise ValueError('One to64 directions and one to256 matching states required')
    points=[];maxima=[];errors=[]
    for row in basis:
        values=[];error=F(0)
        for pair in row:
            if len(pair)!=2:
                raise ValueError('Ordered finite binary64 endpoint pairs required')
            endpoints=[]
            for value in pair:
                if isinstance(value,bool) or not isinstance(value,(int,float)):
                    raise ValueError('Exact finite binary64 endpoints required')
                try: point=float(value)
                except OverflowError as exc:
                    raise ValueError('Exact finite binary64 endpoints required') from exc
                if not math.isfinite(point) or point!=value:
                    raise ValueError('Exact finite binary64 endpoints required')
                endpoints.append(F(point))
            lo,hi=endpoints
            if lo>hi:raise ValueError('Ordered basis endpoints required')
            point=float((lo+hi)/2)
            error=max(error,abs(lo-F(point)),abs(hi-F(point)))
            values.append(point)
        points.append(values);maxima.append(max(map(abs,values)))
        errors.append(outward(error,True))
    return dict(points=points,maxima=maxima,formation_errors=errors)
