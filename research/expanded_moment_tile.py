"""Sparse bipartite moments for up to48 selected directions per side.

Only the nonzero48-by48blocks reach the unchanged native64 protocol.
Caller owns original-U/G/derivative provenance and material coverage.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import add,interval,multiply,square
from interval_tile_transport import matrix,product
from inverse_moment_tile import endpoints


def projections(executable,side,g,derivative,input_u,transforms,*,timeout_s):
    """V=Z^T AD and Z^T columns, in explicit block-diagonal basis order."""
    rank,width=matrix(g)
    if (type(side) is not int or side not in (0,1) or not 1<=rank<=64 or not 1<=width<=256
            or matrix(input_u)!=(rank,width) or len(derivative)!=width or len(transforms)!=2):
        raise ValueError('Matching bounded two-side projection inputs required')
    matrix([derivative]);st=[]
    for transform in transforms:
        if (len(transform)!=rank or not transform[0] or not 1<=len(transform[0])<=48
                or any(len(row)!=len(transform[0]) for row in transform)
                or any(type(x) not in (float,int) or not math.isfinite(x) or float(x)!=x
                       for row in transform for x in row)):
            raise ValueError('Exact binary64 rank-by-selected transforms required')
        st.append([[[float(x),float(x)] for x in row] for row in zip(*transform)])
    if len(st[0])!=len(st[1]):raise ValueError('Equal selected block widths required')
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
    if not 1<=rows<=48 or not 1<=other<=48 or width!=bwidth or not 1<=width<=256:
        raise ValueError('Matching bounded moment columns required')
    total=[[(F(0),F(0)) for _ in range(other)] for _ in range(rows)]
    for first in range(0,width,64):
        aa=[row[first:first+64] for row in a];bb=[row[first:first+64] for row in b]
        piece=product(executable,aa,list(map(list,zip(*bb))),timeout_s=timeout_s)
        for i in range(rows):
            for j in range(other):total[i][j]=add(total[i][j],interval(piece[i][j]))
    return [[endpoints(pair) for pair in row] for row in total]


def moments(executable,side,v,zt,raw_square,derivative,*,timeout_s):
    rows,width=matrix(v);p=rows//2
    if (type(side) is not int or side not in (0,1) or rows!=2*p or not 1<=p<=48
            or matrix(zt)!=(rows,width) or len(raw_square)!=width or len(derivative)!=width):
        raise ValueError('Matching bipartite moment columns required')
    matrix([raw_square]);matrix([derivative])
    output=1-side
    for view,zero in ((v,side),(zt,output)):
        if any(pair!=[0.,0.] for row in view[zero*p:(zero+1)*p] for pair in row):
            raise ValueError('Declared bipartite zero block changed')
    raw=(F(0),F(0))
    for pair,d in zip(raw_square,derivative):
        if pair[0]<0:raise ValueError('Nonnegative raw column squares required')
        raw=add(raw,multiply(interval(pair),square(interval(d))))
    active=v[output*p:(output+1)*p];input_rows=zt[side*p:(side+1)*p]
    return dict(side=side,block_width=p,raw_square=endpoints(raw),
                projected_square=cross_moment(executable,active,active,timeout_s=timeout_s),
                projected_action=cross_moment(executable,active,input_rows,timeout_s=timeout_s))


def accumulate(total,tile):
    """Update only the tile's nonzero C/T blocks, indexed by output side.

    C_s occupies(s,s); T_s occupies(s,1-s). All other blocks are exact zero.
    """
    side,p=tile['side'],tile['block_width']
    if (type(side) is not int or side not in (0,1) or type(p) is not int or not 1<=p<=48
            or any(matrix(tile[k])!=(p,p) for k in ('projected_square','projected_action'))):
        raise ValueError('Matching sparse moment blocks required')
    if total is None:
        zeros=lambda:[[[0.,0.] for _ in range(p)] for _ in range(p)]
        total=dict(block_width=p,raw_square=[0.,0.],
                   projected_square_blocks=[zeros(),zeros()],projected_action_blocks=[zeros(),zeros()])
    if total['block_width']!=p:raise ValueError('Changed accumulated block width')
    total['raw_square']=endpoints(add(interval(total['raw_square']),interval(tile['raw_square'])))
    for key in ('projected_square','projected_action'):
        block=total[key+'_blocks'][1-side]
        for i in range(p):
            for j in range(p):block[i][j]=endpoints(add(interval(block[i][j]),interval(tile[key][i][j])))
    return total
