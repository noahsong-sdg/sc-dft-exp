"""Two-block column bounds for B=I+Z K Z^T; caller owns all provenance.

H must enclose the true block-diagonal Z^T Z, v the true Z^T A columns,
z the corresponding Z^T unit vectors, and d the true occupation derivatives.
No inverse selection, coverage inference, material IO or root adoption.
"""
import math

from block_frobenius_enclosure import add, interval, multiply, outward, square
from interval_tile_transport import matrix, product


def endpoints(pair):
    return [outward(pair[0], False), outward(pair[1], True)]


def apply_blocks(executable, a, b, p, timeout_s):
    """Explicit 2-by-2 block composition; each native inner dimension <=64."""
    result = []
    for first in (0, p):
        pieces = [product(executable, [row[start:start+p] for row in a[first:first+p]],
                          b[start:start+p], timeout_s=timeout_s) for start in (0, p)]
        result.extend([[endpoints(add(interval(x), interval(y))) for x, y in zip(left, right)]
                       for left, right in zip(*pieces)])
    return result


def column_squares(executable, raw, low, projection, gram, p, timeout_s):
    # Actual disjoint-side basis support makes the off-diagonal Gram blocks zero.
    image = []
    for first in (0, p):
        image.extend(product(executable, [row[first:first+p] for row in gram[first:first+p]],
                             low[first:first+p], timeout_s=timeout_s))
    result = []
    for j, value in enumerate(raw):
        total = interval(value)
        for i in range(2*p):
            coefficient = interval(low[i][j])
            cross = multiply(coefficient, interval(projection[i][j]))
            total = add(total, (2*cross[0], 2*cross[1]))
            total = add(total, multiply(coefficient, interval(image[i][j])))
        if total[1] < 0:
            raise ValueError('Inputs imply a negative squared norm upper bound')
        result.append(endpoints((max(0, total[0]), total[1])))
    return result


def bounds(executable, raw_square, v, z, gram, k, derivative, *, timeout_s):
    """Enclose BA and I-BJ column squares for one exact binary64 K.

    Two equal basis blocks each have 1..64 directions; 1..256 input columns.
    Native timeout is per product; a material owner must impose its whole-run
    deadline separately. Gram positivity/formation and all input uncertainties
    are owner premises. Results alone certify no complete operator norm.
    """
    rank, width = matrix(v)
    p = rank//2
    if (rank != 2*p or not 1 <= p <= 64 or not 1 <= width <= 256
            or matrix(z) != (rank, width) or matrix(gram) != (rank, rank)
            or len(raw_square) != width or len(derivative) != width
            or len(k) != rank or any(len(row) != rank for row in k)):
        raise ValueError('Matching two-block inverse column dimensions required')
    matrix([raw_square]); matrix([derivative])
    if (any(pair[0] < 0 for pair in (*raw_square, *derivative))
            or any(any(x != 0 for x in gram[i][j]) for i in range(rank) for j in range(rank)
                   if (i < p) != (j < p))):
        raise ValueError('Nonnegative squares/derivatives and disjoint-side Gram required')
    if any(type(x) not in (int, float) or not math.isfinite(x) or float(x) != x
           for row in k for x in row):
        raise ValueError('One exact finite binary64 inverse coefficient matrix required')
    kp = [[[float(x), float(x)] for x in row] for row in k]
    dv = [[endpoints(multiply(interval(value), interval(derivative[j])))
           for j, value in enumerate(row)] for row in v]
    w = [[endpoints(add(interval(value), (-interval(source)[1], -interval(source)[0])))
          for value, source in zip(row, original)] for row, original in zip(dv, z)]
    defect_raw = [endpoints(multiply(interval(value), square(interval(d))))
                  for value, d in zip(raw_square, derivative)]
    ba = column_squares(executable, raw_square, apply_blocks(executable, kp, v, p, timeout_s),
                        v, gram, p, timeout_s)
    defect = column_squares(executable, defect_raw, apply_blocks(executable, kp, w, p, timeout_s),
                            dv, gram, p, timeout_s)
    return dict(preconditioned_column_squares=ba, defect_column_squares=defect,
                full_input_coverage_required=True, full_space_norm_certified=False,
                conditioned_equilibrium_verified=False, physical_response_verified=False)
