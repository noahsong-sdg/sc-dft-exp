"""Conditional upper eigenvalue bound for a small real symmetric interval matrix.

Exact midpoint shifted-positive-definiteness tests retain correlations that
Gershgorin discards. No material IO, PSD assumption, or physical certification.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import interval, outward


def positive_definite(matrix):
    """Exact Sylvester test using symmetric fraction-free Bareiss elimination."""
    n = len(matrix)
    if not 1 <= n <= 64 or any(len(row) != n for row in matrix):
        raise ValueError('Square matrix with1..64 rows required')
    a = [[F(x) for x in row] for row in matrix]
    if any(a[i][j] != a[j][i] for i in range(n) for j in range(i)):
        raise ValueError('Symmetric matrix required')
    denominator = math.lcm(*(x.denominator for row in a for x in row))
    a = [[x.numerator*(denominator//x.denominator) for x in row] for row in a]
    previous = 1
    for k in range(n):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, n):
            for j in range(i, n):
                numerator = pivot*a[i][j]-a[i][k]*a[j][k]
                value, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError('Nonexact fraction-free elimination')
                a[i][j] = a[j][i] = value
        previous = pivot
    return True


def spectral_upper(matrix, *, steps=40):
    """Enclose lambda_max for EVERY symmetric matrix inside the input intervals.

    M is the exact rational midpoint after transpose-interval intersection.
    ||A-M||2 <= max_i sum_j radius_ij. A successful exact test of uI-M > 0
    proves lambda_max(M) < u. Bisection only tightens that certified upper;
    a failed test is never accepted as a bound. All output rounds outward.
    """
    n = len(matrix)
    if not 1 <= n <= 64 or any(len(row) != n for row in matrix):
        raise ValueError('Square interval matrix with1..64 rows required')
    if isinstance(steps, bool) or not isinstance(steps, int) or not 1 <= steps <= 64:
        raise ValueError('Integer bisection steps in1..64 required')
    pairs = [[interval(x) for x in row] for row in matrix]
    for i in range(n):
        for j in range(i):
            lo = max(pairs[i][j][0], pairs[j][i][0])
            hi = min(pairs[i][j][1], pairs[j][i][1])
            if lo > hi:
                raise ValueError('Intervals contradict symmetry')
            pairs[i][j] = pairs[j][i] = lo, hi
    midpoint = [[(lo+hi)/2 for lo, hi in row] for row in pairs]
    radius = max(sum(((hi-lo)/2 for lo, hi in row), F(0)) for row in pairs)
    gershgorin = max(pairs[i][i][1]+sum(
        (max(abs(lo), abs(hi)) for j, (lo, hi) in enumerate(pairs[i]) if j != i), F(0))
        for i in range(n))
    lower = max(midpoint[i][i] for i in range(n))
    upper = max(midpoint[i][i]+sum(
        (abs(x) for j, x in enumerate(midpoint[i]) if j != i), F(0)) for i in range(n))
    # Strict diagonal dominance makes this initial shifted matrix positive.
    upper += max(F(1), abs(upper))*F(1, 2**40)
    successful = 0
    for _ in range(steps):
        candidate = (lower+upper)/2
        shifted = [[(candidate if i == j else F(0))-midpoint[i][j]
                    for j in range(n)] for i in range(n)]
        if positive_definite(shifted):
            upper = candidate
            successful += 1
        else:
            lower = candidate
    return dict(eigenvalue_upper=outward(min(gershgorin, upper+radius), True),
                gershgorin_upper=outward(gershgorin, True),
                midpoint_eigenvalue_upper=outward(upper, True),
                interval_error_norm_upper=outward(radius, True),
                successful_shift_tests=successful, steps=steps,
                input_enclosures_required=True, full_space_norm_certified=False,
                physical_response_verified=False)
