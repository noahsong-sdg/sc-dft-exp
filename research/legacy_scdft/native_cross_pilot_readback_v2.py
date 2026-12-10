"""Read-only streamed v2 cross/actual-weight controls; not an enclosure."""
import array
import math
from pathlib import Path
from block_factor_readback import vector
from stream_inverse_action import column
from fetch_public_response_inputs import digest
from native_weight_readback import check as check_weights


def check(root, reference, statepath, kernels, counts, rank, beta, fingerprint, identities, weight_reference):
    root, reference = Path(root), Path(reference)
    left, right = counts; n = left+right
    if left < 64 or right < 1 or not 1 <= rank <= 64 or len(kernels) != 2 or not math.isfinite(beta) or beta <= 0:
        raise ValueError('Invalid native cross pilot context')
    meta = (root/'cross-checkpoint.meta').read_text().splitlines()
    if (len(meta) != 6 or meta[0] != 'ordered-cross-projection-checkpoint-v2; no resume or norm adoption'
            or meta[1] != fingerprint or list(map(int, meta[2].split())) != [left, right, rank, 64]
            or meta[3:] != identities):
        raise ValueError('Different native cross checkpoint context or coverage')
    for label in ('h', 'g'):
        a, b = root/f'cross-{label}.bin', reference/f'combined-{label}.bin'
        if a.stat().st_size != 8*rank*n or b.stat().st_size != a.stat().st_size:
            raise ValueError('Stale native cross projection shape')
        with a.open('rb') as one, b.open('rb') as two:
            while chunk := one.read(1024*1024):
                if chunk != two.read(len(chunk)):raise ValueError('Native/saved cross coefficient bits differ')
    for i, prior in enumerate(kernels, 1):
        target = root/f'cross-kernel-{i}.bin'
        if target.stat().st_size != 8*right*32*2 or digest(target) != digest(Path(prior)):
            raise ValueError('Different native/saved cross kernel control')
    state = vector(Path(statepath), 5*n)
    z, d = (state[i*n:(i+1)*n] for i in (3, 4))
    del state
    if any(x < 0 for x in d) or any(1+x <= 0 for x in z):raise ValueError('Invalid native cross state')
    weights = vector(root/'cross-weights.bin', n)
    _, weight_report = check_weights(root/'cross-weights.bin', Path(weight_reference), n)
    maxima = array.array('d', [0.])*n; weighted = [0., 0.]; pieces = [[], []]
    for tile in range(2):
        with (root/f'cross-kernel-{tile+1}.bin').open('rb') as stream:
            for j in range(32):
                for plane in (0, 1):
                    stream.seek(8*(plane*right*32+j*right)); kernel = column(stream, right)
                    def squares():
                        for i in range(right):
                            output, input_ = (tile*32+j, left+i) if plane == 0 else (left+i, tile*32+j)
                            a = -kernel[i]*weights[input_]/(1+z[output]); v = a*d[input_]
                            maxima[input_] = max(maxima[input_], abs(a))
                            weighted[plane] = max(weighted[plane], abs(v))
                            yield v*v
                    pieces[plane].append(math.fsum(squares()))
    actual_max = vector(root/'cross-amax.bin', n); summary = vector(root/'cross-summary.bin', 6)
    if actual_max != maxima or summary[2:4].tolist() != weighted:
        raise ValueError('Independent native cross maxima mismatch')
    baseline_raw = vector(reference/'combined-raw.bin', 2)
    if summary[:2].tobytes() != baseline_raw.tobytes():raise ValueError('Native/saved raw square bits differ')
    expected = list(map(math.fsum, pieces)); ratios = []
    for x, target in zip(summary[:2], expected):
        bound = 1e-28+1e-10*abs(target); error = abs(x-target)
        if x < 0 or error > bound:raise ValueError('Independent native weighted square mismatch')
        ratios.append(error/bound)
    progress = [line.split() for line in (root/'cross-progress.txt').read_text().splitlines()]
    if (len(progress) != 2 or any(len(row) != 4 for row in progress)
            or [list(map(int, row[:2])) for row in progress] != [[32, left], [64, left]]):
        raise ValueError('Different native cross progress coverage')
    times = [list(map(float, row[2:])) for row in progress]
    if (any(not math.isfinite(x) or x < 0 for row in times for x in row)
            or any(b < a for a, b in zip(*times)) or times[-1] != summary[4:6].tolist()):
        raise ValueError('Different native cross CPU summary')
    return dict(native_weight_error_bound=weight_report, all_h_coefficients_bitwise_equal=rank*n, all_g_coefficients_bitwise_equal=rank*n,
                kernel_controls_bitwise_equal=2, all_input_maxima_reconstructed=n,
                weighted_maxima_reconstructed=2, independently_reconstructed_raw_squares=expected,
                weighted_square_max_error_over_bound=max(ratios), kernel_cpu_s=summary[4], contraction_cpu_s=summary[5],
                completed_left_rows=64, complete_H=False, complete_G=False, native_kernels_evaluated=True,
                outward_certified=False, full_space_norm_measured=False, physical_response_verified=False)
