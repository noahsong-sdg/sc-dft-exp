"""Bound omitted fixed-cache response for arbitrary finite real gaps.

The native retained support uses averaged DOS>1e-12, with at least two
surviving energy nodes per cell/band. No missing gap is assigned here.
"""
from fractions import Fraction as F

from block_frobenius_enclosure import outward
from energy_moment_gap_transport import _exact


def coefficient_bounds(xi, beta):
    """Outward bounds on |T|, |H| uniform in real gap, including zero limit."""
    x, beta = abs(_exact(xi)), _exact(beta)
    if beta <= 0:
        raise ValueError('Positive beta required')
    exponent = min(1075, int(beta*x))
    thermal = min(beta, 4*beta/F(2**exponent))
    # tanh(u)/u decreases: 0<=tanh(b*x)-x/E*tanh(b*E)<=1 for x>0.
    return outward(thermal, True), 4. if x else 0.


def omitted_summary(dims, raw, averaged, side, beta, volume, qnorm):
    """Exact absolute-product sum on the complement of native resolved support.

    Only declared cache bands are included; native other-band single states
    remain separate. Signed moments/DOS are not assumed nonnegative.
    Inputs must come from the qualified cache reader and context checks.
    """
    nx, first, last, cells, sides = dims
    if side not in (0, 1) or sides != 2 or min(nx, cells) < 1 or first > last:
        raise ValueError('Invalid cache dimensions or side')
    beta, volume, qnorm = map(_exact, (beta, volume, qnorm))
    if min(beta, volume, qnorm) <= 0:
        raise ValueError('Positive beta/volume/qnorm required')
    stride = nx*(last-first+1)*cells
    if (len(raw['xi0']) != nx or len(raw['dx0']) != nx
            or any(len(a[name]) != sides*stride for a, name in
                   ((raw, 'second'), (raw, 'curvature'), (averaged, 'dos')))):
        raise ValueError('Cache payload dimensions differ')
    bounds = [tuple(map(F, coefficient_bounds(x, beta))) for x in raw['xi0']]
    total, omitted, nonzero, single = F(0), 0, 0, 0
    # Match the native binary64 comparison, not the rational decimal 10^-12.
    threshold = F(1e-12)
    for offset in range(side*stride, (side+1)*stride, nx):
        keep = [_exact(d) > threshold for d in averaged['dos'][offset:offset+nx]]
        resolved = sum(keep) >= 2
        single += not resolved
        for ix, retained in enumerate(keep):
            if resolved and retained:
                continue
            i = offset+ix
            w, m, h = map(_exact, (raw['dx0'][ix], raw['second'][i], raw['curvature'][i]))
            tbound, hbound = bounds[ix]
            total += abs(w*m)*tbound + abs(w*h)*hbound
            omitted += 1
            nonzero += bool(m or h)
    exact = total/(volume*qnorm*qnorm)
    return dict(omitted_entries=omitted, nonzero_omitted_moment_entries=nonzero,
                single_cell_band_pairs=single, absolute_response_upper=outward(exact, True),
                exact_upper_numerator=str(exact.numerator), exact_upper_denominator=str(exact.denominator))
