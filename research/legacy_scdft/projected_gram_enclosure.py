"""Conditional eigenvalue enclosure for H=S^T K S; no material IO.

K intervals must independently enclose a real symmetric Gram matrix. Stored
binary64 S is treated as exact: no claim that it is an exact SVD or whitener.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import interval, add, outward


def _scale(pair, scalar):
    a, b = pair[0]*scalar, pair[1]*scalar
    return min(a, b), max(a, b)


def projected_gram(gram, transform):
    """Exact interval contractions and outward Gershgorin eigenvalue bounds.

    The two matrix products cost O(r*r*p+r*p*p), retaining only small matrices.
    Nonpositive lower bounds reject this candidate for inverse-based use; they
    do not prove that the original factors are rank deficient.
    """
    rank = len(gram)
    if (not rank or any(len(row) != rank for row in gram)
            or len(transform) != rank or not transform[0]):
        raise ValueError('Nonempty square Gram and matching transform required')
    width = len(transform[0])
    if (any(len(row) != width for row in transform)
            or any(not math.isfinite(x) for row in transform for x in row)):
        raise ValueError('Rectangular finite binary64 transform required')
    k = [[interval(pair) for pair in row] for row in gram]
    # The true Gram is symmetric; intersect independently valid transposed
    # intervals before multiplying. Disjoint intervals contradict that premise.
    for i in range(rank):
        for j in range(i):
            low = max(k[i][j][0], k[j][i][0])
            high = min(k[i][j][1], k[j][i][1])
            if low > high:
                raise ValueError('Gram intervals contradict symmetry')
            k[i][j] = k[j][i] = (low, high)
    s = [[F.from_float(float(x)) for x in row] for row in transform]
    ks = [[(F(0), F(0)) for _ in range(width)] for _ in range(rank)]
    for i in range(rank):
        for j in range(width):
            for t in range(rank):
                ks[i][j] = add(ks[i][j], _scale(k[i][t], s[t][j]))
    h = [[(F(0), F(0)) for _ in range(width)] for _ in range(width)]
    for i in range(width):
        for j in range(width):
            for t in range(rank):
                h[i][j] = add(h[i][j], _scale(ks[t][j], s[t][i]))
    lower, upper = [], []
    for i in range(width):
        radius = sum((max(abs(a), abs(b)) for j, (a, b) in enumerate(h[i]) if j != i), F(0))
        lower.append(h[i][i][0]-radius)
        upper.append(h[i][i][1]+radius)
    a, b = outward(min(lower), False), outward(max(upper), True)
    return dict(gram_intervals=[[list((outward(x, False), outward(y, True))) for x, y in row] for row in h],
                gram_eigenvalue_lower=a, gram_eigenvalue_upper=b,
                positive_lower_bound=a > 0, input_enclosures_required=True,
                full_space_norm_certified=False, physical_response_verified=False)
