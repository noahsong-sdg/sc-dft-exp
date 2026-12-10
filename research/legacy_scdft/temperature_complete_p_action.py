"""Check complete2K P on the accepted nonlinear field and its full native image."""
import array
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

from compact_defect_state import compact
from compact_p_field_action import compare
from fetch_public_response_inputs import digest
from inverse_material_run import identity, require
from stream_inverse_action import column
from temperature_candidate_readback import occupation
from temperature_compact_p_complete import analyze as complete_readback
from temperature_inverse_inputs import load
from temperature_residual_readback import checkpoint

R = Path(__file__).resolve().parent
SOURCES = ('temperature_complete_p_action.py', 'compact_p_field_action.py',
           'temperature_candidate_readback.py', 'temperature_inverse_inputs.py',
           'compact_defect_state.py', 'temperature_residual_readback.py', 'stream_inverse_action.py')


def analyze(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m = json.loads(mp.read_text()); recorded = json.loads(rp.read_text()); replayed = complete_readback(mp)
    if (any(recorded.get(k) != v for k, v in replayed.items()) or replayed['complete_P'] is not True
            or replayed['independent_full_P_action_controls_passed'] is not False):
        raise ValueError('Unaccepted complete2K P parent')
    pins = {item['path']:item for item in m['files']}
    def read_bound(path):
        path = Path(path); require(pins, (path,)); return json.loads(path.read_text())
    pilot = read_bound(m['predecessor_manifest']); build = read_bound(pilot['build_manifest'])
    inverse = read_bound(build['inverse_manifest'])
    fullmp, fullrp = Path(inverse['source_manifest']), Path(inverse['source_result'])
    full = read_bound(fullmp); require(pins, (fullrp,))
    data = load(fullmp, fullrp); counts = data['counts'][:3]; rank = data['rank']
    if (m['counts'] != [*counts, rank] or m['temperature_kelvin'] != 2
            or any(pins.get(k) != v for k, v in data['pins'].items())):
        raise ValueError('Different complete P nonlinear-field input closure')
    state_root = Path(inverse['cwd']); qpath = state_root/'compact-q.bin'
    state = state_root/'compact-state.bin'; ppath = Path(m['cwd'])/'compact-p.bin'
    require(pins, (qpath, state))
    if identity(ppath) != replayed['outputs']['compact-p.bin']:raise ValueError('Changed complete P action payload')
    with state.open('rb') as stream:
        for key in ('gap', 'xi', 'dk', 'z', 'diagonal'):
            expected = compact(data[key], counts, False)
            if column(stream, len(expected)).tobytes() != expected.tobytes():
                raise ValueError('Different matched occupation/derivative state')
        if stream.read(1):raise ValueError('Trailing matched occupation/derivative state')
    field = compact(array.array('d', (occupation(x, gap, data['beta']) for x, gap in zip(data['xi'], data['gap']))), counts, False)
    checkpoint_root = Path(full['cwd'])/f"full/checkpoint-{counts[0]:06d}"
    saved = checkpoint(checkpoint_root, data['action_context_sha256'], data['counts'], counts[0])
    image = compact(array.array('d', (-value/(1+z) for value, z in zip(saved, data['z']))), counts, False)
    diagonal = compact(data['diagonal'], counts, False)
    paths = (mp, rp, fullmp, fullrp, qpath, state, ppath,
             checkpoint_root/'linear-image-checkpoint.bin', checkpoint_root/'linear-image-checkpoint.meta',
             *(R/name for name in SOURCES))
    before = {str(p):identity(p) for p in paths}
    measured = compare(qpath, ppath, diagonal, field, image, rank)
    if any(identity(path) != item for path, item in before.items()):raise ValueError('Changed P field-action input')
    return dict(accepted_complete_P_manifest_sha256=digest(mp), accepted_complete_P_result_sha256=digest(rp),
                complete_P=True, independent_full_P_action_controls_passed=True, inputs_unchanged=True,
                temperature_kelvin=2, rank=rank, active_states=sum(counts[:2]), checked_input_fields=1,
                held_out_direction_claimed=False,
                operator_sha256=data['operator_sha256'], action_context_sha256=data['action_context_sha256'],
                bindings=before, field_sha256=hashlib.sha256(field.tobytes()).hexdigest(),
                normalized_native_image_sha256=hashlib.sha256(image.tobytes()).hexdigest(), **measured)


if __name__ == '__main__':
    began = time.perf_counter(); result = analyze(*sys.argv[1:3])
    result['postprocessing_cost'] = dict(wall_s=time.perf_counter()-began,
        process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        excluded_from_guarded_native_total=True)
    with Path(sys.argv[3]).open('x') as stream:json.dump(result, stream, indent=2, allow_nan=False); stream.write('\n')
    print(json.dumps({k:result[k] for k in ('controls', 'max_absolute_error', 'max_error_over_bound',
        'checked_input_fields', 'postprocessing_cost')}))
