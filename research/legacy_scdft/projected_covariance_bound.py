"""Conditional Y norms from a small direct-dot covariance and row error bounds.

No material reader or producer. Every supplied row maximum and formation-error
bound requires independent justification; missing errors cannot default to zero.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward
from gram_dot_enclosure import radius
from projected_gram_enclosure import projected_gram


def covariance_bounds(centers, count, maxima, formation_errors):
    """Enclose norms of Y=Yhat+Delta, with |Delta_ij|<=formation_errors[i].

    centers are direct ascending binary64 sums of Yhat_i,j * Yhat_k,j with
    <=2*count rounded operations, finite intermediates, nearest rounding and
    gradual underflow. maxima bound exact absolute stored Yhat entries per row.
    Covariance formation roundoff and Y formation error are covered separately.
    """
    rows = len(centers)
    if (not rows or any(len(row) != rows for row in centers)
            or len(maxima) != rows or len(formation_errors) != rows
            or any(not math.isfinite(x) for row in centers for x in row)
            or any(not math.isfinite(x) or x < 0 for x in (*maxima, *formation_errors))):
        raise ValueError('Square finite covariance and nonnegative matching row bounds required')
    # radius validates count and the permitted operation budget even for zero Y.
    radius(count, 0., 0.)
    m = [F.from_float(float(x)) for x in maxima]
    e = [F.from_float(float(x)) for x in formation_errors]
    intervals = []
    for i in range(rows):
        row = []
        for j in range(rows):
            error = radius(count, maxima[i], maxima[j])
            # Exact product perturbation: yhat_i*delta_j + delta_i*yhat_j
            # + delta_i*delta_j, summed over all input columns.
            error += count*(m[i]*e[j] + e[i]*m[j] + e[i]*e[j])
            center = F.from_float(float(centers[i][j]))
            row.append([outward(center-error, False), outward(center+error, True)])
        intervals.append(row)
    identity = [[float(i == j) for j in range(rows)] for i in range(rows)]
    gram = projected_gram(intervals, identity)
    upper = gram['gram_eigenvalue_upper']
    diagonals = [gram['gram_intervals'][i][i] for i in range(rows)]
    if upper < 0 or any(pair[1] < 0 for pair in diagonals):
        raise ValueError('Covariance enclosures contradict nonnegative squared norms')
    trace_lower = sum((F.from_float(pair[0]) for pair in diagonals), F(0))
    # Zero is an independent PSD trace lower bound, not a repaired norm value.
    lower = outward(max(F(0), trace_lower), False)
    return dict(projected_spectral_square_upper=upper,
                projected_frobenius_square_lower=lower,
                covariance_intervals=gram['gram_intervals'],
                input_maxima_and_formation_errors_required=True,
                material_norm_certified=False, physical_response_verified=False)
