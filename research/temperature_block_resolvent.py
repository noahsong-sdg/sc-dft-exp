"""Own saved matched block-correction feasibility, not a new adopted inverse."""
import array
import json
import os
from pathlib import Path
import subprocess
import sys

from block_resolvent_readback import check
from compact_defect_state import compact
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from stream_inverse_action import column
from temperature_block_spectrum import replay_inputs

R = Path(__file__).resolve().parent
SOURCES = ('temperature_block_resolvent.py', 'block_resolvent.f90', 'block_resolvent_readback.py',
           'temperature_block_spectrum.py', 'macos_native_guard_v2.py')


def parents(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m, recorded, pins = accepted(mp, rp, 'spectrum', 'block-spectrum-readback.json')
    if (m['counts'] != [66867, 67940] or m['rank'] != 58 or m['temperature_kelvin'] != 2
            or recorded.get('independent_persisted_recheck') is not True
            or recorded['native_kernels_evaluated'] is not False
            or recorded['source_ci'] != m['source_ci'] or m['source_ci']['conclusion'] != 'success'):
        raise ValueError('Unaccepted matched block spectrum parent')
    replayed = replay_inputs(mp)
    if replayed != m:raise ValueError('Different matched block spectrum replay')
    source = Path(m['cwd']); correction = Path(m['upath']).parent/'inverse-correction.bin'
    require(pins, (Path(m['upath']), Path(m['cpath']), source/'diagonal.bin', correction,
                   Path(m['compiler']), *(Path(p) for p in m['libraries'])))
    maximum = max(m['counts'])
    with correction.open('rb') as stream:rhs = compact(column(stream, 2*maximum), [*m['counts'], maximum], True)
    if correction.stat().st_size != 16*maximum:raise ValueError('Stale padded preconditioned residual')
    for path in (*(R/name for name in SOURCES), Path(sys.executable), Path(sys.executable).resolve()):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting block resolvent source')
        pins[str(path)] = item
    return dict(upath=m['upath'], cpath=m['cpath'], diagonal_path=str(source/'diagonal.bin'),
                counts=m['counts'], rank=m['rank'], compiler=m['compiler'], libraries=m['libraries'], rhs=rhs, pins=pins)


def control(m, root):
    return 'saved-block-resolvent-v1\n'+'\n'.join((m['upath'], m['cpath'], m['diagonal_path'], str(root/'base-residual.bin')))+'\n'+' '.join(map(str, (*m['counts'], m['rank'])))+'\n'


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh matched block resolvent root required')
    data = parents(manifest, result); pins = dict(data['pins']); root.mkdir(parents=True)
    with (root/'base-residual.bin').open('wb') as stream:data['rhs'].tofile(stream)
    m = {k:v for k, v in data.items() if k not in ('rhs', 'pins')}
    (root/'block-resolvent-control.in').write_text(control(m, root))
    for name in ('base-residual.bin', 'block-resolvent-control.in'):pins[str(root/name)] = identity(root/name)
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
            or any(m[k] != data[k] for k in ('upath', 'cpath', 'diagonal_path', 'counts', 'rank', 'compiler', 'libraries'))
            or (root/'base-residual.bin').read_bytes() != data['rhs'].tobytes()
            or (root/'block-resolvent-control.in').read_text() != control(m, root)):
        raise ValueError('Different matched block resolvent closure/RHS/control')
    return m


def readback(m, full_matrix=True):
    n = sum(m['counts']); root = Path(m['cwd'])
    with Path(m['diagonal_path']).open('rb') as stream:d = column(stream, n)
    with (root/'base-residual.bin').open('rb') as stream:rhs = column(stream, n)
    return check(root, m['upath'], m['cpath'], d, rhs, m['counts'], m['rank'], full_matrix)


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root) or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 90 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different matched block resolvent owner/limits')
    if any(p.name not in ('base-residual.bin', 'block-resolvent-control.in', 'run-manifest.json', 'campaign_launch_watch.json', 'results')
           and p.parent == root for p in root.iterdir()):raise ValueError('Fresh block resolvent outputs required')
    pins = check_pins(m)
    require(pins, (*(R/name for name in SOURCES), Path(m['upath']), Path(m['cpath']), Path(m['diagonal_path']),
                   root/'base-residual.bin', root/'block-resolvent-control.in', Path(m['compiler']), *(Path(p) for p in m['libraries'])))
    if (root/'block-resolvent-control.in').read_text() != control(m, root):raise ValueError('Different block resolvent control')
    command = [m['compiler'], '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
               str(R/'block_resolvent.f90'), *m['libraries'], '-o', str(root/'block-resolvent.x')]
    (root/'block-build-command.json').write_text(json.dumps(command)+'\n')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    built = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, check=True)
    print(built.stdout, end=''); print(built.stderr, end='', file=sys.stderr)
    done = subprocess.run([str(root/'block-resolvent.x')], cwd=root, env=env, capture_output=True, text=True, check=True)
    print(done.stdout, end='', flush=True); print(done.stderr, end='', file=sys.stderr, flush=True)
    if done.stdout.count('SAVED_BLOCK_RESOLVENT_COMPLETE; no kernels or inverse adoption') != 1:
        raise ValueError('Incomplete block resolvent console')
    # Guarded checks sample M; terminal acceptance must replay EVERY M entry.
    measured = readback(m, False); check_pins(m)
    if before != mp.read_bytes():raise ValueError('Changed block resolvent manifest')
    names = ['block-resolvent.x', 'block-build-command.json']
    names.extend(p.name for p in root.iterdir() if p.name.startswith(('block-1-', 'block-2-')) or p.name == 'corrected-residual.bin')
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp), measured=measured,
        outputs={name:identity(root/name) for name in names}, native_kernels_evaluated=False, inverse_adopted=False,
        full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
    (root/'block-resolvent-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    return report


if __name__ == '__main__':run(Path.cwd())
