"""Independent saved H projections, numerical controls and blocked timing readback."""
import array
import math
from pathlib import Path

from block_factor_readback import vector
from stream_inverse_action import column


def check(root, cpath, statepath, kernels, counts, rank, stopat, beta, repeats, all_controls=False):
    root, cpath, statepath = map(Path, (root, cpath, statepath)); left, right = counts; n = left+right
    if (min(counts) < 1 or not 1 <= rank <= 64 or not 33 <= stopat <= min(64, left)
            or not 1 <= repeats <= 16 or not math.isfinite(beta) or beta <= 0
            or len(kernels) != 2 or cpath.stat().st_size != 8*rank*n):raise ValueError('Invalid saved projection context')
    state = vector(statepath, 5*n); xi = state[n:2*n]; dk = state[2*n:3*n]; z = state[3*n:4*n]; d = state[4*n:]
    if any(x < 0 for x in d) or any(1+x <= 0 for x in z):raise ValueError('Invalid saved projection state')
    weights = array.array('d', (weight/2*(beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)) for x, weight in zip(xi, dk)))
    blocks = [vector(path, right*width*2) for path, width in zip(kernels, (32, stopat-32))]
    sums = [[[] for _ in range(rank)] for _ in (0, 1)]
    with cpath.open('rb') as cs:
        for first in range(0, n, 1024):
            width = min(1024, n-first); c = column(cs, rank*width)
            for k in range(rank):
                sums[0][k].append(math.fsum(abs(c[j*rank+k]*d[first+j]) for j in range(width) if first+j < stopat))
                sums[1][k].append(math.fsum(abs(c[j*rank+k]*d[first+j]) for j in range(width) if first+j >= left))
    maxima = [max(abs(x) for b, width in zip(blocks, (32, stopat-32)) for x in b[plane*right*width:(plane+1)*right*width]) for plane in (0, 1)]
    a01 = maxima[0]*max(map(abs, weights[left:]))/min(1+x for x in z[:stopat])
    a10 = maxima[1]*max(map(abs, weights[:stopat]))/min(1+x for x in z[left:])
    absolute_scale = max(a01*max(map(math.fsum, sums[0])), a10*max(map(math.fsum, sums[1])))
    bound = 1e-28+1e-10*absolute_scale
    if not math.isfinite(bound):raise ValueError('Nonfinite projection comparison bound')
    outputs = [root/name for name in ('reference-projection.bin', 'blocked-projection.bin')]
    if any(p.stat().st_size != 8*rank*n for p in outputs):raise ValueError('Stale projection result shape')
    max_error = 0.
    with outputs[0].open('rb') as rs, outputs[1].open('rb') as ts:
        for first in range(0, n, 1024):
            width = min(1024, n-first); a, b = (column(s, width*rank) for s in (rs, ts))
            if any(x != 0 for v in (a, b) for j in range(width) if stopat <= first+j < left for x in v[j*rank:(j+1)*rank]):
                raise ValueError('Nonzero unvisited projection columns')
            max_error = max(max_error, max(abs(x-y) for x, y in zip(a, b)))
    if max_error > bound:raise ValueError('Reference/blocked projection mismatch')
    ranks = range(rank) if all_controls else sorted({0, (rank-1)//2, rank-1})
    columns = list(range(stopat))+list(range(left, n)) if all_controls else sorted({0,31,stopat-1,left,left+(right-1)//2,n-1})
    control_ratios = []
    with cpath.open('rb') as cs, outputs[0].open('rb') as rs, outputs[1].open('rb') as ts:
        for j in columns:
            for k in ranks:
                terms = []
                if j < left:
                    block_index, offset = divmod(j, 32); width = (32, stopat-32)[block_index]
                    cs.seek(8*rank*left); c = column(cs, rank*right)
                    terms = [c[i*rank+k]*d[left+i]*(-blocks[block_index][right*width+offset*right+i]*weights[j]/(1+z[left+i])) for i in range(right)]
                else:
                    cs.seek(0); c = column(cs, rank*stopat)
                    for i in range(stopat):
                        block_index, offset = divmod(i, 32)
                        terms.append(c[i*rank+k]*d[i]*(-blocks[block_index][offset*right+j-left]*weights[j]/(1+z[i])))
                expected = math.fsum(terms); tolerance = 1e-28+1e-10*math.fsum(map(abs, terms))
                observed = []
                for stream in (rs, ts):stream.seek(8*(j*rank+k)); observed.append(column(stream, 1)[0])
                error = max(abs(x-expected) for x in observed)
                if not math.isfinite(error) or error > tolerance:raise ValueError('Independent oriented H coefficient mismatch')
                control_ratios.append(error/tolerance)
    lines = (root/'projection-timing.txt').read_text().splitlines()
    if len(lines) != 3 or lines[0] != 'saved-cross-projection-blocked-v1; reference BLAS versus blocked loops' or list(map(int, lines[1].split())) != [repeats, stopat]:
        raise ValueError('Stale projection timing record')
    times = list(map(float, lines[2].split()))
    if len(times) != 4 or any(not math.isfinite(t) or t < 0 for t in times) or times[0] == 0 or times[2] == 0:
        raise ValueError('Invalid projection timings')
    return dict(complete_H=False, stop_left_row=stopat, repeated_trials=repeats, reference_wall_s=times[0], reference_cpu_s=times[1],
        blocked_wall_s=times[2], blocked_cpu_s=times[3], saved_tile_blocked_wall_speedup=times[0]/times[2],
        all_coefficients_compared=rank*n, global_comparison_max_error=max_error, global_absolute_comparison_bound=bound,
        independent_coefficients=len(control_ratios), independent_coefficient_max_error_over_bound=max(control_ratios),
        native_kernels_evaluated=False, inverse_adopted=False, full_space_norm_measured=False,
        conditioned_gap_error_bounded=False, physical_response_verified=False)
