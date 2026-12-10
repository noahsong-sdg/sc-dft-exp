"""Independent saved-field control P f = Q^T D(A f); caller binds native parents."""
import math
from pathlib import Path
import sys

from stream_inverse_action import column


def compare(qpath, ppath, diagonal, field, image, rank):
    """Stream both contractions without dividing the field by a small D."""
    n = len(diagonal); qpath, ppath = Path(qpath), Path(ppath)
    if (sys.byteorder != 'little' or n < 1 or not 1 <= rank <= 64
            or len(field) != n or len(image) != n
            or any(not math.isfinite(x) for values in (diagonal, field, image) for x in values)
            or any(x < 0 for x in diagonal) or not any(field) or not any(image)):
        raise ValueError('Invalid nontrivial P field-action context')
    if any(path.stat().st_size != 8*n*rank for path in (qpath, ppath)):
        raise ValueError('Stale P field-action matrix shape')
    weighted_image = [d*x for d, x in zip(diagonal, image)]
    if not all(map(math.isfinite, weighted_image)):raise ValueError('Nonfinite weighted field image')
    sums = [[] for _ in range(rank)]; scales = [[] for _ in range(rank)]
    with ppath.open('rb') as stream:
        for first in range(0, n, 1024):
            width = min(1024, n-first); values = column(stream, width*rank)
            for r in range(rank):
                terms = [values[j*rank+r]*field[first+j] for j in range(width)]
                if not all(map(math.isfinite, terms)):raise ValueError('Nonfinite P field product')
                sums[r].append(math.fsum(terms)); scales[r].append(math.fsum(map(abs, terms)))
    left = list(map(math.fsum, sums)); right = []; bounds = []
    with qpath.open('rb') as stream:
        for r in range(rank):
            q = column(stream, n); terms = [x*y for x, y in zip(q, weighted_image)]
            if not all(map(math.isfinite, terms)):raise ValueError('Nonfinite Q field-image product')
            right.append(math.fsum(terms))
            bounds.append(1e-28+1e-10*(math.fsum(scales[r])+math.fsum(map(abs, terms))))
    errors = [abs(a-b) for a, b in zip(left, right)]
    if any(not math.isfinite(b) or not math.isfinite(e) or e > b for e, b in zip(errors, bounds)):
        raise ValueError('Independent full P field-action mismatch')
    return dict(controls=rank, left_P_field=left, right_QT_D_image=right,
                absolute_errors=errors, bounds=bounds, max_absolute_error=max(errors),
                max_error_over_bound=max(e/b for e, b in zip(errors, bounds)),
                field_divided_by_D=False, full_space_norm_measured=False,
                conditioned_gap_error_bounded=False, physical_response_verified=False)
