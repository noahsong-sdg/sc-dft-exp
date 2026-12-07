"""Single-material low-kappa Nb Born pilots; sampled signs, not accepted Bsh.

All lengths/waves use clean Nb xi0. Scattering changes the transport only,
not the clean London parameter. Qualified seeds are guesses, never evidence
for the newly requested scattering rate, mesh, field or spectrum.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import resource
import sys
import time

import numpy as np

from bcs_reference import free_energy_field_ratio, matsubara_field_ratio
from born_cell import evaluate, evaluate_waves
from cell_stack import Background, finite_wave_matrix
from exploratory_map import eigen_record
from stability import KAPPA, bulk_gap, matsubara_rule

ROOT = Path(__file__).parent
XI_NM = 41.89185972931201
BC0 = .2
RATIO = .2


def configuration(ell, cells, depth, ratio=RATIO):
    if (not (math.isinf(ell) and ell > 0) and (not math.isfinite(ell) or ell <= 0)
            or cells < 4 or not math.isfinite(depth) or depth <= 0
            or not math.isfinite(ratio) or not 0 < ratio < 1):
        raise ValueError('Positive mean free path/domain, 0<T/Tc<1 and >=4 cells required')
    edges = depth*np.expm1(2*np.linspace(0, 1, cells+1))/np.expm1(2)
    return dict(gamma=0. if math.isinf(ell) else math.pi/(2*ell),
                ell_over_xi=None if math.isinf(ell) else ell,
                ell_nm=None if math.isinf(ell) else ell*XI_NM,
                kappa_clean=KAPPA, ratio=ratio, bc0_tesla=BC0,
                xi0_nm=XI_NM), np.diff(edges)


def seed_state(data, widths, use_iterate=False):
    cases = data.get('cases', [data])
    if use_iterate:
        cases = [c['last_iterate'] for c in cases if c.get('last_iterate')]
    qualified = [c for c in cases if c.get('history') and
                 np.isfinite(c['history'][-1]) and (use_iterate or (c['history'][-1] < 2e-8
                 and c.get('background_qualified', True)))]
    if not qualified:
        raise ValueError('Saved iterate required as initial guess' if use_iterate else
                         'Qualified saved background required as initial guess')
    case = qualified[-1]
    old = np.asarray(case['widths'][0], dtype=float)
    gap = np.asarray(case['gap'], dtype=float)
    potential = np.asarray(case['potential'], dtype=float)
    if (gap.shape != old.shape or potential.shape != old.shape or
            not np.isfinite([gap, potential]).all() or min(gap) <= 0 or
            not np.isfinite(old).all() or min(old) <= 0):
        raise ValueError('Finite positive gap/widths and matching seed shapes required')
    x = np.cumsum(old)-old/2
    y = np.cumsum(widths)-widths/2
    return np.r_[np.interp(y, x, gap), np.interp(y, x, potential)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scattering = parser.add_mutually_exclusive_group(required=True)
    scattering.add_argument('--ell', type=float)
    scattering.add_argument('--clean', action='store_true')
    parser.add_argument('--qs', type=float, nargs='+', required=True)
    parser.add_argument('--waves', type=float, nargs='+',
                        default=[.00390625, .125, .5, 1., 2., 4.])
    parser.add_argument('--ratio', type=float, default=RATIO, help='Temperature T/Tc')
    parser.add_argument('--joint-waves', action='store_true',
                        help='Share Born equilibria and record all requested wave probes')
    parser.add_argument('--uniform-only', action='store_true',
                        help='Save equilibrium and uniform stability without finite-wave qualification')
    parser.add_argument('--cells', type=int, default=24)
    parser.add_argument('--depth', type=float, default=8.)
    parser.add_argument('--polar', type=int, default=16)
    parser.add_argument('--azimuths', type=int, default=32)
    parser.add_argument('--exact-prefix', type=int, default=8)
    parser.add_argument('--cutoff', type=int, default=8192)
    parser.add_argument('--seed', type=Path, default=ROOT/'cell_nb_reference.json')
    parser.add_argument('--seed-iterate', action='store_true',
                        help='Use a saved unqualified Newton iterate only as an initial guess')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    if (not np.isfinite(args.qs).all() or min(args.qs) <= 0 or
            not np.isfinite(args.waves).all() or min(args.waves) <= 0):
        raise ValueError('Positive finite surface momenta and nonzero wave probes required')
    if args.joint_waves and len(set(args.waves)) != len(args.waves):
        raise ValueError('Distinct wave probes required for joint evaluation')
    settings, h = configuration(math.inf if args.clean else args.ell, args.cells, args.depth, args.ratio)
    rule = matsubara_rule(args.exact_prefix, args.cutoff, 6)
    bulk = bulk_gap(args.ratio)
    coefficient = math.sqrt(6)/(math.pi*KAPPA**2)
    field_scale = math.pi*KAPPA/math.sqrt(6)*BC0
    beta = math.pi/(2*math.sqrt(6)*coefficient)
    wave_weights = np.r_[h, np.full(len(h)-1, beta), h*beta]
    seed = seed_state(json.loads(args.seed.read_text()), h, args.seed_iterate)
    sources = ['nb_scattering.py', 'born_cell.py', 'cell_stack.py', 'cell_film.py',
               'exploratory_map.py', 'stability.py', 'bcs_reference.py']
    started = time.monotonic()
    out = dict(scope=__doc__, protocol_python=Path(__file__).read_text(), command=sys.argv,
               source_sha256={n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sources},
               seed=dict(path=str(args.seed), sha256=hashlib.sha256(args.seed.read_bytes()).hexdigest(),
                         role=('Unqualified saved iterate; reconvergence required' if args.seed_iterate else
                               'Initial guess only; all new backgrounds independently reconverged')),
               settings=dict(settings, cells=args.cells, depth=args.depth, polar=args.polar,
                             azimuths=args.azimuths, frequency_nodes=rule[0].tolist(),
                             frequency_weights=rule[1].tolist(), requested_qs=args.qs,
                             requested_waves=args.waves, joint_waves=args.joint_waves,
                             workers=1, blas_threads=1),
               bc_temperature_over_bc0=free_energy_field_ratio(args.ratio, bulk),
               independent_bc_temperature_over_bc0=matsubara_field_ratio(args.ratio, bulk),
               cases=[], status='running')
    def save():
        out.update(wall_seconds=time.monotonic()-started,
                   peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        temporary = args.output.with_name(args.output.name+'.tmp')
        temporary.write_text(json.dumps(out, indent=2)+'\n')
        temporary.replace(args.output)
    case = None
    def record_iterate(state, history):
        case['last_iterate'] = dict(gap=state[:len(h)].tolist(),
            potential=state[len(h):].tolist(), widths=[h.tolist()], history=list(history),
            background_qualified=False)
        save()
    def transport(gap, q, wave):
        tick = time.monotonic()
        result = evaluate(gap, q, h, args.ratio, settings['gamma'], rule, bulk,
                          wave, args.polar, args.azimuths)
        case['evaluations'].append(dict(wave=wave, seconds=time.monotonic()-tick,
                                        born_residual=result['born_residual']))
        save()
        print('EVAL', wave, case['evaluations'][-1], flush=True)
        return result
    model = Background([(transport, h, 1., coefficient)])
    save()
    try:
        for qs in args.qs:
            case = dict(surface_q=qs, widths=[h.tolist()], evaluations=[], modes=[],
                        background_qualified=False)
            out['cases'].append(case)
            save()
            p = model.solve(qs, seed, progress=record_iterate)
            case.pop('last_iterate', None)
            seed = p['state']
            _, slope = model.branch_tangent(p)
            field = -p['magnetic'][0]*field_scale
            case.update(background_qualified=True, history=p['history'], gap=p['gap'].tolist(),
                        potential=p['potential'].tolist(), field_tesla=float(field),
                        field_over_bc_temperature=float(field/BC0/out['bc_temperature_over_bc0']),
                        field_slope_tesla=float(-slope*field_scale))
            case['uniform'] = eigen_record(model.zero_wave(p), model.work_weights())
            save()
            if case['uniform']['lowest_real'] > 0 and not args.uniform_only:
                shared = None
                if args.joint_waves:
                    tick = time.monotonic()
                    shared = evaluate_waves(p['gap'], p['potential'], h, args.ratio,
                        settings['gamma'], rule, bulk, args.waves, args.polar, args.azimuths)
                    case['evaluations'].append(dict(waves=args.waves,
                        seconds=time.monotonic()-tick,
                        born_residual=max(r['born_residual'] for r in shared.values())))
                    save()
                for wave in args.waves:
                    r = shared[wave] if shared is not None else transport(p['gap'], p['potential'], wave)
                    record = eigen_record(finite_wave_matrix(r, h, wave, coefficient), wave_weights)
                    ward = np.diff(r['jx'], axis=0)/h[:, None]-wave*r['jy']-2*math.sqrt(6)/math.pi*p['gap'][:, None]*r['phase']
                    record.update(wave=wave, ward_defect=float(np.max(abs(ward))))
                    if record['ward_defect'] > 1e-8:
                        raise RuntimeError('Finite-wave current conservation failed')
                    case['modes'].append(record)
                    save()
                    print('MODE', qs, wave, record['lowest_real'], flush=True)
                    if record['lowest_real'] < 0 and shared is None:
                        break
            case['status'] = 'sampled_negative' if min(
                m['lowest_real'] for m in [case['uniform'], *case['modes']]) < 0 else (
                    'uniform_positive_unprobed' if args.uniform_only else 'sampled_positive')
            save()
            print('STATE', qs, 1000*field, case['status'], case['field_slope_tesla'], flush=True)
            if case['status'] == 'sampled_negative':
                out['stopped_after_negative_witness'] = True
                break
        out['status'] = 'complete'
    except Exception as error:
        if case is not None:
            case.update(status='unresolved', failure=repr(error))
        out.update(status='unresolved', failure=repr(error))
        save()
        raise
    save()


if __name__ == '__main__':
    main()
