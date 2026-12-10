"""Build the compressed Jacobian system without retaining a full basis.

This is an algebraic primitive, not a source-qualified run or a certificate.
The caller owns temperature, candidate, derivative and operator provenance.
"""
import array
import math
from pathlib import Path
import sys

from stream_inverse_action import column


def build(basis, diagonal, rank):
    """Return column-major M = I - Q^T diag(diagonal) U.

    Keep O(n + rank**2) storage instead of the full O(n*rank) basis. Repeated
    reads trade disk traffic for bounded memory; no symmetry is assumed.
    Products and accumulation use ordinary binary64, not outward rounding.
    """
    basis = Path(basis)
    n = len(diagonal)
    if (sys.byteorder != 'little' or array.array('d').itemsize != 8
            or type(rank) is not int or not 1 <= rank <= min(64, n)
            or basis.stat().st_size != 16*n*rank
            or not all(math.isfinite(x) for x in diagonal)):
        raise ValueError('Invalid streamed inverse matrix inputs')
    small = [0.]*(rank*rank)
    with basis.open('rb') as q_stream, basis.open('rb') as u_stream:
        u_stream.seek(8*n*rank)
        for j in range(rank):
            u = column(u_stream, n)
            weighted = array.array('d', (d*x for d, x in zip(diagonal, u)))
            if not all(map(math.isfinite, weighted)):
                raise ValueError('Nonfinite weighted inverse basis column')
            q_stream.seek(0)
            for i in range(rank):
                q = column(q_stream, n)
                try:
                    value = float(i == j)-math.fsum(a*b for a, b in zip(q, weighted))
                except (OverflowError, ValueError) as error:
                    raise ValueError('Nonfinite inverse matrix contraction') from error
                if not math.isfinite(value):
                    raise ValueError('Nonfinite inverse matrix contraction')
                small[j*rank+i] = value
    return small
