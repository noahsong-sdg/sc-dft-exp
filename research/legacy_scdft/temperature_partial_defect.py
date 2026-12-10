"""Saved complete LEFT-column defect diagnostic; ordinary floats, not a certificate."""
import array
import heapq
import json
import math
from pathlib import Path
import resource
import sys
import time

from fetch_public_response_inputs import digest
from inverse_material_run import identity, require
from stream_inverse_action import column
from temperature_compact_p_material import analyze as pilot_readback


def coefficients(q, p, w):
    rank = len(w)
    return [[math.fsum(w[r][k]*(pc[k]-qc[k]) for k in range(rank))
             for r in range(rank)] for qc, pc in zip(q, p)]


def envelope_rows(path, n, left, c, d):
    """Choose promising rows without storing U. Scores are not certificates."""
    rank = len(c[0]); scores = array.array('d', [0.])*n
    scales = [math.fsum(abs(cj[r]*dj) for cj, dj in zip(c, d)) for r in range(rank)]
    with Path(path).open('rb') as stream:
        for scale in scales:
            for first in range(0, n, 65536):
                values = column(stream, min(65536, n-first))
                for j, value in enumerate(values):
                    if not math.isfinite(value):raise ValueError('Nonfinite U screening value')
                    scores[first+j] += abs(value)*scale
    if any(not math.isfinite(x) for x in scores):raise ValueError('Nonfinite U screening score')
    return sorted(set(heapq.nlargest(min(8, left), range(left), key=scores.__getitem__)+
                      heapq.nlargest(min(8, n-left), range(left, n), key=scores.__getitem__)))


def evaluate(q, p, w, d, u, a):
    """For selected complete columns, form C=W(P-Q^T), then (A+UC)D.

    q,p are column lists of rank entries; w is row-major here. u,a contain
    selected rows. These partial sums cannot establish a full-space upper bound.
    """
    rank = len(w); width = len(d)
    if (not 1 <= rank <= 64 or width < 1 or len(q) != width or len(p) != width
            or not u or len(a) != len(u) or any(len(row) != rank for row in (*w, *q, *p, *u))
            or any(len(row) != width for row in a)
            or any(not math.isfinite(x) for row in (*w, *q, *p, *u, *a, d) for x in row)
            or any(x < 0 for x in d)):
        raise ValueError('Invalid partial defect dimensions/values')
    c = coefficients(q, p, w)
    entries = [[(av+math.fsum(ur[k]*cj[k] for k in range(rank)))*dj
                for av, cj, dj in zip(ar, c, d)] for ur, ar in zip(u, a)]
    sums = [math.fsum(map(abs, row)) for row in entries]
    if any(not math.isfinite(x) for row in (*c, *entries, sums) for x in row):
        raise ValueError('Nonfinite partial defect arithmetic')
    return dict(entries=entries, partial_absolute_row_sums=sums, max_partial_absolute_row_sum=max(sums))


def selected(compact, pilot, counts, beta):
    compact, pilot = Path(compact), Path(pilot)
    left, right, maximum, rank = counts; n = left+right; width = 64
    if (left < width or right < 1 or maximum != max(left, right) or not 1 <= rank <= 64
            or not math.isfinite(beta) or beta <= 0):raise ValueError('Invalid saved partial defect context')
    expected = {'compact-q.bin':n*rank, 'compact-u.bin':n*rank,
                'compact-state.bin':5*n, 'compact-w.bin':rank*rank}
    if (any((compact/name).stat().st_size != 8*size for name, size in expected.items())
            or (pilot/'compact-p.bin').stat().st_size != 8*n*rank
            or any((pilot/f'compact-kernel-{tile}.bin').stat().st_size != 64*8*right for tile in (1, 2))):
        raise ValueError('Stale saved partial defect shape')
    indices = sorted({0, (left-1)//2, left-1, left, left+(right-1)//2, n-1})
    with (compact/'compact-state.bin').open('rb') as stream:
        stream.seek(8*n); xi = column(stream, width)
        stream.seek(16*n); dk = column(stream, width)
        stream.seek(24*n); z = column(stream, n)
        stream.seek(32*n); d = column(stream, width)
    if any(not math.isfinite(x) for values in (xi, dk, z, d) for x in values) or any(1+x <= 0 for x in z):
        raise ValueError('Invalid saved partial defect state')
    weights = [k/2*(beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)) for x, k in zip(xi, dk)]
    with (compact/'compact-w.bin').open('rb') as stream:small = column(stream, rank*rank)
    w = [[small[r+rank*k] for k in range(rank)] for r in range(rank)]
    with (compact/'compact-q.bin').open('rb') as stream:
        qc = []
        for k in range(rank):
            stream.seek(8*k*n); qc.append(column(stream, width))
    q = [[qc[k][j] for k in range(rank)] for j in range(width)]
    with (pilot/'compact-p.bin').open('rb') as stream:
        p = [column(stream, rank) for _ in range(width)]
    # Validate the short coefficient inputs before using their screening scores.
    evaluate(q, p, w, d, [[0.]*rank], [[0.]*width])
    screened = envelope_rows(compact/'compact-u.bin', n, left, coefficients(q, p, w), d)
    indices = sorted(set(indices+screened))
    with (compact/'compact-u.bin').open('rb') as stream:
        u = []
        for i in indices:
            row = []
            for k in range(rank):
                stream.seek(8*(k*n+i)); row.append(column(stream, 1)[0])
            u.append(row)
    a = [[0.]*width for _ in indices]
    for tile in (1, 2):
        with (pilot/f'compact-kernel-{tile}.bin').open('rb') as stream:
            for row, i in enumerate(indices):
                if i < left:continue  # Original A is zero on same-side blocks; UC is not.
                for k in range(32):
                    j = 32*(tile-1)+k
                    stream.seek(8*((32+k)*right+i-left))  # A10 uses kernel orientation 2.
                    a[row][j] = -column(stream, 1)[0]*weights[j]/(1+z[i])
    return dict(selected_row_indices_1based=[i+1 for i in indices],
                row_selection='fixed first/middle/last per side plus top8 per-side UC triangle-envelope scores',
                envelope_selected_rows_1based=[i+1 for i in screened],
                complete_LEFT_column_indices_1based=list(range(1, width+1)),
                partial_RIGHT_columns_used=False, **evaluate(q, p, w, d, u, a))


def analyze(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m = json.loads(mp.read_text()); recorded = json.loads(rp.read_text())
    replayed = pilot_readback(mp)
    if any(recorded.get(k) != v for k, v in replayed.items()):
        raise ValueError('Different accepted matched P pilot result')
    root = Path(m['cwd']); control = root/'compact-P-control.in'
    pins = {item['path']:item for item in m['files']}; require(pins, (control,))
    compact = Path(control.read_text().splitlines()[1])
    consumed = [compact/name for name in ('compact-q.bin', 'compact-u.bin', 'compact-state.bin', 'compact-w.bin')]
    require(pins, consumed)
    consumed.extend(root/name for name in ('compact-p.bin', 'compact-kernel-1.bin', 'compact-kernel-2.bin'))
    for path in consumed[4:]:
        if identity(path) != replayed['outputs'][path.name]:raise ValueError('Changed accepted partial defect payload')
    before = {str(p):identity(p) for p in (mp, rp, control, *consumed, Path(__file__).resolve())}
    measured = selected(compact, root, m['counts'], m['beta'])
    if any(identity(path) != item for path, item in before.items()):
        raise ValueError('Changed partial defect input during readback')
    return dict(**measured, input_identities=list(before.values()),
                ordinary_float_partial_sum_exceeds_one=measured['max_partial_absolute_row_sum'] > 1,
                source_sha256=digest(Path(__file__).resolve()),
                complete_P=False, full_space_norm_measured=False, outward_error_bound=False,
                sufficient_contraction_certified=False, conditioned_gap_error_bounded=False,
                physical_response_verified=False)


if __name__ == '__main__':
    began = time.perf_counter(); result = analyze(*sys.argv[1:3])
    result['postprocessing_cost'] = dict(wall_s=time.perf_counter()-began,
        process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        excluded_from_guarded_native_total=True)
    destination = Path(sys.argv[3])
    with destination.open('x') as stream:json.dump(result, stream, indent=2, allow_nan=False); stream.write('\n')
    print(json.dumps({k:result[k] for k in ('selected_row_indices_1based', 'partial_absolute_row_sums',
        'max_partial_absolute_row_sum', 'ordinary_float_partial_sum_exceeds_one', 'postprocessing_cost')}))
