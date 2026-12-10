"""Conditional signed cross-square enclosure, retaining imperfect-inverse error.

Small saved-data/reference calculation only. Every leaf is an independently
justified binary64 interval; no kernel, normalization or input errors supplied.
"""
from fractions import Fraction as F
from block_frobenius_enclosure import add, interval, multiply, outward, projected_square


def _matrix(boxes, rows, columns):
    if len(boxes) != rows or any(len(row) != columns for row in boxes):
        raise ValueError('Matching nonempty corrected-cross interval shapes required')
    return [[interval(x) for x in row] for row in boxes]


def _product(a, b):
    return [[sum_intervals(multiply(x, y) for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def sum_intervals(terms):
    result = (F(0), F(0))
    for term in terms:result = add(result, term)
    return result


def corrected_square(raw, h, g, c, w, m, gram, weights):
    """Enclose ||T(A+U C)D||F² using L=W(H+C)+(I-W M)C.

    M=I-C_output D_output U and H=C_output D_output A must describe
    the SAME operator/factors. T=I+U W C_output D_output; W is any stored
    approximate inverse, not an assumed exact inverse. This routine cannot
    verify those input identities. C here is the opposite/input-side C.
    H/G/C are rank x inputs, W/M/Gram rank x rank. No uncertainty defaults.
    """
    rank, width = len(c), len(weights)
    if not 1 <= rank <= 64 or not width:
        raise ValueError('Nonempty corrected-cross dimensions required')
    hh, cc = (_matrix(x, rank, width) for x in (h, c))
    ww, mm = (_matrix(x, rank, rank) for x in (w, m))
    # Validate every remaining leaf before doing rational matrix arithmetic.
    _matrix(g, rank, width);_matrix(gram, rank, rank)
    interval(raw)
    for weight in weights:
        if interval(weight)[0] < 0:raise ValueError('Nonnegative derivative intervals required')
    wm = _product(ww, mm)
    residual = [[(F(i == j)-wm[i][j][1], F(i == j)-wm[i][j][0])
                 for j in range(rank)] for i in range(rank)]
    hc = [[add(x, y) for x, y in zip(a, b)] for a, b in zip(hh, cc)]
    low, correction = _product(ww, hc), _product(residual, cc)
    low = [[add(x, y) for x, y in zip(a, b)] for a, b in zip(low, correction)]
    endpoints = [[[outward(x[0], False), outward(x[1], True)] for x in row] for row in low]
    square = projected_square(raw, endpoints, g, gram, weights)
    return dict(low_intervals=endpoints, signed_squared_frobenius_interval=list(square),
                imperfect_inverse_residual_included=True, input_enclosures_required=True,
                material_norm_certified=False, physical_response_verified=False)
