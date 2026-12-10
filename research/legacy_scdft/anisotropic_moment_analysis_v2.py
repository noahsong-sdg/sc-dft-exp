"""Versioned anisotropic cache replay with an explicit native receipt label.

The original reader remains immutable. Its numerical execution path and strict
mapping/controls are retained; shared pure functions come from that version.
"""
import argparse
import array
from collections import defaultdict
import json
from pathlib import Path
import re
import sys

from anisotropic_moment_analysis import (FIELDS, digest, moment_controls,
    assignment_readback, reduced_readback, read_pair, check_constant_controls,
    read_rotations, native_arrays, cell_orbits, read_assignment, coefficients,
    contract, stiffness)


def analyze(directory, candidate, prepare, manifest_path, receipt_label='response'):
    if receipt_label not in ('moment', 'response'):
        raise ValueError('Explicit moment or response receipt label required')
    root, candidate, prepare = map(Path, (directory, candidate, prepare))
    manifest = json.loads(Path(manifest_path).read_text())
    for entry in manifest['files']:
        path = Path(entry['path'])
        if path.stat().st_size != entry['bytes'] or digest(path) != entry['sha256']:
            raise ValueError('Changed prospective cache input: '+str(path))
    executables = [Path(e['path']) for e in manifest['files'] if Path(e['path']).name == 'velocity-moment-probe.x']
    if executables != [root.absolute()/'velocity-moment-probe.x']:
        raise ValueError('Prospective cache executable belongs to another directory')
    receipt = json.loads((root/'results'/receipt_label/'receipt.json').read_text())
    if (receipt.get('status') != 'PASS' or receipt.get('exit') != 0 or receipt.get('error') is not None
            or receipt['cwd'] != str(root.absolute())
            or receipt['command'] != [str(root.absolute()/'velocity-moment-probe.x'), '-in', str(root.absolute()/'native.in')]):
        raise ValueError('Missing or stale terminal cache receipt')
    controls = moment_controls(root/'velocity-moments.txt')
    mapping = assignment_readback(root, prepare)
    if not mapping['mapping_compatible']:
        raise ValueError('Candidate/response assignment is incompatible')
    checked = reduced_readback(candidate, prepare)
    dims, physical, raw, averaged = read_pair(root)
    constant_error = check_constant_controls(dims, physical, averaged, controls)
    size, rotations = read_rotations(root/'response-symmetry.txt')
    log = root/'results'/receipt_label/'console.log'
    selected = list(map(int, re.findall(r'Number of symmetries conserving q_FFLO\s*:\s*(\d+)', log.read_text())))
    if not selected or any(count != len(rotations) for count in selected):
        raise ValueError('Native cache did not use the exported full rotation group')
    counts, state = native_arrays(prepare)
    nx, first, last, cells, _ = dims
    bands = last-first+1
    if (cells != size**3 or nx != counts[3] or cells != counts[4]
            or physical[:2] != [mapping['qnorm'], mapping['volume']]
            or first < mapping['dimensions'][5] or last > mapping['dimensions'][6]
            or list(raw['xi0']) != list(state['xi0'])):
        raise ValueError('Incompatible cache/candidate geometry')
    orbits = [cell_orbits(size, rotations, side) for side in (0, 1)]
    gap = array.array('d')
    gap.frombytes((candidate/'reduced-gap.bin').read_bytes())
    groups = defaultdict(list)
    for side, count in enumerate(counts[:2]):
        start = side*counts[2]
        for i in range(start, start+count):
            groups[side, state['kindx'][i], state['bindx'][i]].append(i)
    thermal = {}
    omitted = [0, 0]
    single_states = [[], []]
    _, _, assigned, _, _ = read_assignment(root)
    tolerance = 64*sys.float_info.epsilon
    for (side, cell, band), indices in groups.items():
        offset = nx*((band-first)+bands*(cell-1+cells*side)) if first <= band <= last else None
        labels = ([ix for ix in range(nx) if averaged['dos'][offset+ix] > 1e-12]
                  if offset is not None else [])
        # store_d3k resolves a cell/band only when at least TWO nodes survive.
        if len(labels) < 2:
            if len(indices) != 1:
                raise ValueError('Native single-state branch count differs')
            i = indices[0]
            omitted[side] += 1
            single_states[side].append((assigned['xi'][i], gap[i], assigned['dk'][i],
                assigned['dxq'][i]/physical[0], assigned['d2xq'][i]/physical[0]**2))
            continue
        by_energy = {state['xi'][i]: i for i in indices}
        if len(by_energy) != len(indices) or set(by_energy) != {raw['xi0'][ix] for ix in labels}:
            raise ValueError('Resolved candidate energy labels differ from cache support')
        for ix in labels:
            i = by_energy[raw['xi0'][ix]]
            weight = averaged['dos'][offset+ix]*raw['dx0'][ix]
            if abs(weight-state['dk'][i]) > tolerance*max(abs(weight), abs(state['dk'][i])):
                raise ValueError('Resolved candidate quadrature weight differs from cache')
            thermal[offset+ix] = coefficients(state['xi'][i], gap[i], checked['beta'])
    expected_support = sum(count for offset in range(0, len(averaged['dos']), nx)
        if (count := sum(d > 1e-12 for d in averaged['dos'][offset:offset+nx])) >= 2)
    if len(thermal) != expected_support:
        raise ValueError('Candidate does not cover all retained cache support')
    result = contract(dims, physical, raw, averaged, thermal, orbits)
    for side, row in enumerate(result['grids']):
        single = stiffness(single_states[side], checked['beta'], physical[1])
        row['unchanged_single_state_branch_response'] = single
        row['combined_raw_second'] = row['raw_second']+single
        row['combined_averaged_second'] = row['averaged_second']+single
        row['combined_averaged_mean_squared'] = row['averaged_mean_squared']+single
        denominator = abs(row['combined_raw_second'])
        row['averaging_bound_over_combined_response'] = row['averaging_absolute_bound']/denominator if denominator else None
    paths = [root/f'cell-moments-{phase}.{suffix}' for phase in ('raw', 'averaged') for suffix in ('txt', 'bin')]
    paths += [Path(manifest_path), root/'results'/receipt_label/'receipt.json', log, root/'response-symmetry.txt', root/'velocity-moments.txt', candidate/'reduced-gap.bin']
    result.update(scope=__doc__, dimensions=dims, qnorm=physical[0], volume=physical[1],
                  beta=checked['beta'], omitted_native_states=omitted,
                  cached_constant_control_max_absolute_error=constant_error,
                  constant_gap_native_controls=controls, assignment=mapping,
                  reduced_readback=checked, sha256={str(p): digest(p) for p in paths},
                  bound_scope='Change of moments on native resolved support; native single-state contribution held identical in combined totals; discarded DOS support not reconstructed',
                  terminal_receipt=receipt,
                  bound_is_formal_interval_certificate=False,
                  roundoff_scope='Triangle bound on computed coefficients with measured cache replay error and 64eps contraction allowance; not interval-certified transcendental functions',
                  gap_modified=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('directory', 'candidate', 'prepare', 'manifest_path'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--receipt-label', choices=('moment', 'response'), default='response')
    print(json.dumps(analyze(**vars(parser.parse_args())), indent=2, allow_nan=False))
