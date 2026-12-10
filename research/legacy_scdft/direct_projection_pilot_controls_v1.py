"""Streaming controls for a 64-LEFT direct pilot; caller owns provenance/receipt.

Stored kernels, weights, state and point factors are exact binary64 inputs here.
This diagnostic does not bound kernel construction, formation or thermal errors.
"""
from array import array
import math
from pathlib import Path
import sys


def vector(path, count):
    path = Path(path)
    if path.stat().st_size != 8*count:
        raise ValueError('Different binary shape')
    values = array('d')
    with path.open('rb') as stream:
        values.fromfile(stream, count)
    if sys.byteorder != 'little':
        values.byteswap()
    if not all(map(math.isfinite, values)):
        raise ValueError('Nonfinite binary input')
    return values


def check(root, *, state, points, left, right, rank):
    """Check ordered summaries and selected G entries, with no acceptance claim."""
    if any(type(x) is not int or x <= 0 for x in (left, right, rank)) or left <= 64 or rank > 64:
        raise ValueError('Expected partial 64-LEFT pilot geometry')
    root = Path(root)
    n = left+right
    s = vector(state, 5*n)
    p = vector(points, rank*n)
    w = vector(root/'direct-weights.bin', n)
    if any(1+s[3*n+j] <= 0 or s[4*n+j] < 0 for j in range(n)):
        raise ValueError('Invalid state denominator or derivative')
    maxima = array('d', [0.])*n
    squares = array('d', [0.])*n
    raw = [0., 0.]
    vmax = [0., 0.]
    columns = [0, 31, 63, left, left+(right-1)//2, n-1]
    directions = sorted({0, (rank-1)//2, rank-1})
    sums = {(j, k): [] for j in columns for k in directions}
    selected_right = [0, (right-1)//2, right-1]
    # Only three RIGHT kernel controls are retained for every LEFT state.
    thin = vector(root/'direct-right-kernels.bin', left*3*2)
    for plane in range(2):
        for k in range(3):
            if any(thin[plane*left*3+k*left+j] != 0 for j in range(64, left)):
                raise ValueError('Uncomputed RIGHT control suffix is nonzero')
    for tile in range(2):
        path = root/f'direct-kernel-{tile+1}.bin'
        if path.stat().st_size != 8*right*32*2:
            raise ValueError('Different retained kernel shape')
        with path.open('rb') as stream:
            for plane in range(2):
                for local in range(32):
                    j = tile*32+local
                    kernel = array('d')
                    kernel.fromfile(stream, right)
                    if sys.byteorder != 'little':
                        kernel.byteswap()
                    if not all(map(math.isfinite, kernel)):
                        raise ValueError('Nonfinite retained kernel')
                    for k, i in enumerate(selected_right):
                        if kernel[i] != thin[plane*left*3+k*left+j]:
                            raise ValueError('Different retained RIGHT overlap')
                    for i, value in enumerate(kernel):
                        column = left+i if plane == 0 else j
                        output = j if plane == 0 else left+i
                        a = -value*w[column]/(1+s[3*n+output])
                        squares[column] += a*a
                        maxima[column] = max(maxima[column], abs(a))
                        v = a*s[4*n+column]
                        raw[plane] += v*v
                        vmax[plane] = max(vmax[plane], abs(v))
                        if column in columns:
                            for k in directions:
                                sums[column, k].append(p[output*rank+k]*a)
    for name, expected in [('direct-amax.bin', maxima), ('direct-column-square.bin', squares)]:
        if vector(root/name, n) != expected:
            raise ValueError(f'Different ordered {name}')
    summary = vector(root/'direct-summary.bin', 6)
    if list(summary[:4]) != raw+vmax or any(x < 0 for x in summary[4:]):
        raise ValueError('Different ordered raw summary or invalid CPU time')
    # Scan G in chunks, retaining only selected controls. Avoid a second full factor.
    gpath = root/'direct-g.bin'
    if gpath.stat().st_size != 8*n*rank:
        raise ValueError('Different G shape')
    observed = {}
    with gpath.open('rb') as stream:
        for first in range(0, n, 256):
            count = min(256, n-first)
            values = array('d'); values.fromfile(stream, count*rank)
            if sys.byteorder != 'little':
                values.byteswap()
            for offset, value in enumerate(values):
                j, k = first+offset//rank, offset % rank
                if not math.isfinite(value):
                    raise ValueError('Nonfinite G')
                if 64 <= j < left and value != 0:
                    raise ValueError('Uncomputed LEFT G suffix is nonzero')
                if (j, k) in sums:
                    observed[j, k] = value
    for key, terms in sums.items():
        # Independent fsum diagnostic with a count-scaled reduction tolerance.
        expected = math.fsum(terms)
        scale = math.fsum(map(abs, terms))
        tolerance = (2*len(terms)+4)*sys.float_info.epsilon*scale + len(terms)*math.ulp(0.)
        if abs(observed[key]-expected) > tolerance:
            raise ValueError('Different selected G projection')
    return dict(left_complete_columns=64, right_partial_output_rows=64,
                right_input_columns_complete=False, selected_g_controls=len(sums),
                all_summary_entries_checked=True, full_space_norm_certified=False,
                provenance_and_guard_checked=False, kernel_cpu_s=summary[4],
                direct_and_summary_cpu_s=summary[5])
