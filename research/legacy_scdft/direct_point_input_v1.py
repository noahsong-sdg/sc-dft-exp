"""Prepare authenticated direct point inputs; no native launch or acceptance.

Caller supplies independently qualified parent/state identities and native context.
Hash equality establishes identity, not scientific qualification of those premises.
The external run owner must pin every returned file before and after execution.
"""
import hashlib
import json
import math
from pathlib import Path
import struct

PROTOCOL = 'direct-point-input-v1; little-endian binary64 direction-fast'


def identity(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        while block := stream.read(65536):
            digest.update(block)
    return dict(path=str(path), bytes=path.stat().st_size, sha256=digest.hexdigest())


def verify(record):
    if (not isinstance(record, dict) or set(record) != {'path', 'bytes', 'sha256'}
            or not isinstance(record['path'], str)
            or type(record['bytes']) is not int or record['bytes'] < 1
            or not isinstance(record['sha256'], str) or len(record['sha256']) != 64
            or any(c not in '0123456789abcdef' for c in record['sha256'])):
        raise ValueError('Exact file identity required')
    actual = identity(record['path'])
    if actual != record:
        raise ValueError('Changed direct input identity')
    return actual


def prepare(root, *, parent, state, counts, beta, identities, stopat):
    """Write fresh bounds/control only after validating all explicit premises.

    parent is the pinned complete point-result JSON identity; state is the pinned
    state(n,5) binary identity. identities are operator/candidate/source SHA256s.
    Formation-error qualification is inherited from parent, never invented here.
    """
    if (not isinstance(counts, (list, tuple)) or len(counts) != 3
            or any(type(n) is not int or n < 1 for n in counts)
            or counts[2] != max(counts[:2]) or type(stopat) is not int
            or not 1 <= stopat <= counts[0]
            or (stopat != counts[0] and stopat % 32)):
        raise ValueError('Positive native counts and complete-tile coverage required')
    if type(beta) not in (int, float) or not math.isfinite(beta) or beta <= 0:
        raise ValueError('Finite positive native beta required')
    if (not isinstance(identities, (list, tuple)) or len(identities) != 3
            or any(not isinstance(s, str) or len(s) != 64
                   or any(c not in '0123456789abcdef' for c in s) for s in identities)):
        raise ValueError('Operator/candidate/source identities required')
    parent = verify(parent)
    if parent['bytes'] > 65536:
        raise ValueError('Bounded point-result record required')
    result = json.loads(Path(parent['path']).read_text())
    if not isinstance(result, dict):
        raise ValueError('Point-result object required')
    rank = result.get('directions')
    if (type(rank) is not int or not 1 <= rank <= 64
            or result.get('counts') != list(counts[:2])
            or result.get('states') != sum(counts[:2])
            or result.get('full_state_coverage') is not True
            or result.get('complete_global_point_and_error_maxima') is not True):
        raise ValueError('Complete matching point-result premises required')
    points = verify(result.get('points'))
    state = verify(state)
    if points['bytes'] != 8*sum(counts[:2])*rank or state['bytes'] != 8*sum(counts[:2])*5:
        raise ValueError('Different direct binary dimensions')
    blocks = result.get('blocks')
    if not isinstance(blocks, list) or len(blocks) != 2:
        raise ValueError('Both point-result sides required')
    for side, block in enumerate(blocks, 1):
        if not isinstance(block, dict) or block.get('side') != side or block.get('states') != counts[side-1]:
            raise ValueError('Different point-result side context')
        for key in ('point_maxima', 'formation_error_maxima'):
            values = block.get(key)
            if (not isinstance(values, list) or len(values) != rank
                    or any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in values)):
                raise ValueError('Explicit finite point maxima and formation errors required')
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError('Existing fresh run directory required')
    control, bounds = root/'direct-point-input.in', root/'direct-basis-bounds.bin'
    if control.exists() or bounds.exists():
        raise ValueError('Fresh direct input outputs required')
    paths = [state['path'], points['path'], str(bounds)]
    if any(len(p) >= 4096 or '\n' in p or '\r' in p for p in paths):
        raise ValueError('Bounded single-record direct paths required')
    context = dict(protocol=PROTOCOL, parent=parent, state=state, points=points,
                   counts=list(counts), beta=float(beta), identities=list(identities), stopat=stopat)
    fingerprint = hashlib.sha256(json.dumps(context, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    values = [v for key in ('point_maxima', 'formation_error_maxima') for b in blocks for v in b[key]]
    with bounds.open('xb') as stream:
        stream.write(struct.pack('<'+'d'*len(values), *values))
    lines = [PROTOCOL, ' '.join(map(str, [*counts, rank])), repr(float(beta)),
             *identities, fingerprint, *paths, str(stopat)]
    # The control is last. Failures never authorize reuse of a partial directory.
    with control.open('x') as stream:
        stream.write('\n'.join(lines)+'\n')
    return dict(context=context, fingerprint=fingerprint,
                pins=[parent, state, points, identity(bounds), identity(control)],
                material_run_admitted=False, full_space_norm_certified=False)
