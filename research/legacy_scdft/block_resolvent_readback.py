"""Independent saved-block matrices, inverse and correction controls; no error certificate."""
import array
import math
from pathlib import Path

from block_factor_readback import vector
from stream_inverse_action import column


def check(root, upath, cpath, diagonal, rhs, counts, rank, full_matrix=True):
    root, upath, cpath = map(Path, (root, upath, cpath)); n = sum(counts)
    if (len(counts) != 2 or min(counts) < 1 or not 1 <= rank <= 64 or len(diagonal) != n or len(rhs) != n
            or any(not math.isfinite(x) for v in (diagonal, rhs) for x in v) or any(x < 0 for x in diagonal)
            or any(p.stat().st_size != 8*n*rank for p in (upath, cpath))):raise ValueError('Invalid block resolvent context')
    first = 0; measured = []; corrected = array.array('d'); all_invertible = True
    for side, size in enumerate(counts, 1):
        prefix = root/f'block-{side}'; last = first+size
        m = vector(str(prefix)+'-matrix.bin', rank*rank)
        indices = list(range(rank)) if full_matrix else sorted({0, (rank-1)//2, rank-1})
        ratios = []
        with upath.open('rb') as us:
            for j in indices:
                us.seek(8*(j*n+first)); u = column(us, size)
                weighted = [d*x for d, x in zip(diagonal[first:last], u)]; sums = {i:[] for i in indices}; scales = {i:[] for i in indices}
                with cpath.open('rb') as cs:
                    cs.seek(8*rank*first)
                    for start in range(0, size, 1024):
                        width = min(1024, size-start); c = column(cs, rank*width)
                        for i in indices:
                            terms = [c[k*rank+i]*weighted[start+k] for k in range(width)]
                            sums[i].append(math.fsum(terms)); scales[i].append(math.fsum(map(abs, terms)))
                for i in indices:
                    expected = float(i == j)-math.fsum(sums[i]); error = abs(expected-m[j*rank+i])
                    bound = 1e-28+1e-10*(float(i == j)+math.fsum(scales[i]))
                    if not math.isfinite(error) or not math.isfinite(bound) or error > bound:raise ValueError('Independent block matrix mismatch')
                    ratios.append(error/bound)
        status = Path(str(prefix)+'-status.txt').read_text().splitlines()
        if len(status) != 2:raise ValueError('Stale block resolvent status')
        report = dict(side=side, states=size, matrix_entries_checked=len(indices)**2, matrix_max_error_over_bound=max(ratios))
        if status[0] == 'singular; no inverse or corrected residual':
            pivot = int(status[1])
            if not 1 <= pivot <= rank or any(Path(str(prefix)+suffix).exists() for suffix in ('-inverse.bin', '-corrected.bin', '-identity-image.bin')):
                raise ValueError('Invalid singular block record')
            # A native singular status is a negative result; never accept an inverse.
            report.update(invertible=False, singular_lu_pivot=pivot); all_invertible = False
        elif status[0] == 'invertible; numerical controls required; NOT a certificate':
            norm, rcond = map(float, status[1].split()); w = vector(str(prefix)+'-inverse.bin', rank*rank)
            mnorm = max(math.fsum(abs(m[j*rank+i]) for i in range(rank)) for j in range(rank))
            if not 0 <= rcond <= 1 or not math.isfinite(rcond) or not math.isfinite(norm) or abs(norm-mnorm) > 1e-10*mnorm:
                raise ValueError('Invalid block condition estimate')
            errors = [max(abs(math.fsum(a[k*rank+i]*b[j*rank+k] for k in range(rank))-float(i == j))
                          for i in range(rank) for j in range(rank)) for a, b in ((m, w), (w, m))]
            if any(not math.isfinite(x) or x > 1e-10 for x in errors):raise ValueError('Block two-sided inverse mismatch')
            y = vector(str(prefix)+'-corrected.bin', size); native_identity = vector(str(prefix)+'-identity-image.bin', size)
            overlaps = {name:[[] for _ in range(rank)] for name in ('rhs', 'answer')}
            right_sides = (('rhs', rhs[first:last]), ('answer', y))
            with cpath.open('rb') as cs:
                cs.seek(8*rank*first)
                for start in range(0, size, 1024):
                    width = min(1024, size-start); c = column(cs, rank*width)
                    for name, v in right_sides:
                        for k in range(rank):
                            overlaps[name][k].append(math.fsum(c[j*rank+k]*diagonal[first+start+j]*v[start+j] for j in range(width)))
            a, b = (list(map(math.fsum, overlaps[name])) for name in ('rhs', 'answer'))
            wa = [math.fsum(w[j*rank+i]*a[j] for j in range(rank)) for i in range(rank)]
            predicted = array.array('d', rhs[first:last]); image = array.array('d', y)
            magnitude = array.array('d', (abs(x) for x in rhs[first:last]))
            with upath.open('rb') as us:
                for k in range(rank):
                    us.seek(8*(k*n+first)); u = column(us, size)
                    for j, value in enumerate(u):
                        predicted[j] += value*wa[k]; image[j] -= value*b[k]; magnitude[j] += abs(value*wa[k])+abs(value*b[k])
            bounds = [1e-30+1e-10*x for x in magnitude]
            action_errors = [max(abs(a-b), abs(c-d), abs(c-e)) for a, b, c, d, e in zip(predicted, y, image, native_identity, rhs[first:last])]
            if any(not math.isfinite(e) or e > bound for e, bound in zip(action_errors, bounds)):raise ValueError('Independent block correction mismatch')
            corrected.extend(y)
            report.update(invertible=True, matrix_one_norm=mnorm, lapack_rcond_one_estimate=rcond,
                inverse_one_norm=max(math.fsum(abs(w[j*rank+i]) for i in range(rank)) for j in range(rank)),
                two_sided_inverse_max_errors=errors, correction_action_max_error_over_bound=max(e/b for e, b in zip(action_errors, bounds)),
                corrected_rhs_infinity=max(map(abs, y)))
        else:raise ValueError('Unknown block resolvent status')
        measured.append(report); first = last
    path = root/'corrected-residual.bin'
    if all_invertible:
        if vector(path, n).tobytes() != corrected.tobytes():raise ValueError('Different combined corrected residual')
    elif path.exists():raise ValueError('Singular blocks cannot supply a combined correction')
    return dict(blocks=measured, all_blocks_invertible=all_invertible, full_matrix_replayed=full_matrix,
        corrected_preconditioned_residual_infinity=max(map(abs, corrected)) if all_invertible else None,
        inverse_adopted=False, full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
