"""Bounded column norms for explicit Bnew=T*B0, both bipartite orientations.

No material loading/provenance/coverage inference. Caller binds exact chosen
preconditioner factors, qualified H/G/rawP/raw/Gram/N and mathematical D.
"""
from fractions import Fraction as F

from block_frobenius_enclosure import add,interval,multiply,outward,square
from interval_tile_transport import matrix,product,projected_squares


def endpoints(pair):return [outward(pair[0],False),outward(pair[1],True)]


def combine(a,b,sign=1):
    output=[]
    for ar,br in zip(a,b):
        row=[]
        for ap,bp in zip(ar,br):
            x,y=interval(ap),interval(bp)
            row.append(endpoints(add(x,y if sign==1 else (-y[1],-y[0]))))
        output.append(row)
    return output


def scale_columns(a,d):
    return [[endpoints(multiply(interval(pair),interval(d[j]))) for j,pair in enumerate(row)] for row in a]


def sum_blocks(blocks):
    result=[]
    for a,b in zip(*blocks):
        lo,hi=add(interval(a),interval(b))
        if hi<0:raise ValueError('Inconsistent combined squared-norm bounds')
        result.append(endpoints((max(F(0),lo),hi)))
    return result


def columns(executable,input_side,h,g,raw_p,raw_square,c_input,qd_input,derivative,w0,blocks,*,timeout_s):
    """One input-side tile, returning Bnew*A and E=I-Bnew*(I-A*D) norms.

    c_input encloses exact chosen C[:,j]*D0_j; qd_input encloses Q[:,j]*D0_j.
    h/g are complete opposite-output contractions, raw_p is Q^T*D0*A.
    Each block supplies chosen w, certified n=I+w*C*D0*U and original-U gram.
    Both signed output-block expressions are retained until the final sum.
    """
    rank,width=matrix(h)
    if (isinstance(input_side,bool) or input_side not in (0,1) or len(blocks)!=2
            or not 1<=rank<=64 or not 1<=width<=256
            or any(matrix(a)!=(rank,width) for a in (g,raw_p,c_input,qd_input))
            or matrix(w0)!=(rank,rank) or len(raw_square)!=width or len(derivative)!=width):
        raise ValueError('Matching bounded bipartite proof dimensions required')
    matrix([raw_square]);matrix([derivative])
    if any(pair[0]<0 for pair in raw_square):raise ValueError('Nonnegative raw squared bounds required')
    for block in blocks:
        if set(block)!={'w','n','gram'} or any(matrix(block[k])!=(rank,rank) for k in block):
            raise ValueError('Explicit chosen W, certified N and original Gram required')
    mm=lambda a,b:product(executable,a,b,timeout_s=timeout_s)
    p=mm(w0,raw_p);v=mm(w0,qd_input)
    zero=[[[0.,0.] for _ in range(width)] for _ in range(rank)]
    zero_raw=[[0.,0.] for _ in range(width)];ba=[];defect=[]
    for side,block in enumerate(blocks):
        l=mm(block['n'],p)
        if side!=input_side:l=combine(l,mm(block['w'],h))
        z=combine(scale_columns(l,derivative),mm(block['n'],v),-1)
        if side==input_side:z=combine(z,mm(block['w'],c_input),-1)
        raw=raw_square if side!=input_side else zero_raw
        projection=g if side!=input_side else zero
        ba.append(projected_squares(executable,raw,l,projection,block['gram'],timeout_s=timeout_s))
        draw=[endpoints(multiply(interval(pair),square(interval(d)))) for pair,d in zip(raw,derivative)]
        defect.append(projected_squares(executable,draw,z,scale_columns(projection,derivative),
                                        block['gram'],timeout_s=timeout_s))
    return dict(preconditioned_block_squares=ba,defect_block_squares=defect,
                preconditioned_column_squares=sum_blocks(ba),defect_column_squares=sum_blocks(defect),
                input_side=input_side,input_columns=width,full_input_coverage=False,
                full_space_norm_certified=False,physical_response_verified=False)
