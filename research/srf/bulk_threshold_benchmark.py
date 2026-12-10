"""Independent bulk threshold in the shared kappa->infinity limit.

Production: self-consistent cell transport, exact current tangent, Maxwell
current integral. Reference: analytic angular Born equilibrium, scalar current
maximum, Lin/Gurevich Eqs.34-35. No finite-kappa/stack acceptance is implied.
Energies Delta00, lengths clean xi0, Gamma=hbar/(2 tau Delta00), B/Bc0.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import resource
import time

import numpy as np

from born_cell import evaluate
from stability import bulk_gap, matsubara_rule


def analytic_state(gap, q, gamma, omega, weight):
    """Independent analytic angular averages, not cell/Riccati transport."""
    if q == 0:
        energy = np.hypot(omega, gap)
        return gap/energy, omega/energy, 0.
    p = math.pi*q/2
    bare = np.hypot(omega, gap)
    s = omega*(1+gamma/bare)
    d = gap*(1+gamma/bare)
    for _ in range(45):
        z = s+1j*p
        e = np.sqrt(z*z+d*d)
        a = np.arcsinh(z/d)
        g = e.imag/p
        f = d*a.imag/p
        r, t = s-omega-gamma*g, d-gap-gamma*f
        # Subtracting omega from s loses an ulp at large Matsubara energy.
        # Do not demand an absolute residual below that arithmetic floor.
        tolerance = 2e-12*(1+gamma)
        if (np.all(abs(r) <= tolerance+4*np.spacing(s))
                and np.max(abs(t)) < tolerance):
            break
        gs, gd = (z/e).imag/p, (d/e).imag/p
        fs, fd = d*(1/e).imag/p, a.imag/p-gs
        aa, bb, cc, dd = 1-gamma*gs, -gamma*gd, -gamma*fs, 1-gamma*fd
        det = aa*dd-bb*cc
        s -= (dd*r-bb*t)/det
        d -= (aa*t-cc*r)/det
        if min(np.min(s), np.min(d)) <= 0:
            raise RuntimeError('Nonpositive analytic Born self-energy')
    else:
        raise RuntimeError('Analytic Born self-energy did not converge')
    velocity, aw = np.polynomial.legendre.leggauss(64)
    z = s[:, None]+1j*p*velocity
    green = z/np.sqrt(z*z+d[:, None]**2)
    current = -math.sqrt(6)*np.einsum('i,ij,j->', weight, green.imag, aw*velocity/2)
    return f, g, float(current)


def dirty_zero_temperature():
    """Kubo arXiv:2006.12003, depairing solution and Eq.18, B/Bc0."""
    coefficient = 4/math.pi+3*math.pi/4
    zeta = 2/(coefficient+math.sqrt(coefficient**2-4))
    delta = math.exp(-math.pi*zeta/4)
    alpha = zeta*delta
    field = math.sqrt(1-(1-math.pi*zeta/2)*math.exp(-math.pi*zeta/2)-2*alpha**2/3)
    return dict(zeta=zeta, gap=delta, alpha=alpha, field_over_bc0=field)


def reference_gap(q, gamma, omega, weight, bulk):
    low, high = .3*bulk, bulk
    def state(delta):
        f, g, current = analytic_state(delta, q, gamma, omega, weight)
        residual = np.dot(weight, delta/np.hypot(omega, bulk)-f)
        return float(residual), g, current
    assert state(low)[0] < 0 < state(high)[0]
    for _ in range(33):
        delta = (low+high)/2
        residual, g, current = state(delta)
        if residual > 0:
            high = delta
        else:
            low = delta
    return dict(q=q, gap=delta, residual=residual, current=current, g=g)


def reference_threshold(gamma, ratio, rule):
    factor = 2*ratio*math.exp(.5772156649015329)
    omega, weight = factor*(rule[0]+.5), factor*rule[1]
    bulk = bulk_gap(ratio)
    # The bracket contains the positive-gap depairing maximum for Gamma>=6.
    low, high = .25*math.sqrt(gamma), .65*math.sqrt(gamma)
    fraction = (math.sqrt(5)-1)/2
    left, right = high-fraction*(high-low), low+fraction*(high-low)
    a = reference_gap(left, gamma, omega, weight, bulk)
    b = reference_gap(right, gamma, omega, weight, bulk)
    for _ in range(30):
        if a['current'] < b['current']:
            high, right, b = right, left, a
            left = high-fraction*(high-low)
            a = reference_gap(left, gamma, omega, weight, bulk)
        else:
            low, left, a = left, right, b
            right = low+fraction*(high-low)
            b = reference_gap(right, gamma, omega, weight, bulk)
    peak = reference_gap((low+high)/2, gamma, omega, weight, bulk)
    # Stable forms of Eqs.35 and34; field normalized to Bc(0), not Bc(T).
    energy = np.hypot(omega, bulk)
    bc2 = 2*np.dot(weight, bulk**4/(energy*(energy+omega)**2))
    g = peak.pop('g')
    field2 = bc2-2*np.dot(weight, omega*(1-g)**2/g)
    return dict(**peak, field_over_bc0=float(np.sqrt(field2)),
                bc_over_bc0=float(np.sqrt(bc2)), q_bracket=[low, high])


def production_state(q, gamma, ratio, rule, polar, azimuths):
    bulk = bulk_gap(ratio)
    delta = bulk
    history = []
    for _ in range(12):
        r = evaluate([delta], [q], [.7], ratio, gamma, rule, bulk,
                     polar=polar, azimuths=azimuths)
        residual = float(r['gap'][0])
        history.append(residual)
        if abs(residual) < 2e-10:
            gap_q = -r['gap_tangent'][0, 1]/r['gap_tangent'][0, 0]
            slope = r['jy'][0, 1]+r['jy'][0, 0]*gap_q
            return dict(q=q, gap=delta, current=float(r['current'][0]),
                        slope=float(slope), history=history,
                        born_residual=float(r['born_residual']))
        delta -= residual/r['gap_tangent'][0, 0]
        if not .3*bulk < delta <= 1.001*bulk:
            raise RuntimeError('Gap Newton step left the superconducting bracket')
    raise RuntimeError('Production homogeneous gap did not converge')


def production_threshold(gamma, ratio, rule, polar=16, azimuths=32,
                         integral_order=12, root_steps=16):
    states = []
    def state(q):
        value = production_state(q, gamma, ratio, rule, polar, azimuths)
        states.append(value)
        return value
    low, high = .25*math.sqrt(gamma), .65*math.sqrt(gamma)
    assert state(low)['slope'] < 0 < state(high)['slope']
    for _ in range(root_steps):
        mid = (low+high)/2
        if state(mid)['slope'] < 0:
            low = mid
        else:
            high = mid
    critical = state((low+high)/2)
    nodes, weights = np.polynomial.legendre.leggauss(integral_order)
    qs = (nodes+1)*critical['q']/2
    currents = np.array([state(float(q))['current'] for q in qs])
    integral = critical['q']/2*np.dot(weights, currents)
    field = math.sqrt(-2*math.pi/math.sqrt(6)*integral)
    return dict(critical=critical, q_bracket=[low, high], field_over_bc0=field,
                integral_order=integral_order, states=states)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gamma', type=float, default=6.190642638333088)
    parser.add_argument('--ratio', type=float, default=1.85/18)
    parser.add_argument('--first', type=int, default=8)
    parser.add_argument('--order', type=int, default=6)
    parser.add_argument('--cutoff', type=int, default=8192)
    parser.add_argument('--polar', type=int, default=16)
    parser.add_argument('--azimuths', type=int, default=32)
    parser.add_argument('--integral-order', type=int, default=12)
    parser.add_argument('--root-steps', type=int, default=16)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.gamma < 6 or not 0 < args.ratio < 1:
        raise ValueError('This depairing bracket requires Gamma>=6 and0<T/Tc<1')
    if args.output.exists():
        raise FileExistsError(args.output)
    rule = matsubara_rule(args.first, args.cutoff, args.order)
    settings = vars(args).copy()
    settings['output'] = str(args.output)
    root = Path(__file__).parent
    files = ['bulk_threshold_benchmark.py', 'born_cell.py', 'stability.py']
    out = dict(settings=settings, protocol_python=Path(__file__).read_text(),
               source_sha256={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in files},
               frequency_indices=rule[0].tolist(), frequency_weights=rule[1].tolist(),
               published_dirty_t0=dirty_zero_temperature(),
               scope='Matched homogeneous kappa->infinity threshold, not finite-kappa or stack acceptance', status='running')
    began = time.monotonic()
    try:
        out['reference'] = reference_threshold(args.gamma, args.ratio, rule)
        print('REFERENCE', out['reference'], flush=True)
        args.output.write_text(json.dumps(out, indent=2)+'\n')
        out['production'] = production_threshold(args.gamma, args.ratio, rule,
            args.polar, args.azimuths, args.integral_order, args.root_steps)
        out['field_difference'] = out['production']['field_over_bc0']-out['reference']['field_over_bc0']
        out['status'] = 'complete'
    except Exception as error:
        out['status'], out['failure'] = 'unresolved', repr(error)
    out.update(wall_seconds=time.monotonic()-began,
               peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.output.write_text(json.dumps(out, indent=2)+'\n')
    print('RESULT', out['status'], out.get('field_difference'), out['wall_seconds'], flush=True)


if __name__ == '__main__':
    main()
