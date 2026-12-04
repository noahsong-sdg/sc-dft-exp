"""Spatial Born bulk controls at fixed field or surface momentum.

Optional formal screening-length scaling connects the production spatial
solver with its homogeneous limit. Local wave interpolation refines one
measured bracket; neither mode establishes a global Bsh certificate.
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
from bulk_threshold_benchmark import analytic_state
from cell_stack import Background, finite_wave_matrix
from exploratory_map import FieldBackground, eigen_record
from stability import KAPPA, bulk_gap, matsubara_rule


def local_field(q, gamma, ratio, rule, order=20):
    factor = 2*ratio*math.exp(.5772156649015329)
    omega, weight = factor*(rule[0]+.5), factor*rule[1]
    bulk = bulk_gap(ratio)
    x, w = np.polynomial.legendre.leggauss(order)
    def current_at(momentum):
        # This experiment stays near q=1.6: its positive-gap solution is
        # bracketed above .6*bulk. The older .3 bracket reaches an analytic
        # Newton failure beyond the current maximum. Verify both signs.
        low, high = .6*bulk, bulk
        def at(delta):
            f, _, current = analytic_state(delta, momentum, gamma, omega, weight)
            return float(np.dot(weight, delta/np.hypot(omega, bulk)-f)), current
        if not at(low)[0] < 0 < at(high)[0]:
            raise RuntimeError('Local comparison gap is outside its verified bracket')
        for _ in range(33):
            mid = (low+high)/2
            residual, current = at(mid)
            if residual > 0:
                high = mid
            else:
                low = mid
        return current
    current = [current_at(float(p)) for p in (x+1)*q/2]
    return math.sqrt(-2*math.pi/math.sqrt(6)*q/2*np.dot(w, current))


def wave_vertex(modes):
    """One local quadratic interpolation, not a global minimum certificate."""
    points = sorted((m['wave'], m['lowest_real']) for m in modes)
    if len(points) != 3 or not points[0][0] < points[1][0] < points[2][0]:
        raise ValueError('Three distinct ordered wave probes required')
    x, y = np.array(points).T
    if not y[1] < min(y[0], y[2]):
        raise ValueError('Probes do not bracket a local sampled minimum')
    a, b, _ = np.polyfit(x, y, 2)
    vertex = -b/(2*a)
    if a <= 0 or not x[0] < vertex < x[-1]:
        raise ValueError('Quadratic minimum lies outside its measured bracket')
    return float(vertex)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--factor', type=float, required=True)
    boundary = parser.add_mutually_exclusive_group(required=True)
    boundary.add_argument('--qs', type=float, nargs='+')
    boundary.add_argument('--field-mt', type=float, nargs='+')
    parser.add_argument('--refine-wave', action='store_true')
    parser.add_argument('--waves', type=float, nargs='+', required=True)
    parser.add_argument('--cells', type=int, default=32)
    parser.add_argument('--polar', type=int, default=12)
    parser.add_argument('--azimuths', type=int, default=24)
    parser.add_argument('--seed', default='first_loss_bulk475.json')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.refine_wave and (len(args.waves) != 3 or len(set(args.waves)) != 3):
        raise ValueError('Wave refinement requires three distinct probes')
    if args.output.exists():
        raise FileExistsError(args.output)
    if not np.isfinite(args.factor) or args.factor < 1 or args.cells < 16:
        raise ValueError('Positive screening multiplier >=1 and >=16 cells required')
    root = Path(__file__).parent
    parent = json.loads((root/args.seed).read_text())
    seed_case = parent['cases'][-1] if 'cases' in parent else parent
    if not seed_case['background_qualified'] or seed_case['history'][-1] >= 2e-8:
        raise ValueError('Qualified background seed required')
    material_file = 'born_coating_depth64_corrected.json'
    material = json.loads((root/material_file).read_text())['settings']['parent_settings']['material']
    ratio, gamma = 1.85/18, 2*material['gamma']
    xi = material['xi0_model_nm']/material['xi_nb_nm']
    kappa = KAPPA*(material['lambda_clean_nm']/material['lambda_nb_nm'])/xi*args.factor
    coefficient = math.sqrt(6)/(math.pi*kappa*kappa)
    field_scale = math.pi*kappa/math.sqrt(6)
    old = np.array(parent['widths'][0])
    # Every seed records its own factor, allowing subsequent reuse without
    # accidentally scaling the domain twice.
    old_factor = parent.get('settings', {}).get('factor', 1.)
    length = sum(old)*args.factor/old_factor
    grading = len(old)*math.log(old[1]/old[0])
    h = np.diff(length*np.expm1(grading*np.linspace(0, 1, args.cells+1))/np.expm1(grading))
    old_x = (np.cumsum(old)-old/2)/sum(old)
    new_x = (np.cumsum(h)-h/2)/sum(h)
    initial = np.r_[np.interp(new_x, old_x, seed_case['gap']),
                    np.interp(new_x, old_x, seed_case['potential'])]
    if args.qs is not None:
        initial[args.cells:] *= args.qs[0]/seed_case['surface_q']
    rule = matsubara_rule(8, 8192, 6)
    bulk = bulk_gap(ratio)
    files = ['spatial_bulk_limit.py', 'born_cell.py', 'cell_stack.py', 'cell_film.py',
             'stability.py', 'exploratory_map.py', 'bulk_threshold_benchmark.py',
             args.seed, material_file]
    started = time.monotonic()
    out = dict(scope='Spatial selected-wave bulk experiment, not global Bsh or stack acceptance',
        settings=dict(factor=args.factor, kappa=kappa, coefficient=coefficient,
            boundary_kind='surface_q' if args.qs is not None else 'fixed_field_mt',
            refine_wave=args.refine_wave,
            field_scale_over_bc0=field_scale, gamma=gamma, ratio=ratio,
            polar=args.polar, azimuths=args.azimuths, cells=args.cells,
            frequency_nodes=rule[0].tolist(), frequency_weights=rule[1].tolist()),
        widths=[h.tolist()], protocol_python=Path(__file__).read_text(),
        source_sha256={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files},
        evaluations=[], cases=[], status='running')
    def save():
        out.update(wall_seconds=time.monotonic()-started,
                   peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        args.output.write_text(json.dumps(out, indent=2)+'\n')
    def transport(gap, q, wave):
        began = time.monotonic()
        r = evaluate(gap, q, h, ratio, gamma, rule, bulk, wave, args.polar, args.azimuths)
        out['evaluations'].append(dict(wave=wave, seconds=time.monotonic()-began,
                                       born_residual=float(r['born_residual'])))
        save()
        return r
    model_type = Background if args.qs is not None else FieldBackground
    model = model_type([(transport, h, 1., coefficient)])
    beta = math.pi/(2*math.sqrt(6)*coefficient)
    weights = np.r_[h, np.full(len(h)-1, beta), h*beta]
    save()
    try:
        boundaries = args.qs if args.qs is not None else [-b/1000/material['bc_tesla']/field_scale for b in args.field_mt]
        for index, boundary_value in enumerate(boundaries):
            case = dict(modes=[])
            if args.field_mt is not None:
                case['requested_field_mt'] = args.field_mt[index]
            out['cases'].append(case)
            p = model.solve(boundary_value, initial)
            q = float(p['surface_q'])
            initial = p['state']
            case.update(background_qualified=True, surface_q=q, history=p['history'],
                gap=p['gap'].tolist(), potential=p['potential'].tolist(),
                field_over_bc0=float(abs(p['magnetic'][0])*field_scale),
                far_field_over_bc0=float(abs(p['magnetic'][-1])*field_scale),
                uniform=eigen_record(model.zero_wave(p), model.work_weights()))
            save()
            if args.field_mt is not None and abs(case['field_over_bc0']*material['bc_tesla']*1000-args.field_mt[index]) > 1e-7:
                raise RuntimeError('Solved field differs from requested boundary')
            case['local_field_over_bc0'] = local_field(q, gamma, ratio, rule)
            save()
            print('BACKGROUND', q, case['field_over_bc0'], case['local_field_over_bc0'], flush=True)
            def probe(wave):
                r = transport(p['gap'], p['potential'], wave)
                record = eigen_record(finite_wave_matrix(r, h, wave, coefficient), weights)
                ward = np.diff(r['jx'], axis=0)/h[:, None]-wave*r['jy']-2*math.sqrt(6)/math.pi*p['gap'][:, None]*r['phase']
                record.update(wave=wave, ward_defect=float(np.max(abs(ward))),
                              gap_residual=float(max(abs(r['gap']))))
                if record['ward_defect'] > 1e-8 or record['gap_residual'] > 2e-8:
                    raise RuntimeError('Unqualified wave response')
                case['modes'].append(record)
                save()
                print('MODE', q, wave, record['lowest_real'], flush=True)
                return record
            for wave in args.waves:
                probe(wave)
            if args.refine_wave:
                vertex = wave_vertex(case['modes'])
                case['wave_bracket'] = [min(args.waves), max(args.waves)]
                case['quadratic_vertex'] = vertex
                probe(vertex)
                case['lowest_tested'] = min(case['modes'], key=lambda m:m['lowest_real'])['wave']
                save()
        out['status'] = 'complete'
    except Exception as error:
        out.update(status='unresolved', failure=repr(error))
    save()
    print('RESULT', out['status'], out['wall_seconds'], flush=True)


if __name__ == '__main__':
    main()
