"""Enclose exact stored U*S directly, avoiding an uncertain intermediate Gram.

columns is rank-by-states; transform is rank-by-directions. This arithmetic
helper owns no file layout, provenance, coverage, Gram positivity or inverse.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def _points(values):
    if not values or not values[0] or any(len(row)!=len(values[0]) for row in values):
        raise ValueError('Nonempty rectangular stored-point matrix required')
    result=[]
    for row in values:
        converted=[]
        for value in row:
            if isinstance(value,bool) or not isinstance(value,(int,float)):
                raise ValueError('Exact finite binary64 points required')
            try: point=float(value)
            except OverflowError as error:
                raise ValueError('Exact finite binary64 points required') from error
            if not math.isfinite(point) or point!=value:
                raise ValueError('Exact finite binary64 points required')
            converted.append(point.as_integer_ratio())
        result.append(converted)
    return result


def transformed_tile(columns,transform):
    """Return directions-by-states outward intervals for exact point products.

    Integer superaccumulation retains cancellations and subnormal products.
    Only final exact entries are rounded; finite inputs may have cancelling
    products outside binary64 range. Nonfinite final enclosures are rejected.
    Output fits the existing <=64-row, <=256-column covariance protocol.
    """
    u,s=_points(columns),_points(transform)
    rank=len(u);states=len(u[0]);directions=len(s[0])
    if len(s)!=rank or not 1<=rank<=64 or states>256 or directions>64:
        raise ValueError('Matching bounded point-tile dimensions required')
    output=[[] for _ in range(directions)]
    for j in range(states):
        for i in range(directions):
            total=0;exponent=0
            for k in range(rank):
                un,ud=u[k][j];sn,sd=s[k][i]
                power=(ud*sd).bit_length()-1
                if power>exponent:
                    total<<=power-exponent;exponent=power
                total+=(un*sn)<<(exponent-power)
            exact=F(total,1<<exponent)
            output[i].append([outward(exact,False),outward(exact,True)])
    return output
