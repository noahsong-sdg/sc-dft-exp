"""Large-kappa homogeneous Born comparator; not a finite-kappa Bsh solver.

Reuse the independent analytic angular reference and Lin/Gurevich field
identity in bulk_threshold_benchmark. Locate the first current maximum on
the branch continued from zero current, then check a Maxwell integral.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from bulk_threshold_benchmark import reference_gap
from stability import bulk_gap, matsubara_rule


def threshold(gamma, ratio, rule, integral_order=24):
    factor = 2*ratio*math.exp(.5772156649015329)
    omega, weight = factor*(rule[0]+.5), factor*rule[1]
    bulk = bulk_gap(ratio)
    states = []
    # Search, rather than extend the old Gamma>=6 depairing bracket into Nb.
    # Stop at the first current maximum while the positive-gap branch exists.
    step = .025*math.sqrt((1+gamma)*(1-ratio))
    for index in range(1, 121):
        s = reference_gap(index*step, gamma, omega, weight, bulk)
        states.append(s)
        if len(states) >= 3 and states[-1]['current'] > states[-2]['current']:
            break
    else:
        raise RuntimeError('No current maximum in bounded search')
    low, high = states[-3]['q'], states[-1]['q']
    fraction = (math.sqrt(5)-1)/2
    left, right = high-fraction*(high-low), low+fraction*(high-low)
    a = reference_gap(left, gamma, omega, weight, bulk)
    b = reference_gap(right, gamma, omega, weight, bulk)
    for _ in range(24):
        if a['current'] < b['current']:
            high, right, b = right, left, a
            left = high-fraction*(high-low)
            a = reference_gap(left, gamma, omega, weight, bulk)
        else:
            low, left, a = left, right, b
            right = low+fraction*(high-low)
            b = reference_gap(right, gamma, omega, weight, bulk)
    peak = reference_gap((low+high)/2, gamma, omega, weight, bulk)
    energy = np.hypot(omega, bulk)
    bc2 = 2*np.dot(weight, bulk**4/(energy*(energy+omega)**2))
    field2 = bc2-2*np.dot(weight, omega*(1-peak['g'])**2/peak['g'])
    nodes, weights = np.polynomial.legendre.leggauss(integral_order)
    currents = [reference_gap(float(q), gamma, omega, weight, bulk)['current']
                for q in (nodes+1)*peak['q']/2]
    integral2 = -math.pi/math.sqrt(6)*peak['q']*np.dot(weights, currents)
    def packed(s):
        return {k: v for k, v in s.items() if k != 'g'}
    return dict(gamma=gamma, ratio=ratio, critical=packed(peak),
                q_search_interval=[low, high], search_states=[packed(s) for s in states],
                field_over_bc0=float(np.sqrt(field2)),
                maxwell_field_over_bc0=float(np.sqrt(integral2)),
                bc_over_bc0=float(np.sqrt(bc2)), integral_order=integral_order)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ratios', type=float, nargs='+', default=[.2])
    parser.add_argument('--gammas', type=float, nargs='+', default=[0., math.pi/2])
    parser.add_argument('--first', type=int, default=8)
    parser.add_argument('--cutoff', type=int, default=8192)
    parser.add_argument('--integral-order', type=int, default=24)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if (any(not math.isfinite(v) or not 0 < v < 1 for v in args.ratios)
            or any(not math.isfinite(v) or v < 0 for v in args.gammas)):
        raise ValueError('Require 0<T/Tc<1 and finite nonnegative scattering')
    if args.output.exists():
        raise FileExistsError(args.output)
    began = time.monotonic()
    root = Path(__file__).parent
    files = ['local_born_comparison.py', 'bulk_threshold_benchmark.py', 'stability.py']
    rule = matsubara_rule(args.first, args.cutoff, 6)
    out = dict(scope=__doc__, protocol_python=Path(__file__).read_text(),
               source_sha256={f: hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files},
               frequency_nodes=rule[0].tolist(), frequency_weights=rule[1].tolist(),
               cases=[], status='running')
    def save():
        out['wall_seconds'] = time.monotonic()-began
        args.output.write_text(json.dumps(out, indent=2)+'\n')
    try:
        for ratio in args.ratios:
            for gamma in args.gammas:
                result = threshold(gamma, ratio, rule, args.integral_order)
                out['cases'].append(result)
                save()
                print('RESULT', {k: v for k, v in result.items() if k != 'search_states'}, flush=True)
        out['status'] = 'complete'
    except Exception as error:
        out.update(status='unresolved', failure=repr(error))
        raise
    finally:
        save()


if __name__ == '__main__':
    main()
