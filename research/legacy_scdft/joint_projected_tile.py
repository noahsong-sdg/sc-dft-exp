"""Bounded signed joint-defect projections and full projected covariance.

Pure arithmetic support: caller owns input/executable provenance, chosen basis,
complete coverage and any material norm adoption. No kernel calls or factor IO.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import add,interval,outward
from interval_tile_transport import matrix,product
from joint_column_tile_proof import combine,scale_columns
from projected_gram_enclosure import projected_gram


def projected_columns(executable,input_side,h,g,raw_p,c_input,qd_input,derivative,
                      w0,blocks,transforms,*,timeout_s):
    """Enclose Y_s=S_s^T[1_(s!=t) G D + Gram_s Z_s] for BOTH output sides.

    Z_s=(N_s W0 rawP+1_(s!=t) Ws H)D-N_s W0 Q_input D0
        -1_(s==t) Ws C_input D0. Exact stored transforms have rank-by-width
    rows; no exact orthogonality, U=AQ or perfect inverse is assumed.
    """
    rank,width=matrix(h)
    if (isinstance(input_side,bool) or input_side not in (0,1)
            or not 1<=rank<=64 or not 1<=width<=256
            or any(matrix(a)!=(rank,width) for a in (g,raw_p,c_input,qd_input))
            or matrix(w0)!=(rank,rank) or len(derivative)!=width
            or len(blocks)!=2 or len(transforms)!=2):
        raise ValueError('Matching bounded joint projection dimensions required')
    matrix([derivative]);points=[]
    for block,s in zip(blocks,transforms):
        if set(block)!={'w','n','gram'} or any(matrix(block[k])!=(rank,rank) for k in block):
            raise ValueError('Explicit chosen W, certified N and original Gram required')
        if (len(s)!=rank or not s[0] or not 1<=len(s[0])<=32
                or any(len(row)!=len(s[0]) for row in s)
                or any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or float(x)!=x
                       for row in s for x in row)):
            raise ValueError('Finite matching exact transform points required')
        points.append([[[float(x),float(x)] for x in row] for row in zip(*s)])
    mm=lambda a,b:product(executable,a,b,timeout_s=timeout_s)
    p=mm(w0,raw_p);v=mm(w0,qd_input);output=[]
    for side,block in enumerate(blocks):
        l=mm(block['n'],p)
        if side!=input_side:l=combine(l,mm(block['w'],h))
        z=combine(scale_columns(l,derivative),mm(block['n'],v),-1)
        if side==input_side:z=combine(z,mm(block['w'],c_input),-1)
        image=mm(block['gram'],z)
        if side!=input_side:image=combine(image,scale_columns(g,derivative))
        output.extend(mm(points[side],image))
    return dict(projected_intervals=output,output_widths=[len(s[0]) for s in transforms],
                input_side=input_side,input_columns=width,full_input_coverage=False,
                full_space_norm_certified=False,physical_response_verified=False)


def tile_covariance(executable,projected,*,timeout_s):
    """Enclose complete stacked Y Y^T, including cross-output-side covariance.

    Split the column dimension at64 to obey the existing native protocol;
    retain at most64 rows and256 columns, then add piece bounds exactly.
    """
    rows,width=matrix(projected)
    if not 1<=rows<=64 or not 1<=width<=256:
        raise ValueError('Bounded stacked projected tile required')
    totals=[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)]
    for first in range(0,width,64):
        piece=[row[first:first+64] for row in projected]
        bounded=product(executable,piece,list(map(list,zip(*piece))),timeout_s=timeout_s)
        for i in range(rows):
            for j in range(rows):totals[i][j]=add(totals[i][j],interval(bounded[i][j]))
    return [[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in totals]


def covariance_norms(covariance):
    """Conditional spectral upper and Frobenius lower from a true PSD covariance.

    Symmetry intersection and Gershgorin reuse the exact small-matrix helper.
    A nonpositive Gram lower bound is irrelevant here: Y can be rank deficient.
    """
    rows,columns=matrix(covariance)
    if rows!=columns or rows>64:raise ValueError('Bounded square covariance required')
    identity=[[float(i==j) for j in range(rows)] for i in range(rows)]
    bounded=projected_gram(covariance,identity)
    upper=bounded['gram_eigenvalue_upper'];pairs=bounded['gram_intervals']
    if upper<0 or any(pairs[i][i][1]<0 for i in range(rows)):
        raise ValueError('Covariance contradicts nonnegative squared norms')
    lower=max(F(0),sum((F(pairs[i][i][0]) for i in range(rows)),F(0)))
    return dict(projected_spectral_square_upper=upper,
                projected_frobenius_square_lower=outward(lower,False),
                covariance_intervals=pairs,input_enclosures_required=True,
                material_norm_certified=False,physical_response_verified=False)
