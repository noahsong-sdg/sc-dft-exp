"""Own saved real-tile C D A layout benchmark; not complete H or a new inverse."""
import json
import os
from pathlib import Path
import subprocess
import sys

from compact_tile_material import accepted
from cross_projection_readback import check
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from stream_inverse_action import column
from temperature_z_run import expected_beta

R = Path(__file__).resolve().parent
SOURCES = ('temperature_cross_projection.py', 'cross_projection_core.f90', 'cross_projection_benchmark.f90',
           'cross_projection_readback.py', 'streamed_defect_core.f90', 'macos_native_guard_v2.py')


def parents(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m, recorded, pins = accepted(mp, rp, 'resolvent', 'block-resolvent-readback.json')
    full = recorded.get('independent_full_matrix_recheck', {})
    if (m['counts'] != [66867, 67940] or m['rank'] != 58 or m['temperature_kelvin'] != 2
            or recorded.get('independent_persisted_recheck') is not True
            or full.get('full_matrix_replayed') is not True or full.get('all_blocks_invertible') is not True
            or len(full.get('blocks', [])) != 2 or any(b['matrix_entries_checked'] != 58**2 for b in full['blocks'])):
        raise ValueError('Unaccepted complete matched block resolvent')
    spectrum_path = Path(m['parent_manifest']); require(pins, (spectrum_path,))
    spectrum = json.loads(spectrum_path.read_text()); defect_path = Path(spectrum['parent_manifest'])
    pilot_path = R/'temperature_compact_P_pilot001_manifest.json'; require(pins, (defect_path, pilot_path))
    defect, pilot = (json.loads(p.read_text()) for p in (defect_path, pilot_path))
    if (Path(defect['cwd'])/'compact-c.bin' != Path(m['cpath']) or defect['fingerprint'] != pilot['fingerprint']
            or pilot['counts'] != [*m['counts'], max(m['counts']), 58] or pilot['temperature_kelvin'] != 2
            or pilot['beta'] != expected_beta(2)):
        raise ValueError('Different saved kernel/operator context')
    state = Path(m['upath']).parent/'compact-state.bin'
    kernels = [Path(pilot['cwd'])/f'compact-kernel-{i}.bin' for i in (1, 2)]
    require(pins, (state, Path(m['cpath']), Path(m['diagonal_path']), *kernels, Path(m['compiler']), *(Path(p) for p in m['libraries'])))
    n = sum(m['counts'])
    with state.open('rb') as stream:stream.seek(32*n); d = column(stream, n)
    if state.stat().st_size != 40*n or d.tobytes() != Path(m['diagonal_path']).read_bytes():raise ValueError('Different matched projection derivative')
    for path in (*(R/name for name in SOURCES), Path(sys.executable), Path(sys.executable).resolve()):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting cross projection source')
        pins[str(path)] = item
    return dict(cpath=m['cpath'], statepath=str(state), kernels=list(map(str, kernels)), counts=m['counts'], rank=58,
                stopat=64, repeats=8, beta=expected_beta(2), compiler=m['compiler'], libraries=m['libraries'], pins=pins)


def control(m):
    return ('saved-cross-projection-layout-v1\n'+'\n'.join((m['cpath'], m['statepath'], *m['kernels']))+'\n'
            +' '.join(map(str, (*m['counts'], m['rank'], m['stopat'], m['repeats'])))+f"\n{m['beta']:.17g}\n")


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh cross projection root required')
    data = parents(manifest, result); pins = dict(data['pins']); root.mkdir(parents=True)
    m = {k:v for k, v in data.items() if k != 'pins'}
    (root/'cross-projection-control.in').write_text(control(m)); pins[str(root/'cross-projection-control.in')] = identity(root/'cross-projection-control.in')
    m.update(cwd=str(root), command=[sys.executable, str(Path(__file__).resolve())], files=list(pins.values()),
        parent_manifest=str(Path(manifest).absolute()), parent_result=str(Path(result).absolute()), temperature_kelvin=2,
        guard_seconds=90, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m); (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def replay(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd'])
    data = parents(m['parent_manifest'], m['parent_result']); pins = check_pins(m)
    if (mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or any(pins.get(k) != v for k, v in data['pins'].items())
            or any(m[k] != data[k] for k in data if k != 'pins')
            or (root/'cross-projection-control.in').read_text() != control(m)):
        raise ValueError('Different matched cross projection closure/control')
    return m


def readback(m):
    return check(m['cwd'], m['cpath'], m['statepath'], m['kernels'], m['counts'], m['rank'], m['stopat'], m['beta'], m['repeats'])


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root) or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 90 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')
            or m['counts'] != [66867,67940] or m['rank'] != 58 or m['stopat'] != 64 or m['repeats'] != 8 or m['beta'] != expected_beta(2)):
        raise ValueError('Different cross projection owner/limits')
    if any(p.name not in ('cross-projection-control.in', 'run-manifest.json', 'campaign_launch_watch.json', 'results') for p in root.iterdir()):
        raise ValueError('Fresh cross projection outputs required')
    pins = check_pins(m)
    require(pins, (*(R/name for name in SOURCES), Path(m['cpath']), Path(m['statepath']), *(Path(p) for p in m['kernels']),
                   root/'cross-projection-control.in', Path(m['compiler']), *(Path(p) for p in m['libraries'])))
    if (root/'cross-projection-control.in').read_text() != control(m):raise ValueError('Different cross projection control')
    command = [m['compiler'], '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none', '-J', str(root),
               str(R/'streamed_defect_core.f90'), str(R/'cross_projection_core.f90'), str(R/'cross_projection_benchmark.f90'),
               *m['libraries'], '-o', str(root/'cross-projection.x')]
    (root/'projection-build-command.json').write_text(json.dumps(command)+'\n')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    built = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, check=True)
    print(built.stdout, end=''); print(built.stderr, end='', file=sys.stderr)
    done = subprocess.run([str(root/'cross-projection.x')], cwd=root, env=env, capture_output=True, text=True, check=True)
    print(done.stdout, end='', flush=True); print(done.stderr, end='', file=sys.stderr, flush=True)
    if done.stdout.count('SAVED_CROSS_PROJECTION_COMPLETE; no kernels or inverse adoption') != 1:raise ValueError('Incomplete cross projection console')
    measured = readback(m); check_pins(m)
    if before != mp.read_bytes():raise ValueError('Changed cross projection manifest')
    names = ('cross-projection.x', 'projection-build-command.json', 'reference-projection.bin', 'transposed-projection.bin',
             'projection-timing.txt', 'streamed_defect_core.mod', 'cross_projection_core.mod')
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp), measured=measured,
        outputs={name:identity(root/name) for name in names}, native_kernels_evaluated=False, inverse_adopted=False,
        complete_H=False, full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
    (root/'cross-projection-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    return report


if __name__ == '__main__':run(Path.cwd())
