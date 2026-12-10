"""Own saved combined H/G/squares benchmark; no kernels, full H/G or inverse adoption."""
import json
import os
from pathlib import Path
import subprocess
import sys

from compact_tile_material import accepted
from cross_projection_combined_readback import check
from temperature_cross_projection_blocked import parents as blocked_parents
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from temperature_z_run import expected_beta

R = Path(__file__).resolve().parent
SOURCES = ('temperature_cross_projection_combined.py', 'cross_projection_combined.f90', 'cross_projection_combined_benchmark.f90',
           'cross_projection_combined_readback.py', 'cross_projection_blocked.f90', 'macos_native_guard_v2.py')


def parents(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m, recorded, pins = accepted(mp, rp, 'projection', 'blocked-projection-readback.json')
    measured = recorded.get('measured', {})
    if (m['counts'] != [66867,67940] or m['rank'] != 58 or m['temperature_kelvin'] != 2
            or recorded.get('independent_persisted_recheck') is not True
            or recorded.get('complete_H') is not False or recorded.get('native_kernels_evaluated') is not False
            or measured.get('independent_coefficients') != 18 or measured.get('all_coefficients_compared') != 58*(66867+67940)
            or recorded['source_ci'] != m['source_ci'] or m['source_ci']['conclusion'] != 'success'):
        raise ValueError('Unaccepted matched blocked benchmark')
    data = blocked_parents(m['parent_manifest'], m['parent_result'])
    if any(m[k] != v for k,v in data.items() if k != 'pins') or any(pins.get(k) != v for k,v in data['pins'].items()):
        raise ValueError('Different matched combined projection context')
    layout_path = Path(m['parent_manifest']); require(pins, (layout_path,))
    layout = json.loads(layout_path.read_text()); resolvent_path = Path(layout['parent_manifest']); require(pins, (resolvent_path,))
    resolvent = json.loads(resolvent_path.read_text()); upath = Path(resolvent['upath']); require(pins, (upath,))
    if upath.parent/'compact-state.bin' != Path(data['statepath']) or upath.stat().st_size != 8*58*sum(data['counts']):
        raise ValueError('Different matched combined U payload')
    for path in (*(R/name for name in SOURCES), Path(sys.executable), Path(sys.executable).resolve()):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting combined projection source')
        pins[str(path)] = item
    return dict(data, upath=str(upath), pins=pins)


def control(m):
    return ('saved-cross-projection-combined-v1\n'+'\n'.join((m['cpath'], m['statepath'], m['upath'], *m['kernels']))+'\n'
            +' '.join(map(str, (*m['counts'], m['rank'], m['stopat'], m['repeats'])))+f"\n{m['beta']:.17g}\n")


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh cross projection root required')
    data = parents(manifest, result); pins = dict(data['pins']); root.mkdir(parents=True)
    m = {k:v for k, v in data.items() if k != 'pins'}
    (root/'combined-projection-control.in').write_text(control(m)); pins[str(root/'combined-projection-control.in')] = identity(root/'combined-projection-control.in')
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
            or (root/'combined-projection-control.in').read_text() != control(m)):
        raise ValueError('Different matched cross projection closure/control')
    return m


def readback(m):
    return check(m['cwd'], m['cpath'], m['upath'], m['statepath'], m['kernels'], m['counts'], m['rank'], m['stopat'], m['beta'], m['repeats'])


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root) or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 90 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')
            or m['counts'] != [66867,67940] or m['rank'] != 58 or m['stopat'] != 64 or m['repeats'] != 8 or m['beta'] != expected_beta(2)):
        raise ValueError('Different cross projection owner/limits')
    if any(p.name not in ('combined-projection-control.in', 'run-manifest.json', 'campaign_launch_watch.json', 'results') for p in root.iterdir()):
        raise ValueError('Fresh cross projection outputs required')
    pins = check_pins(m)
    require(pins, (*(R/name for name in SOURCES), Path(m['cpath']), Path(m['statepath']), Path(m['upath']), *(Path(p) for p in m['kernels']),
                   root/'combined-projection-control.in', Path(m['compiler']), *(Path(p) for p in m['libraries'])))
    if (root/'combined-projection-control.in').read_text() != control(m):raise ValueError('Different cross projection control')
    command = [m['compiler'], '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none', '-J', str(root),
               str(R/'cross_projection_blocked.f90'), str(R/'cross_projection_combined.f90'), str(R/'cross_projection_combined_benchmark.f90'),
               *m['libraries'], '-o', str(root/'cross-projection.x')]
    (root/'projection-build-command.json').write_text(json.dumps(command)+'\n')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    built = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, check=True)
    print(built.stdout, end=''); print(built.stderr, end='', file=sys.stderr)
    done = subprocess.run([str(root/'cross-projection.x')], cwd=root, env=env, capture_output=True, text=True, check=True)
    print(done.stdout, end='', flush=True); print(done.stderr, end='', file=sys.stderr, flush=True)
    if done.stdout.count('SAVED_COMBINED_PROJECTION_COMPLETE; no kernels or inverse adoption') != 1:raise ValueError('Incomplete cross projection console')
    measured = readback(m); check_pins(m)
    if before != mp.read_bytes():raise ValueError('Changed cross projection manifest')
    names = ('cross-projection.x', 'projection-build-command.json', 'separate-h.bin', 'combined-h.bin',
             'separate-g.bin', 'combined-g.bin', 'separate-raw.bin', 'combined-raw.bin', 'combined-timing.txt',
             'cross_projection_blocked.mod', 'cross_projection_combined.mod')
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp), measured=measured,
        outputs={name:identity(root/name) for name in names}, native_kernels_evaluated=False, inverse_adopted=False,
        complete_H=False, complete_G=False, full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
    (root/'combined-projection-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    return report


if __name__ == '__main__':run(Path.cwd())
