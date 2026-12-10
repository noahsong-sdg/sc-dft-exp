"""Own a streamed matched 2 K inverse diagnostic, never a conditioning proof."""
import array
import json
from pathlib import Path
import sys
import time

from compact_defect_state import FILES, actions, compact, write
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from stream_inverse_action import apply
from stream_inverse_matrix import build
from temperature_inverse_inputs import load

R = Path(__file__).resolve().parent
SOURCES = ('temperature_inverse_run.py', 'temperature_inverse_inputs.py',
           'stream_inverse_matrix.py', 'stream_inverse_action.py',
           'compact_defect_state.py', 'macos_native_guard_v2.py')
OUTPUTS = (*FILES, 'inverse-matrix.bin', 'inverse-correction.bin', 'inverse-diagonal.bin',
           'temperature-inverse-readback.json')


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():
        raise ValueError('Fresh temperature inverse directory required')
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    data = load(mp, rp)
    pins = dict(data['pins'])
    for path in (mp, rp, *(R/name for name in SOURCES), Path(sys.executable), Path(sys.executable).resolve()):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:
            raise ValueError('Conflicting temperature inverse source')
        pins[str(path)] = item
    m = dict(cwd=str(root), command=[sys.executable, str(Path(__file__).resolve())],
             source_manifest=str(mp), source_result=str(rp), files=list(pins.values()),
             guard_seconds=180, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'),
             scope=__doc__, temperature_kelvin=2, rank=data['rank'],
             operator_sha256=data['operator_sha256'], action_context_sha256=data['action_context_sha256'])
    check_pins(m)
    root.mkdir(parents=True)
    (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def run(root):
    root = Path(root).absolute()
    mp = root/'run-manifest.json'
    before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root)
            or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['guard_seconds'] != 180 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472):
        raise ValueError('Different temperature inverse owner or resource limits')
    if any((root/name).exists() for name in OUTPUTS):
        raise ValueError('Fresh temperature inverse outputs required')
    pins = check_pins(m)
    require(pins, (Path(m['source_manifest']), Path(m['source_result']), *(R/name for name in SOURCES)))
    began = time.perf_counter()
    data = load(m['source_manifest'], m['source_result'])
    if (any(pins.get(path) != item for path, item in data['pins'].items())
            or m['temperature_kelvin'] != 2 or m['rank'] != data['rank']
            or m['operator_sha256'] != data['operator_sha256']
            or m['action_context_sha256'] != data['action_context_sha256']):
        raise ValueError('Different temperature inverse consumed closure')
    input_s = time.perf_counter()-began
    began = time.perf_counter()
    small = build(data['basis'], data['diagonal'], data['rank'])
    matrix_s = time.perf_counter()-began
    inverse = apply(data['basis'], data['diagonal'], small, [data['residual']])
    correction = inverse.pop('answers')[0]
    vectors = [data[key] for key in ('gap', 'xi', 'dk', 'z', 'diagonal')]
    packed = write(root, data['basis'], vectors, small, data['counts'][:3], data['rank'],
                   data['beta'], data['operator_sha256'], digest(Path(m['source_manifest'])))
    compact_rhs = compact(data['residual'], data['counts'][:3], True)
    observed = actions(root, sum(data['counts'][:2]), data['rank'], [compact_rhs])[0]
    expected = compact(correction, data['counts'][:3], True)
    error = max(abs(a-b) for a, b in zip(observed, expected))
    bound = 1e-30+1e-10*max(abs(x) for values in (observed, expected) for x in values)
    if error > bound:
        raise ValueError('Chosen compact inverse differs from streamed correction')
    for name, values in (('inverse-matrix.bin', small), ('inverse-correction.bin', correction),
                         ('inverse-diagonal.bin', data['diagonal'])):
        with (root/name).open('xb') as stream:
            array.array('d', values).tofile(stream)
    check_pins(m)
    if mp.read_bytes() != before:
        raise ValueError('Changed temperature inverse manifest')
    report = dict(temperature_kelvin=2, rank=data['rank'], beta=data['beta'],
                  operator_sha256=data['operator_sha256'], action_context_sha256=data['action_context_sha256'],
                  input_replay_wall_s=input_s, matrix_wall_s=matrix_s,
                  correction_infinity_ry=max(map(abs, correction)),
                  compact_action_max_error=error, compact_action_bound=bound,
                  compact_state=packed, **inverse,
                  full_space_conditioning_verified=False, terminal_guard_pass=False,
                  inputs_unchanged=True, manifest_sha256=digest(mp),
                  outputs={name:identity(root/name) for name in OUTPUTS if name != 'temperature-inverse-readback.json'})
    (root/'temperature-inverse-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps(report, allow_nan=False), flush=True)
    return report


if __name__ == '__main__':
    run(Path.cwd())
