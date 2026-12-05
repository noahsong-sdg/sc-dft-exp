"""Validate exact discrete Bloch prediction and price spatial qualification."""
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np
from born_cell import evaluate
from cell_bloch_reference import gradient
from fourier_born_reference import response
from stability import bulk_gap, matsubara_rule

ROOT = Path(__file__).parent


def main():
    output = ROOT/'cell_resolution.json'
    if output.exists():
        raise FileExistsError(output)
    start = time.monotonic()
    ratio, gamma = .999, math.pi/2
    gap = bulk_gap(ratio)
    nodes, weights = matsubara_rule(8, 8192, 6)
    factor = 2*ratio*math.exp(.5772156649015329)
    omega, weights = factor*(nodes+.5), factor*weights
    sources = [Path(__file__), ROOT/'cell_bloch_reference.py', ROOT/'born_cell.py',
               ROOT/'stability.py', ROOT/'fourier_born_reference.py',
               ROOT/'nb_near_tc_dispersion.json', ROOT/'nb_near_tc_dispersion_refined.json']
    out = dict(scope=__doc__, protocol_python=Path(__file__).read_text(), status='running',
        source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
        ratio=ratio, gamma=gamma, matched_previous=[], predictions=[])
    def save():
        out['wall_seconds'] = time.monotonic()-start
        output.write_text(json.dumps(out, indent=2)+'\n')
    save()
    try:
        for name in ['nb_near_tc_dispersion.json', 'nb_near_tc_dispersion_refined.json']:
            for row in json.loads((ROOT/name).read_text())['records']:
                if not row['label'].startswith('uniform'):
                    continue
                predicted = gradient(gap, gamma, omega, weights, row['wave_xi0'], row['widths'][0])
                out['matched_previous'].append(dict(label=row['label'], predicted=predicted,
                    measured=row['normal_gradient_coefficient'],
                    relative_difference=predicted/row['normal_gradient_coefficient']-1))
        wave = math.pi/16
        local = response(gap, 0., gamma, omega, weights, gap, 0., 0., 32, 32)[0, 0]
        continuum = (response(gap, 0., gamma, omega, weights, gap, wave, 0., 32, 32)[0, 0]-local)/wave**2
        for width in [1., .5, .25, .125, .0625, .03125, .015625]:
            predicted = gradient(gap, gamma, omega, weights, wave, width)
            out['predictions'].append(dict(width=width, coefficient=predicted,
                independent_continuum=float(continuum), relative_excess=float(predicted/continuum-1)))
        save()
        # Unseen full cell calculation: same width as a new prediction,
        # shorter domain to keep the original remaining allocation intact.
        h = np.full(64, .125)
        wave = math.pi/sum(h)
        tick = time.monotonic()
        r = evaluate(np.full(64, gap), np.zeros(64), h, ratio, gamma,
                     matsubara_rule(8, 8192, 6), gap, 0., 8, 16)
        jac = r['gap_tangent'][:, :64]
        v = np.cos(wave*(np.cumsum(h)-h/2))
        local_mass = float(np.dot(h, jac@np.ones(64))/sum(h))
        measured = float(np.dot(h*v, jac@v-local_mass*v)/(wave**2*np.dot(h*v, v)))
        predicted = gradient(gap, gamma, omega, weights, wave, .125)
        out['unseen_full_control'] = dict(cells=64, width=.125, depth=8., wave=float(wave),
            coefficient=measured, predicted=predicted, relative_difference=predicted/measured-1,
            wall_seconds=time.monotonic()-tick, born_residual=float(r['born_residual']))
        if abs(predicted/measured-1) > 1e-9:
            raise RuntimeError('Independent cell Bloch prediction failed unseen full control')
        out['status'] = 'complete'
    except Exception as error:
        out.update(status='unresolved', failure=repr(error))
        raise
    finally:
        save()


if __name__ == '__main__':
    main()
