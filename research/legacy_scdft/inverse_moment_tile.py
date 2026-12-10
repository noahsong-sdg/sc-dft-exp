"""Bounded moments for a different low-rank inverse; caller owns provenance."""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import add,interval,multiply,outward,square,sqrt_upper
from contraction_summary_enclosure import square_sum_interval
from interval_tile_transport import matrix,product
from joint_summary_tile_enclosure import coefficients
from stored_kernel_normalization_error import entry_error


def endpoints(pair):return [outward(pair[0],False),outward(pair[1],True)]


def enclose_g(g,maxima,squares,*,count,denominator_min,weight_relative_error,umax):
    """Enclose exact U^T A and A column squares from ordered native sums.

    U is the exact stored binary64 factor, not a computed CD/QD factor. All
    original count/normalization/nearest-arithmetic premises remain required.
    """
    rank=len(g);width=len(maxima)
    if (not 1<=rank<=64 or not 1<=width<=256 or len(squares)!=width or len(umax)!=rank
            or any(len(row)!=width for row in g)):
        raise ValueError('Matching bounded native G inputs required')
    errors=[entry_error(x,denominator_min,weight_relative_error) for x in maxima]
    bounded=[]
    for row,(alpha,beta,constant) in zip(g,coefficients(count,umax,[0.]*rank)):
        result=[]
        for value,maximum,error in zip(row,maxima,errors):
            if not math.isfinite(value):raise ValueError('Finite native G centers required')
            radius=alpha*F(maximum)+beta*F(error)+constant
            result.append(endpoints((F(value)-radius,F(value)+radius)))
        bounded.append(result)
    raw=[square_sum_interval(x,count,m,e) for x,m,e in zip(squares,maxima,errors)]
    return bounded,raw


def projections(executable,side,g,derivative,input_u,transforms,*,timeout_s):
    """V=Z^T AD and Z^T columns, in explicit block-diagonal basis order."""
    rank,width=matrix(g)
    if (type(side) is not int or side not in (0,1) or not 1<=rank<=64 or not 1<=width<=256
            or matrix(input_u)!=(rank,width) or len(derivative)!=width or len(transforms)!=2):
        raise ValueError('Matching bounded two-side projection inputs required')
    matrix([derivative]);st=[]
    for transform in transforms:
        if (len(transform)!=rank or not transform[0] or not 1<=len(transform[0])<=16
                or any(len(row)!=len(transform[0]) for row in transform)
                or any(type(x) not in (float,int) or not math.isfinite(x) or float(x)!=x
                       for row in transform for x in row)):
            raise ValueError('Exact binary64 rank-by-selected transforms required')
        st.append([[[float(x),float(x)] for x in row] for row in zip(*transform)])
    gd=[[endpoints(multiply(interval(pair),interval(derivative[j])))
         for j,pair in enumerate(row)] for row in g]
    v=[];zt=[]
    for output in (0,1):
        zero=lambda:[[[0.,0.] for _ in range(width)] for _ in st[output]]
        v.extend(product(executable,st[output],gd,timeout_s=timeout_s) if output!=side else zero())
        zt.extend(product(executable,st[output],input_u,timeout_s=timeout_s) if output==side else zero())
    return v,zt


def cross_moment(executable,a,b,*,timeout_s):
    """Sum a_j b_j^T, splitting the shared width at the native64 limit."""
    rows,width=matrix(a);other,bwidth=matrix(b)
    if not 1<=rows<=32 or not 1<=other<=32 or width!=bwidth or not 1<=width<=256:
        raise ValueError('Matching bounded moment columns required')
    total=[[(F(0),F(0)) for _ in range(other)] for _ in range(rows)]
    for first in range(0,width,64):
        aa=[row[first:first+64] for row in a];bb=[row[first:first+64] for row in b]
        piece=product(executable,aa,list(map(list,zip(*bb))),timeout_s=timeout_s)
        for i in range(rows):
            for j in range(other):total[i][j]=add(total[i][j],interval(piece[i][j]))
    return [[endpoints(pair) for pair in row] for row in total]


def moments(executable,v,zt,raw_square,derivative,*,timeout_s):
    rows,width=matrix(v)
    if matrix(zt)!=(rows,width) or len(raw_square)!=width or len(derivative)!=width:
        raise ValueError('Matching moment projection and scalar columns required')
    matrix([raw_square]);matrix([derivative]);raw=(F(0),F(0))
    for pair,d in zip(raw_square,derivative):
        if pair[0]<0:raise ValueError('Nonnegative raw column squares required')
        raw=add(raw,multiply(interval(pair),square(interval(d))))
    return dict(raw_square=endpoints(raw),
                projected_square=cross_moment(executable,v,v,timeout_s=timeout_s),
                projected_action=cross_moment(executable,v,zt,timeout_s=timeout_s))


def fixed_candidate(executable,raw_square,gram,c,t,k,*,timeout_s):
    """Outward f(K), for ONE exact stored binary64 K and supplied moments.

    Input enclosures, Gram identity and full coverage are caller requirements;
    this arithmetic helper never adopts a material/root certificate itself.
    """
    rows,cols=matrix(gram)
    if (rows!=cols or not 1<=rows<=32 or matrix(c)!=(rows,rows) or matrix(t)!=(rows,rows)
            or len(k)!=rows or any(len(row)!=rows for row in k)
            or any(type(x) not in (float,int) or not math.isfinite(x) or float(x)!=x for row in k for x in row)):
        raise ValueError('Matching small moments and exact binary64 candidate required')
    r=interval(raw_square)
    if r[0]<0:raise ValueError('Nonnegative raw Frobenius square required')
    s=[];linear=(F(0),F(0))
    for i in range(rows):
        sr=[]
        for j in range(rows):
            cij,tij,tji,hij=map(interval,(c[i][j],t[i][j],t[j][i],gram[i][j]))
            sr.append(endpoints(add(add(add(cij,(-tij[1],-tij[0])),(-tji[1],-tji[0])),hij)))
            # tr(K N)=sum_ij K_ij (C_ji-T_ij), with no symmetry assumption on T.
            n=add(interval(c[j][i]),(-tij[1],-tij[0]))
            linear=add(linear,multiply((F(k[i][j]),F(k[i][j])),n))
        s.append(sr)
    kp=[[[float(x),float(x)] for x in row] for row in k]
    image=product(executable,product(executable,gram,kp,timeout_s=timeout_s),s,timeout_s=timeout_s)
    total=add(r,(2*linear[0],2*linear[1]))
    for i in range(rows):
        for j in range(rows):total=add(total,multiply(interval(image[i][j]),(F(k[i][j]),F(k[i][j]))))
    if total[1]<0:raise ValueError('Moment enclosures imply an impossible squared defect')
    bounded=endpoints((max(F(0),total[0]),total[1]))
    return dict(squared_frobenius_interval=bounded,operator_upper=sqrt_upper(bounded[1]),
                full_input_coverage_required=True,material_norm_certified=False,physical_response_verified=False)
