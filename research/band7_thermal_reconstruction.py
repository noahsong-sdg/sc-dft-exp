"""Complete band7 thermal reconstruction; missing angular support stays bounded."""
from decimal import Decimal,localcontext
import math


def missing_bound(beta,xi,absolute_weight):
    if (not all(map(math.isfinite,(beta,xi,absolute_weight))) or beta<=0 or absolute_weight<0):
        raise ValueError('Finite thermal bound context required')
    if absolute_weight==0:return 0.
    # sech^2(t/2) <= 4 exp(-abs(t)); 70 digits precede a fixed2^-40 inflation.
    # nextafter also rounds a positive underflowed result upward, not to zero.
    with localcontext() as c:
        c.prec=70
        b,x,w=map(Decimal.from_float,(beta,xi,absolute_weight))
        value=4*b*(-abs(b*x)).exp()*w*(1+Decimal(2)**-40)
        return math.nextafter(float(value),math.inf)


def summary(rows,bounds):
    result={}
    for method in ('coefficient_interpolation','gap_interpolation'):
        totals=[math.fsum(row[side][method] for row in rows) for side in (0,1)]
        absolute=[math.fsum(row[side]['coefficient_absolute_sum' if method=='coefficient_interpolation' else 'gap_absolute_sum'] for row in rows) for side in (0,1)]
        allowance=[math.nextafter(512*math.ulp(1.)*a+math.fsum(bounds),math.inf) for a in absolute]
        denominator=(abs(totals[0])+abs(totals[1]))/2
        if denominator<=0:raise ValueError('Positive band7 thermal scale required')
        result[method]=dict(totals=totals,signed_difference=totals[0]-totals[1],
                            relative_paired_spread=abs(totals[0]-totals[1])/denominator,
                            absolute_sum_roundoff_and_missing_allowance=allowance,
                            intervals=[[math.nextafter(t-a,-math.inf),math.nextafter(t+a,math.inf)] for t,a in zip(totals,allowance)])
    return result
