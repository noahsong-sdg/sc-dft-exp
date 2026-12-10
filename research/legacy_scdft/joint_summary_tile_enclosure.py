"""Bounded H/G/rawP/square endpoints from qualified native summaries.

Caller must establish context, complete output coverage, factor maxima/errors,
nearest/gradual ordered arithmetic and unchanged inputs. No kernel construction
or physical error is supplied. Input/output arrays use rank-by-column rows.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward
from contraction_summary_enclosure import square_sum_interval
from gram_dot_enclosure import radius
from stored_kernel_normalization_error import entry_error

LABELS=('h','g','p')


def coefficients(count,maxima,errors):
    """Exact alpha,beta,c: dot error=alpha*amax+beta*Aerror+c."""
    if not maxima or len(maxima)!=len(errors):raise ValueError('Matching factor maxima/errors required')
    result=[]
    for maximum,error in zip(maxima,errors):
        constant=radius(count,maximum,0.)  # validates count/max and yields absolute underflow term
        if isinstance(error,bool) or not isinstance(error,(int,float)) or not math.isfinite(error) or error<0:
            raise ValueError('Nonnegative finite factor formation errors required')
        m,e=F(float(maximum)),F(float(error));ku=F(2*count,2**53)
        result.append((ku/(1-ku)*count*m+count*e,count*(m+e),constant))
    return result


def enclose(h,g,p,maxima,squares,*,count,denominator_min,weight_relative_error,factor_maxima,factor_errors):
    """Native sums bound exact-normalized stored-kernel A and exact factors.

    h/p factor errors include CD0/QD0 formation; g may use zero errors only when
    its original stored U is the exact target. p is RAW Q^T*D0*A, without W0.
    All premises are mandatory, including explicit zero error lists.
    """
    centers=dict(zip(LABELS,(h,g,p)));columns=len(maxima);rank=len(h)
    if (not 1<=rank<=64 or not 1<=columns<=256 or len(squares)!=columns
            or set(factor_maxima)!=set(LABELS) or set(factor_errors)!=set(LABELS)
            or any(len(a)!=rank or any(len(row)!=columns for row in a) for a in centers.values())
            or any(len(factor_maxima[k])!=rank or len(factor_errors[k])!=rank for k in LABELS)):
        raise ValueError('Matching bounded summary tile dimensions required')
    aerrors=[entry_error(value,denominator_min,weight_relative_error) for value in maxima]
    raw=[square_sum_interval(value,count,maximum,error) for value,maximum,error in zip(squares,maxima,aerrors)]
    bounds={}
    for label in LABELS:
        coeff=coefficients(count,factor_maxima[label],factor_errors[label]);rows=[]
        for row,(alpha,beta,constant) in zip(centers[label],coeff):
            output=[]
            for value,maximum,error in zip(row,maxima,aerrors):
                if not math.isfinite(value):raise ValueError('Finite native projection centers required')
                uncertainty=alpha*F(float(maximum))+beta*F(error)+constant;center=F(float(value))
                output.append([outward(center-uncertainty,False),outward(center+uncertainty,True)])
            rows.append(output)
        bounds[label]=rows
    return dict(projections=bounds,column_square_intervals=raw,A_formation_errors=aerrors,
                raw_P_without_W0=True,kernel_construction_error_enclosed=False,
                full_space_norm_certified=False,physical_response_verified=False)
