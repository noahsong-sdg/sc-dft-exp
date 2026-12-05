"""Near-Tc normal-gradient coefficient versus cell width; diagnostic only."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from born_cell import evaluate
from stability import bulk_gap, matsubara_rule
from fourier_born_reference import response as fourier_response

ROOT = Path(__file__).parent


def reference_only():
    """Compare retained cell data with the independent homogeneous Fourier kernel."""
    output = ROOT/'nb_near_tc_dispersion_reference.json'
    if output.exists():
        raise FileExistsError(output)
    parents = [ROOT/'nb_near_tc_dispersion.json', ROOT/'nb_near_tc_dispersion_refined.json']
    data = [json.loads(p.read_text()) for p in parents]
    ratio, gamma = data[0]['ratio'], data[0]['gamma']
    bulk = bulk_gap(ratio)
    nodes, weights = matsubara_rule(8, 8192, 6)
    factor = 2*ratio*np.exp(.5772156649015329)
    omega, weights = factor*(nodes+.5), factor*weights
    local = fourier_response(bulk, 0., gamma, omega, weights, bulk, 0., 0., 32, 32)[0, 0]
    sources = [Path(__file__), ROOT/'fourier_born_reference.py', ROOT/'stability.py', *parents]
    start = time.monotonic()
    rows = []
    for parent in data:
        for row in parent['records']:
            wave = row['wave_xi0']
            gradient = (fourier_response(bulk, 0., gamma, omega, weights, bulk, wave, 0., 32, 32)[0, 0]-local)/wave**2
            rows.append(dict(label=row['label'], wave_xi0=wave,
                             cell_coefficient=row['normal_gradient_coefficient'],
                             independent_fourier_coefficient=float(gradient),
                             relative_cell_excess=float(row['normal_gradient_coefficient']/gradient-1)))
    output.write_text(json.dumps(dict(scope='Homogeneous finite-gap Fourier comparator; not a spatial stability threshold',
        protocol_python=Path(__file__).read_text(), status='complete', records=rows,
        source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
        wall_seconds=time.monotonic()-start), indent=2)+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refine', action='store_true')
    parser.add_argument('--reference-only', action='store_true')
    args = parser.parse_args()
    if args.reference_only:
        reference_only()
        return
    output = ROOT/('nb_near_tc_dispersion_refined.json' if args.refine else 'nb_near_tc_dispersion.json')
    if output.exists():
        raise FileExistsError(output)
    parent = json.loads((ROOT/'nb_near_tc.json').read_text())
    coefficient = json.loads((ROOT/'nb_scattering_gl_coefficients.json').read_text())['records'][-1]
    ratio = parent['settings']['ratio']
    bulk = bulk_gap(ratio)
    expected = 7*1.2020569031595943*np.pi**2/(48*np.exp(2*.5772156649015329))*coefficient['chi_16384']
    sources = [Path(__file__), ROOT/'nb_near_tc.json', ROOT/'born_cell.py', ROOT/'stability.py',
               ROOT/'nb_scattering_gl_coefficients.json']
    result = dict(scope=__doc__, protocol_python=Path(__file__).read_text(),
                  source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
                  ratio=ratio, gamma=coefficient['gamma'], expected_gradient_coefficient=expected,
                  records=[], status='running')
    start = time.monotonic()
    def save():
        result['wall_seconds'] = time.monotonic()-start
        output.write_text(json.dumps(result, indent=2)+'\n')
    try:
        meshes = [('near_tc_mesh', np.array(parent['widths'])),
                  ('uniform16_depth16', np.ones(16)),
                  ('uniform32_depth16', np.full(32, .5))]
        if args.refine:
            meshes = [('uniform64_depth16', np.full(64, .25)),
                      ('uniform32_depth8', np.full(32, .25))]
        for label, h in meshes:
            n = len(h)
            r = evaluate(np.full(n, bulk), np.zeros(n), h, ratio, coefficient['gamma'],
                         matsubara_rule(8, 8192, 6), bulk, 0., 8, 16)
            jac = r['gap_tangent'][:, :n]
            wave = np.pi/sum(h)
            v = np.cos(wave*(np.cumsum(h)-h/2))
            local = float(np.dot(h, jac@np.ones(n))/sum(h))
            measured = float(np.dot(h*v, jac@v-local*v)/(wave**2*np.dot(h*v, v)))
            result['records'].append(dict(label=label, cells=n, depth=float(sum(h)),
                widths=h.tolist(), wave_xi0=float(wave), bulk_gap_mass=local,
                normal_gradient_coefficient=measured, relative_to_expected=measured/expected,
                born_residual=float(r['born_residual'])))
            save()
            print(json.dumps(result['records'][-1]), flush=True)
        result['status'] = 'complete'
    except Exception as error:
        result.update(status='unresolved', failure=repr(error))
        raise
    finally:
        save()


if __name__ == '__main__':
    main()
