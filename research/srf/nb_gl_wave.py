"""Near-Tc GL wave comparator for the Nb impurity pilot, not low-T physics."""
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from gl_reference import GL
from born_cell import evaluate
from stability import bulk_gap, matsubara_rule

ROOT = Path(__file__).parent


def calculate(cells, kappa):
    model = GL(cells, kappa)
    cache = {}
    def profile(q):
        if q not in cache:
            seed = cache[min(cache, key=lambda old: abs(old-q))]['state'] if cache else None
            cache[q] = model.solve(q, seed)
            if min(cache[q]['f']) <= 0:
                raise RuntimeError('Positive Meissner GL profile required')
        return cache[q]
    roots = []
    for wave in [0., .125, .25, .375, .5, .625, .75, 1.]:
        low, high = .5, 1.3
        if not model.eigenvalue(profile(low), wave) > 0 > model.eigenvalue(profile(high), wave):
            raise RuntimeError('GL wave threshold not bracketed')
        for _ in range(12):
            mid = (low+high)/2
            if model.eigenvalue(profile(mid), wave) > 0:
                low = mid
            else:
                high = mid
        roots.append(dict(wave_lambda=wave, qs_gl=[low, high],
                          field_over_bc=[profile(low)['field'], profile(high)['field']],
                          eigenvalues=[model.eigenvalue(profile(low), wave),
                                       model.eigenvalue(profile(high), wave)]))
    return dict(cells=cells, kappa_gl=kappa, roots=roots,
                earliest_sampled=min(roots, key=lambda row: sum(row['qs_gl'])))


def stiffness_limit(gamma, chi):
    """Homogeneous current tangent only; not a spatial stability benchmark."""
    rows = []
    for ratio in [.98, .99, .995, .999]:
        bulk = bulk_gap(ratio)
        slopes = []
        residuals = []
        for rate in [0., gamma]:
            response = evaluate(np.full(2, bulk), np.zeros(2), np.ones(2),
                                ratio, rate, matsubara_rule(8, 8192, 6), bulk,
                                0., 8, 16)
            slopes.append(float(np.mean(response['jy'][:, 3:].sum(axis=1))))
            residuals.append(float(response['born_residual']))
        measured = slopes[1]/slopes[0]
        rows.append(dict(ratio=ratio, current_slopes=slopes,
                         born_residuals=residuals, stiffness_ratio=measured,
                         near_tc_chi=chi, relative_difference=measured/chi-1))
    return rows


def main():
    output = ROOT/'nb_gl_wave.json'
    if output.exists():
        raise FileExistsError(output)
    coefficients = ROOT/'nb_scattering_gl_coefficients.json'
    coefficient = json.loads(coefficients.read_text())['records'][-1]
    kappa = coefficient['kappa_gl_near_tc']
    start = time.monotonic()
    result = dict(scope=__doc__, protocol_python=Path(__file__).read_text(),
                  source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in [Path(__file__), ROOT/'gl_reference.py',
                                           ROOT/'stability.py', ROOT/'born_cell.py',
                                           ROOT/'cell_film.py', coefficients]},
                  results=[], status='running')
    try:
        for cells in [96, 192]:
            result['results'].append(calculate(cells, kappa))
            print(json.dumps(result['results'][-1]), flush=True)
        result['homogeneous_stiffness_limit'] = stiffness_limit(
            coefficient['gamma'], coefficient['chi_16384'])
        result['status'] = 'complete'
    except Exception as error:
        result.update(status='unresolved', failure=repr(error))
        raise
    finally:
        result['wall_seconds'] = time.monotonic()-start
        output.write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
