"""Matched near-Tc Born/GL sign control at one discriminating state, not Bsh."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import sys
import numpy as np
from bcs_reference import free_energy_field_ratio
from born_cell import evaluate
from cell_stack import Background, finite_wave_matrix
from exploratory_map import eigen_record
from gl_reference import GL
from stability import KAPPA, bulk_gap, matsubara_rule

ROOT = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ratio', type=float, default=.999)
    parser.add_argument('--cells', type=int, default=32)
    parser.add_argument('--polar', type=int, default=8)
    parser.add_argument('--azimuths', type=int, default=16)
    parser.add_argument('--angular-batch', type=int)
    parser.add_argument('--output', type=Path, default=ROOT/'nb_near_tc.json')
    args = parser.parse_args()
    output = args.output
    if output.exists():
        raise FileExistsError(output)
    if not 0 < args.ratio < 1 or args.cells < 4 or args.polar < 2 or args.azimuths < 4:
        raise ValueError('Superconducting temperature and positive resolved mesh/angular rules required')
    source = ROOT/'nb_gl_wave.json'
    comparator = json.loads(source.read_text())
    if comparator['status'] != 'complete':
        raise ValueError('Completed GL comparator required')
    reference = comparator['results'][-1]
    uniform = next(r for r in reference['roots'] if r['wave_lambda'] == 0)
    finite = reference['earliest_sampled']
    if not finite['qs_gl'][1] < uniform['qs_gl'][0]:
        raise ValueError('Distinct finite/uniform GL thresholds required')
    qs_gl = (finite['qs_gl'][1]+uniform['qs_gl'][0])/2
    ratio, gamma = args.ratio, math.pi/2
    chi = .7/reference['kappa_gl']
    xi_gl = math.pi/math.exp(.5772156649015329)*math.sqrt(7*1.2020569031595943/48)*math.sqrt(chi/(1-ratio))
    lambda_gl = reference['kappa_gl']*xi_gl
    gl = GL(192, reference['kappa_gl'])
    profile_gl = gl.solve(qs_gl, gl.solve(.5)['state'])
    edges = 8*lambda_gl*np.expm1(2*np.linspace(0, 1, args.cells+1))/np.expm1(2)
    h = np.diff(edges)
    centers = (edges[:-1]+edges[1:])/2
    bulk = bulk_gap(ratio)
    seed = np.r_[bulk*np.interp(centers/lambda_gl, gl.x, profile_gl['f']),
                 np.interp(centers/lambda_gl, gl.x, profile_gl['q'])/xi_gl]
    coefficient = math.sqrt(6)/(math.pi*KAPPA**2)
    rule = matsubara_rule(8, 8192, 6)
    start = time.monotonic()
    sources = [Path(__file__), source, ROOT/'born_cell.py', ROOT/'cell_stack.py',
               ROOT/'cell_film.py', ROOT/'exploratory_map.py', ROOT/'stability.py',
               ROOT/'gl_reference.py', ROOT/'bcs_reference.py']
    out = dict(scope=__doc__, protocol_python=Path(__file__).read_text(), command=sys.argv, status='running',
               source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
               settings=dict(ratio=ratio, gamma=gamma, kappa_clean=KAPPA, cells=args.cells,
                             depth=float(sum(h)), polar=args.polar, azimuths=args.azimuths, angular_batch=args.angular_batch,
                             frequency_nodes=rule[0].tolist(), frequency_weights=rule[1].tolist(),
                             xi_gl_over_xi0=xi_gl, lambda_gl_over_xi0=lambda_gl,
                             qs_gl=qs_gl, qs=qs_gl/xi_gl), evaluations=[],
               gl=dict(field_over_bc=profile_gl['field'],
                       uniform=gl.eigenvalue(profile_gl, 0.),
                       finite=gl.eigenvalue(profile_gl, finite['wave_lambda']),
                       wave_lambda=finite['wave_lambda']))
    def save():
        out['wall_seconds'] = time.monotonic()-start
        output.write_text(json.dumps(out, indent=2)+'\n')
    def transport(gap, q, wave):
        response = evaluate(gap, q, h, ratio, gamma, rule, bulk, wave, args.polar, args.azimuths, args.angular_batch)
        out['evaluations'].append(dict(wave=wave, born_residual=response['born_residual']))
        save()
        return response
    save()
    try:
        model = Background([(transport, h, 1., coefficient)])
        profile = model.solve(qs_gl/xi_gl, seed, tolerance=2e-11)
        out.update(history=profile['history'], gap=profile['gap'].tolist(),
                   potential=profile['potential'].tolist(), widths=h.tolist(),
                   field_over_bc=float(-profile['magnetic'][0]*math.pi*KAPPA/math.sqrt(6)/free_energy_field_ratio(ratio, bulk)),
                   uniform=eigen_record(model.zero_wave(profile), model.work_weights()))
        save()
        wave = finite['wave_lambda']/lambda_gl
        response = transport(profile['gap'], profile['potential'], wave)
        beta = math.pi**2*KAPPA**2/12
        mode = eigen_record(finite_wave_matrix(response, h, wave, coefficient),
                            np.r_[h, np.full(len(h)-1, beta), h*beta])
        ward = np.diff(response['jx'], axis=0)/h[:, None]-wave*response['jy']-2*math.sqrt(6)/math.pi*profile['gap'][:, None]*response['phase']
        mode.update(wave_xi0=wave, ward_defect=float(np.max(abs(ward))))
        if mode['ward_defect'] > 1e-8:
            raise RuntimeError('Finite-wave current conservation failed')
        out.update(finite=mode, status='complete')
    except Exception as error:
        out.update(status='unresolved', failure=repr(error))
        raise
    finally:
        save()


if __name__ == '__main__':
    main()
