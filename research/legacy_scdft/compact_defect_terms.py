"""Stream complete saved LEFT-row defect terms; diagnostics, not norm certificates."""
import json
import math
from pathlib import Path
import resource
import sys
import time

from fetch_public_response_inputs import digest
from inverse_material_run import identity
from stream_inverse_action import column
from temperature_compact_defect import analyze as defect_readback


def decompose(cpath, diagonal, left, indices, urows, across, scales, rank):
    """For E=(A+UC)D, separate disjoint same/cross-side absolute sums.

    across contains the full A01 rows. scales defines positive diagonal changes
    of variables h: the weighted infinity row sum is sum_j |E_ij| h_j/h_i.
    Streaming keeps O(n + rank*1024) memory; no symmetry or cancellation bound.
    """
    n = len(diagonal); cpath = Path(cpath)
    if (not 0 < left < n or not 1 <= rank <= 64 or not indices or len(set(indices)) != len(indices)
            or any(type(i) is not int or not 0 <= i < left for i in indices)
            or len(urows) != len(indices) or len(across) != len(indices)
            or any(len(row) != rank for row in urows) or any(len(row) != n-left for row in across)
            or not all(math.isfinite(x) and x >= 0 for x in diagonal)
            or any(not math.isfinite(x) for row in (*urows, *across) for x in row)
            or not scales or any(len(h) != n or any(not math.isfinite(x) or x <= 0 for x in h) for h in scales.values())
            or cpath.stat().st_size != 8*n*rank):
        raise ValueError('Invalid complete LEFT defect decomposition context')
    keys = ('same_UCD', 'cross_UCD', 'cross_AD', 'cross_ED', 'signed_ED')
    parts = [{key:[] for key in keys} for _ in indices]
    weighted = [{key:[] for key in scales} for _ in indices]
    with cpath.open('rb') as stream:
        for first in range(0, n, 1024):
            width = min(1024, n-first); c = column(stream, width*rank)
            for sample, (i, ur, ar) in enumerate(zip(indices, urows, across)):
                chunk = {key:[] for key in keys}; changed = {key:[] for key in scales}
                for local in range(width):
                    j = first+local
                    uc = math.fsum(ur[k]*c[local*rank+k] for k in range(rank))*diagonal[j]
                    a = 0. if j < left else ar[j-left]*diagonal[j]
                    e = uc+a
                    chunk['same_UCD' if j < left else 'cross_UCD'].append(abs(uc))
                    chunk['cross_AD'].append(abs(a)); chunk['cross_ED'].append(abs(e) if j >= left else 0.)
                    chunk['signed_ED'].append(e)
                    for name, h in scales.items():changed[name].append(abs(e)*h[j]/h[i])
                for key in keys:parts[sample][key].append(math.fsum(chunk[key]))
                for key in scales:weighted[sample][key].append(math.fsum(changed[key]))
    rows = []
    for i, part, changed in zip(indices, parts, weighted):
        result = {key:math.fsum(value) for key, value in part.items()}
        result.update(row_index_1based=i+1, unweighted_sum=result['same_UCD']+result['cross_ED'],
                      weighted_sums={key:math.fsum(value) for key, value in changed.items()})
        numbers = [result[key] for key in keys]+[result['unweighted_sum'], *result['weighted_sums'].values()]
        if not all(map(math.isfinite, numbers)):raise ValueError('Nonfinite defect decomposition arithmetic')
        rows.append(result)
    return rows


def analyze(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    checked = defect_readback(mp); recorded = json.loads(rp.read_text()); m = json.loads(mp.read_text())
    if (any(recorded.get(k) != v for k, v in checked.items()) or checked['temperature_kelvin'] != 2
            or checked['complete_coverage'] is not False):
        raise ValueError('Unaccepted matched selected defect parent')
    root = Path(m['cwd']); p = json.loads(Path(m['p_manifest']).read_text())
    compact = Path((Path(p['cwd'])/'compact-P-control.in').read_text().splitlines()[1])
    left, right, _, rank = m['counts']; n = left+right; indices = [i-1 for i in checked['independent_rows'][:3]]
    paths = (mp, rp, compact/'compact-state.meta', compact/'compact-state.bin', compact/'compact-u.bin',
             root/'compact-c.bin', root/'defect-kernel-left.bin', Path(__file__).resolve())
    before = {str(path):identity(path) for path in paths}
    with (compact/'compact-state.bin').open('rb') as stream:gap, xi, dk, z, d = [column(stream, n) for _ in range(5)]
    beta = float((compact/'compact-state.meta').read_text().splitlines()[2])
    if not math.isfinite(beta) or beta <= 0 or any(1+x <= 0 for x in z):raise ValueError('Invalid defect state/beta')
    w = [k/2*(beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)) for k, x in zip(dk, xi)]
    urows = [[] for _ in indices]
    with (compact/'compact-u.bin').open('rb') as stream:
        for k in range(rank):
            for row, i in zip(urows, indices):stream.seek(8*(k*n+i)); row.append(column(stream, 1)[0])
    with (root/'defect-kernel-left.bin').open('rb') as stream:kernels = [column(stream, right) for _ in indices]
    across = [[-v*w[left+j]/(1+z[i]) for j, v in enumerate(kernel)] for i, kernel in zip(indices, kernels)]
    # Positive at every active state, fixed by accepted gap and thermal scale.
    h = [math.hypot(g, 2/beta) for g in gap]
    rows = decompose(root/'compact-c.bin', d, left, indices, urows, across, {'gap_thermal':h}, rank)
    errors = [abs(row['unweighted_sum']-value) for row, value in zip(rows, checked['independent_row_sums'][:3])]
    if any(e > b for e, b in zip(errors, checked['row_bounds'][:3])):
        raise ValueError('Decomposition differs from independent complete row')
    if any(identity(path) != item for path, item in before.items()):raise ValueError('Changed defect decomposition input')
    return dict(accepted_defect_manifest_sha256=digest(mp), accepted_defect_result_sha256=digest(rp),
        bindings=before, rows=rows, row_reconstruction_errors=errors, temperature_kelvin=2,
        weighted_norm_definition='h_i=hypot(gap_i,2/beta); sum_j abs(E_ij)*h_j/h_i',
        weighting_fitted_to_defect=False, full_space_norm_measured=False, outward_certified=False,
        conditioned_gap_error_bounded=False, physical_response_verified=False)


if __name__ == '__main__':
    began = time.perf_counter(); result = analyze(*sys.argv[1:3])
    result['postprocessing_cost'] = dict(wall_s=time.perf_counter()-began,
        process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        excluded_from_guarded_native_total=True)
    with Path(sys.argv[3]).open('x') as stream:json.dump(result, stream, indent=2, allow_nan=False); stream.write('\n')
    print(json.dumps(dict(rows=result['rows'], postprocessing_cost=result['postprocessing_cost'])))
