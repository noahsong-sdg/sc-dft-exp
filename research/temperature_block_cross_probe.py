"""Bind two cross-block probes to accepted saved full-field and resolvent evidence."""
import array
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

from block_cross_probe import probes
from compact_defect_state import compact
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from stream_inverse_action import column
from temperature_candidate_readback import occupation
from temperature_residual_readback import checkpoint
from temperature_z_run import expected_beta

R = Path(__file__).resolve().parent


def analyze(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m, recorded, pins = accepted(mp, rp, 'resolvent', 'block-resolvent-readback.json')
    full = recorded.get('independent_full_matrix_recheck', {})
    if (m['counts'] != [66867, 67940] or m['rank'] != 58 or m['temperature_kelvin'] != 2
            or recorded.get('independent_persisted_recheck') is not True
            or full.get('full_matrix_replayed') is not True or full.get('all_blocks_invertible') is not True
            or len(full.get('blocks', [])) != 2 or any(b['matrix_entries_checked'] != 58**2 for b in full['blocks'])
            or recorded.get('inverse_adopted') is not False):
        raise ValueError('Unaccepted complete matched block resolvent')
    action_path = R/'temperature_complete_P_action001_result.json'
    state = Path(m['upath']).parent/'compact-state.bin'
    fullmp = R/'temperature_occupation_validation002_manifest.json'
    require(pins, (action_path, state, fullmp, Path(m['diagonal_path'])))
    action = json.loads(action_path.read_text()); fm = json.loads(fullmp.read_text())
    if (action.get('independent_full_P_action_controls_passed') is not True
            or action['checked_input_fields'] != 1 or action['temperature_kelvin'] != 2
            or action['rank'] != 58 or action['active_states'] != sum(m['counts'])
            or action['action_context_sha256'] != fm['context_sha256']):
        raise ValueError('Unaccepted independent measured full-field action')
    n = sum(m['counts']); counts = [*m['counts'], max(m['counts'])]
    if state.stat().st_size != 40*n:raise ValueError('Stale cross-probe state')
    with state.open('rb') as stream:gap, xi, dk, z, d = [column(stream, n) for _ in range(5)]
    with Path(m['diagonal_path']).open('rb') as stream:
        if column(stream, n).tobytes() != d.tobytes() or stream.read(1):raise ValueError('Different matched cross-probe derivative')
    beta = expected_beta(2)
    field = array.array('d', (occupation(x, g, beta) for x, g in zip(xi, gap)))
    source = Path(fm['cwd'])/'full/checkpoint-066867'
    require(pins, (source/'linear-image-checkpoint.bin', source/'linear-image-checkpoint.meta'))
    saved = compact(checkpoint(source, fm['context_sha256'], [*counts, 100], counts[0]), counts, True)
    if any(1+x <= 0 for x in z):raise ValueError('Invalid matched field-image normalization')
    image = array.array('d', (-v/(1+renorm) for v, renorm in zip(saved, z)))
    if (hashlib.sha256(field.tobytes()).hexdigest() != action['field_sha256']
            or hashlib.sha256(image.tobytes()).hexdigest() != action['normalized_native_image_sha256']):
        raise ValueError('Different independently measured cross-probe field/image')
    root = Path(m['cwd'])
    require(pins, (Path(m['upath']), Path(m['cpath']), *(root/f'block-{side}-inverse.bin' for side in (1, 2))))
    result = probes(root, m['upath'], m['cpath'], d, field, image, m['counts'], m['rank'])
    check_pins({'files':list(pins.values())})
    paths = (mp, rp, action_path, state, fullmp, source/'linear-image-checkpoint.bin', source/'linear-image-checkpoint.meta',
             R/'temperature_block_cross_probe.py', R/'block_cross_probe.py', R/'test_block_cross_probe.py', Path(sys.executable))
    return dict(accepted_resolvent_manifest_sha256=digest(mp), accepted_resolvent_result_sha256=digest(rp),
        bindings={str(p):identity(p) for p in paths}, temperature_kelvin=2, rank=58, active_states=n,
        independently_measured_input_fields=1, operator_action_context_sha256=fm['context_sha256'],
        field_sha256=action['field_sha256'], normalized_native_image_sha256=action['normalized_native_image_sha256'], **result)


if __name__ == '__main__':
    began = time.perf_counter(); result = analyze(*sys.argv[1:3])
    result['postprocessing_cost'] = dict(wall_s=time.perf_counter()-began,
        process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        excluded_from_guarded_native_total=True)
    with Path(sys.argv[3]).open('x') as stream:json.dump(result, stream, indent=2, allow_nan=False); stream.write('\n')
    print(json.dumps(dict(probes=result['probes'], cost=result['postprocessing_cost'])), flush=True)
