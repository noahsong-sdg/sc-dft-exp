"""Match a temperature-bound compact state to native response assignment.

Caller must verify accepted state provenance; layout equality is not equilibrium
or current qualification. No gap interpolation or temperature substitution.
"""
import array
import math
from pathlib import Path
import re

from block_factor_readback import vector
from compact_defect_state import HEADER
from compare_legacy_gap import native_arrays, digest


def load(statepath, prepare):
    statepath, prepare = Path(statepath), Path(prepare)
    meta = statepath.with_name('compact-state.meta')
    lines = meta.read_text().splitlines()
    if statepath.name != 'compact-state.bin' or len(lines) != 6 or lines[0] != HEADER:
        raise ValueError('Temperature-bound compact state metadata required')
    shape = list(map(int, lines[1].split()))
    beta = float(lines[2])
    if (len(shape) != 4 or min(shape) < 1 or shape[2] != max(shape[:2])
            or not 1 <= shape[3] <= 64 or not math.isfinite(beta) or beta <= 0
            or any(re.fullmatch('[0-9a-f]{64}', item) is None for item in lines[3:])):
        raise ValueError('Invalid compact response context')
    counts, native = native_arrays(prepare)
    if counts[:3] != shape[:3]:
        raise ValueError('Compact/native response dimensions differ')
    left, right, maximum, _ = shape
    n = left+right
    state = vector(statepath, 5*n)
    gap = array.array('d', [0.])*(2*maximum)
    for side, size in enumerate((left, right)):
        compact_start = 0 if side == 0 else left
        padded_start = side*maximum
        for j in range(size):
            i, p = compact_start+j, padded_start+j
            if state[n+i] != native['xi'][p] or state[2*n+i] != native['dk'][p]:
                raise ValueError('Compact/native energy or quadrature weight differs')
            gap[p] = state[i]
    # vector() rejects nonfinite entries in every state field, including unused Z/D.
    return gap, dict(beta=beta, counts=shape[:3], rank=shape[3],
                     matched_active_states=n, gap_interpolated=False,
                     operator_sha256=lines[3], candidate_sha256=lines[4],
                     state_sha256=digest(statepath), metadata_sha256=digest(meta),
                     accepted_provenance_required=True, conditioned_gap_error_bounded=False)
