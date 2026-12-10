"""Bounded native interval transport; caller owns executable/input provenance.

No compiler, material loader, coverage inference, or norm adoption. Endpoints
are exact finite binary64 values; signed squared expressions stay signed.
"""
from array import array
import math
from pathlib import Path
import struct
import subprocess

from block_frobenius_enclosure import add, interval, multiply, outward


def matrix(values):
    if not values or not values[0] or any(len(row)!=len(values[0]) for row in values):
        raise ValueError('Nonempty rectangular interval matrix required')
    for row in values:
        for pair in row:
            if len(pair)!=2 or any(isinstance(x,bool) or not isinstance(x,(int,float)) for x in pair):
                raise ValueError('Binary64 endpoint pairs required')
            interval(pair)
    return len(values),len(values[0])


def product(executable,a,b,*,timeout_s):
    m,k=matrix(a);kb,n=matrix(b)
    if k!=kb or not 1<=m<=64 or not 1<=k<=64 or not 1<=n<=256:
        raise ValueError('Matching bounded tile dimensions required')
    if isinstance(timeout_s,bool) or not math.isfinite(timeout_s) or timeout_s<=0:
        raise ValueError('Positive finite execution deadline required')
    payload=struct.pack('=iii',m,k,n)
    for value in (a,b):
        payload+=array('d',[float(pair[side]) for side in (0,1) for row in value for pair in row]).tobytes()
    result=subprocess.run([str(Path(executable).absolute())],input=payload,capture_output=True,
                          timeout=timeout_s,check=True)
    if len(result.stdout)!=16*m*n:raise ValueError('Different interval product output shape')
    values=array('d');values.frombytes(result.stdout)
    output=[[[values[i*n+j],values[m*n+i*n+j]] for j in range(n)] for i in range(m)]
    matrix(output)
    return output


def projected_squares(executable,raw,low,projection,gram,*,timeout_s):
    """Enclose each raw_j+2*L_j^T*G_j+L_j^T*Gram*L_j.

    Regroup Gram*L once through the native interval product. Dependency widths
    can differ from the unregrouped exact oracle; both enclose the same scalar
    polynomial, and neither is presumed to contain the other's whole interval.
    """
    rank,columns=matrix(low)
    if matrix(projection)!=(rank,columns) or matrix(gram)!=(rank,rank) or len(raw)!=columns:
        raise ValueError('Matching signed column expression dimensions required')
    matrix([raw])
    image=product(executable,gram,low,timeout_s=timeout_s)
    result=[]
    for j in range(columns):
        total=interval(raw[j])
        for i in range(rank):
            l=interval(low[i][j]);cross=multiply(l,interval(projection[i][j]))
            total=add(total,(2*cross[0],2*cross[1]))
            total=add(total,multiply(l,interval(image[i][j])))
        result.append([outward(total[0],False),outward(total[1],True)])
    return result
