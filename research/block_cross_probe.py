"""Saved original-field cross-block lower-bound probes; never a full norm bound."""
import array
import hashlib
import math
from pathlib import Path

from block_factor_readback import vector
from stream_inverse_action import column


def probes(root, upath, cpath, diagonal, field, image, counts, rank):
    root, upath, cpath = map(Path, (root, upath, cpath)); n = sum(counts)
    if (len(counts) != 2 or min(counts) < 1 or not 1 <= rank <= 64
            or any(len(v) != n for v in (diagonal, field, image))
            or any(not math.isfinite(x) for v in (diagonal, field, image) for x in v)
            or any(d <= 0 for d in diagonal)
            or any(p.stat().st_size != 8*n*rank for p in (upath, cpath))):
        raise ValueError('Invalid saved cross-probe context')
    result = []
    for side, (first, size) in enumerate(((0, counts[0]), (counts[0], counts[1])), 1):
        last = first+size; other = slice(counts[0], n) if side == 1 else slice(0, counts[0])
        # v is chosen explicitly from the measured field. This is not a P-action
        # validation and does not infer any inherited basis action U=AQ.
        input_vector = array.array('d', (f/d for f, d in zip(field[other], diagonal[other])))
        input_norm = math.hypot(*input_vector)
        if not math.isfinite(input_norm) or input_norm == 0:raise ValueError('Unresolved cross-probe input')
        w = vector(root/f'block-{side}-inverse.bin', rank*rank)
        a = [[] for _ in range(rank)]
        with cpath.open('rb') as cs:
            for start in range(0, n, 1024):
                width = min(1024, n-start); c = column(cs, rank*width)
                for k in range(rank):
                    a[k].append(math.fsum(c[j*rank+k]*field[start+j] for j in range(width)
                                         if not first <= start+j < last))
        a = list(map(math.fsum, a)); base = array.array('d', image[first:last])
        magnitude = array.array('d', map(abs, base))
        with upath.open('rb') as us:
            for k in range(rank):
                us.seek(8*(k*n+first)); u = column(us, size)
                for j, value in enumerate(u):base[j] += value*a[k]; magnitude[j] += abs(value*a[k])
        def overlaps(values):
            sums = [[] for _ in range(rank)]
            with cpath.open('rb') as cs:
                cs.seek(8*rank*first)
                for start in range(0, size, 1024):
                    width = min(1024, size-start); c = column(cs, rank*width)
                    for k in range(rank):
                        sums[k].append(math.fsum(c[j*rank+k]*diagonal[first+start+j]*values[start+j] for j in range(width)))
            return list(map(math.fsum, sums))
        b = overlaps(base); coef = [math.fsum(w[j*rank+i]*b[j] for j in range(rank)) for i in range(rank)]
        output = array.array('d', base)
        with upath.open('rb') as us:
            for k in range(rank):
                us.seek(8*(k*n+first)); u = column(us, size)
                for j, value in enumerate(u):output[j] += value*coef[k]; magnitude[j] += abs(value*coef[k])
        b = overlaps(output); identity_image = array.array('d', output)
        with upath.open('rb') as us:
            for k in range(rank):
                us.seek(8*(k*n+first)); u = column(us, size)
                for j, value in enumerate(u):identity_image[j] -= value*b[k]; magnitude[j] += abs(value*b[k])
        ratios = [abs(x-y)/(1e-28+1e-10*s) for x, y, s in zip(identity_image, base, magnitude)]
        if any(not math.isfinite(x) or x > 1 for x in ratios):raise ValueError('Cross-probe original-factor identity mismatch')
        output_norm = math.hypot(*output); ratio = output_norm/input_norm
        if not math.isfinite(ratio):raise ValueError('Nonfinite cross-probe ratio')
        result.append(dict(output_side=side, input_side=3-side, input_states=len(input_vector), output_states=size,
            input_two_norm=input_norm, output_two_norm=output_norm, unit_two_norm_lower_bound_probe=ratio,
            original_factor_identity_max_error_over_bound=max(ratios),
            input_sha256=hashlib.sha256(input_vector.tobytes()).hexdigest(),
            output_sha256=hashlib.sha256(output.tobytes()).hexdigest()))
    return dict(probes=result, native_kernels_evaluated=False, inherited_basis_actions_assumed=False,
        full_space_norm_upper_bound_measured=False, inverse_adopted=False,
        conditioned_gap_error_bounded=False, physical_response_verified=False)
