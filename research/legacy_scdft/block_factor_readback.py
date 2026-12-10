"""Independent saved-factor/SVD witness controls; ordinary floats, not a certificate."""
import array
import math
from pathlib import Path

from stream_inverse_action import column


def vector(path, size):
    if Path(path).stat().st_size != 8*size:raise ValueError('Stale block spectrum output shape')
    with Path(path).open('rb') as stream:return column(stream, size)


def check(root, upath, cpath, diagonal, h, counts, rank):
    root, upath, cpath = map(Path, (root, upath, cpath)); n = sum(counts)
    if (len(counts) != 2 or min(counts) < rank or not 1 <= rank <= 64
            or len(diagonal) != n or len(h) != n or any(not math.isfinite(d) or d < 0 for d in diagonal)
            or any(not math.isfinite(x) or x <= 0 for x in h)
            or any(path.stat().st_size != 8*n*rank for path in (upath, cpath))):
        raise ValueError('Invalid block spectrum readback context')
    outputs = []; first = 0
    for side, size in enumerate(counts, 1):
        prefix = root/f'block-{side}'; last = first+size
        s = vector(str(prefix)+'-factor-singular.bin', rank); singular = vector(str(prefix)+'-singular.bin', rank)
        if any(list(values) != sorted(values, reverse=True) or min(values) < 0 for values in (s, singular)):
            raise ValueError('Invalid block singular values')
        vt = vector(str(prefix)+'-factor-vt.bin', rank*rank)
        orth = max(abs(math.fsum(vt[k+i*rank]*vt[k+j*rank] for k in range(rank))-float(i == j))
                   for i in range(rank) for j in range(rank))
        if orth > 1e-9:raise ValueError('Nonorthogonal block factor singular vectors')
        samples = sorted({0, (rank-1)//2, rank-1}); gram_ratios = []
        with upath.open('rb') as stream:
            cols = []
            for k in samples:
                stream.seek(8*(k*n+first)); cols.append(column(stream, size))
        for ai, i in enumerate(samples):
            for bj, j in enumerate(samples):
                terms = [a*b/(hj*hj) for a, b, hj in zip(cols[ai], cols[bj], h[first:last])]
                transformed = [s[k]*s[k]*vt[k+i*rank]*vt[k+j*rank] for k in range(rank)]
                error = abs(math.fsum(terms)-math.fsum(transformed))
                bound = 1e-28+1e-10*(math.fsum(map(abs, terms))+math.fsum(map(abs, transformed)))
                if not math.isfinite(error) or not math.isfinite(bound) or error > bound:
                    raise ValueError('Independent block factor Gram mismatch')
                gram_ratios.append(error/bound)
        v = vector(str(prefix)+'-input.bin', size); image = vector(str(prefix)+'-image.bin', size)
        vnorm = math.sqrt(math.fsum(x*x for x in v))
        if abs(vnorm-1) > 1e-9:raise ValueError('Unnormalized block witness')
        partials = [[] for _ in range(rank)]
        with cpath.open('rb') as stream:
            stream.seek(8*first*rank)
            for start in range(0, size, 1024):
                width = min(1024, size-start); c = column(stream, rank*width)
                for k in range(rank):
                    partials[k].append(math.fsum(c[j*rank+k]*diagonal[first+start+j]*h[first+start+j]*v[start+j]
                                                for j in range(width)))
        small = list(map(math.fsum, partials)); expected = array.array('d', [0.])*size
        magnitudes = array.array('d', [0.])*size
        with upath.open('rb') as stream:
            for k in range(rank):
                stream.seek(8*(k*n+first)); u = column(stream, size)
                for j, value in enumerate(u):
                    term = value*small[k]/h[first+j]; expected[j] += term; magnitudes[j] += abs(term)
        errors = [abs(a-b) for a, b in zip(expected, image)]
        bounds = [1e-28+1e-10*x for x in magnitudes]
        if any(not math.isfinite(e) or not math.isfinite(b) or e > b for e, b in zip(errors, bounds)):
            raise ValueError('Independent original block action mismatch')
        norm = math.sqrt(math.fsum(x*x for x in image)); sigma = singular[0]
        if not math.isfinite(norm) or abs(norm-sigma) > 1e-28+1e-10*(norm+sigma):
            raise ValueError('Block witness norm differs from singular norm')
        outputs.append(dict(side=side, states=size, singular_values=list(singular), largest_singular=sigma,
            first_factor_singular_values=list(s), factor_orthogonality_error=orth,
            factor_Gram_max_error_over_bound=max(gram_ratios), witness_norm=vnorm,
            original_action_max_error_over_bound=max(e/b for e, b in zip(errors, bounds)),
            original_image_norm=norm, two_norm_criterion_numerically_excluded=sigma > 1,
            full_space_norm_measured=False, outward_certified=False, physical_response_verified=False))
        first = last
    return outputs
