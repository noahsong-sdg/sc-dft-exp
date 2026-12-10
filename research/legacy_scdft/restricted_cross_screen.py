"""Ordinary binary64 restricted cross-block screen; never a full-space certificate."""
import math


def multiply(a,b):
    return [[math.fsum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def screen(h,g,c,w,m,gram,d,raw):
    """Evaluate stored-small-system cross block, including I-W M residual.

    H/G/C: rank x visited inputs; W/M/Gram: rank x rank. All errors in
    formation of these arguments remain outside this numerical point screen.
    """
    rank,width=len(c),len(d)
    if (not 1<=rank<=64 or not width or any(len(a)!=rank for a in (h,g,w,m,gram))
            or any(len(row)!=width for a in (h,g,c) for row in a)
            or any(len(row)!=rank for a in (w,m,gram) for row in a)
            or any(not math.isfinite(x) for a in (h,g,c,w,m,gram) for row in a for x in row)
            or any(not math.isfinite(x) or x<0 for x in d) or not math.isfinite(raw) or raw<0):
        raise ValueError('Invalid restricted cross screen context')
    wm=multiply(w,m);residual=[[float(i==j)-wm[i][j] for j in range(rank)] for i in range(rank)]
    low=multiply(w,[[x+y for x,y in zip(a,b)] for a,b in zip(h,c)])
    correction=multiply(residual,c)
    low=[[x+y for x,y in zip(a,b)] for a,b in zip(low,correction)]
    cross=2*math.fsum(d[j]**2*low[k][j]*g[k][j] for j in range(width) for k in range(rank))
    quadratic=math.fsum(d[j]**2*low[k][j]*gram[k][l]*low[l][j]
                        for j in range(width) for k in range(rank) for l in range(rank))
    total=math.fsum((raw,cross,quadratic))
    if any(not math.isfinite(x) for row in low for x in row) or any(not math.isfinite(x) for x in (cross,quadratic,total)) or total<0:
        raise ValueError('Nonfinite or negative signed restricted square; do not clamp')
    return dict(low=low,raw=raw,cross=cross,quadratic=quadratic,squared_frobenius_point=total,
                frobenius_point=math.sqrt(total),stored_inverse_residual_max=max(abs(x) for row in residual for x in row),
                input_columns=width,full_space_norm_measured=False,outward_certified=False,
                physical_response_verified=False,stored_small_matrix_formation_error_enclosed=False)
