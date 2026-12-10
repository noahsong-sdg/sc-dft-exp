"""Own saved matched 2 K same-side block singular diagnostics, without kernels."""
import array
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys

from block_factor_readback import check
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from stream_inverse_action import column
from temperature_compact_defect import analyze as defect_readback

R = Path(__file__).resolve().parent
SOURCES = ('temperature_block_spectrum.py', 'block_factor_spectrum.f90', 'block_factor_readback.py',
           'temperature_compact_defect.py', 'macos_native_guard_v2.py')
MODES = ('unit', 'gap_thermal', 'quadrature_derivative')
PAYLOADS = tuple(f'block-{side}-{field}.bin' for side in (1, 2) for field in
                 ('factor-singular', 'factor-vt', 'singular', 'input', 'image'))


def scalings(state, beta):
    gap, xi, dk, z, d = state
    if (not math.isfinite(beta) or beta <= 0 or not gap or any(len(a) != len(gap) for a in state)
            or any(not math.isfinite(x) for a in state for x in a) or any(x <= -1 for x in z)):
        raise ValueError('Invalid block scaling state')
    w = [k/2*(beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)) for k, x in zip(dk, xi)]
    measure = [(1+v)*weight*derivative for v, weight, derivative in zip(z, w, d)]
    if any(not math.isfinite(x) or x <= 0 for x in measure):
        raise ValueError('Quadrature-derivative scaling requires positive measure at every active state')
    result = dict(unit=[1.]*len(gap), gap_thermal=[math.hypot(g, 2/beta) for g in gap],
                  quadrature_derivative=[1/math.sqrt(x) for x in measure])
    if any(not math.isfinite(x) or x <= 0 for h in result.values() for x in h):
        raise ValueError('Nonfinite block scaling')
    return result


def parents(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute(); m = json.loads(mp.read_text())
    checked = defect_readback(mp); recorded = json.loads(rp.read_text()); pins = check_pins(m)
    if (any(recorded.get(k) != v for k, v in checked.items()) or checked['temperature_kelvin'] != 2
            or m['counts'] != [66867, 67940, 67940, 58] or checked['independent_coefficient_controls'] != 348):
        raise ValueError('Unaccepted matched 2 K block spectrum parent')
    root = Path(m['cwd']); compact = Path((root/'compact-defect-control.in').read_text().splitlines()[1])
    n = sum(m['counts'][:2]); require(pins, (compact/'compact-state.bin', compact/'compact-state.meta', compact/'compact-u.bin', Path(m['build_manifest'])))
    with (compact/'compact-state.bin').open('rb') as stream:state = [column(stream, n) for _ in range(5)]
    beta = float((compact/'compact-state.meta').read_text().splitlines()[2]); h = scalings(state, beta)
    bm = json.loads(Path(m['build_manifest']).read_text()); qe = Path(bm['qe_root'])
    require(pins, (qe/'make.inc',))
    compiler = re.findall(r'^MPIF90\s*=\s*(/\S+)\s*$', (qe/'make.inc').read_text(), re.MULTILINE)
    if len(compiler) != 1:raise ValueError('Pinned absolute block spectrum compiler required')
    compiler = Path(compiler[0]); libraries = [qe.parent/'lapack-build/lib'/name for name in ('liblapack.a', 'libblas.a')]
    require(pins, (compiler, compiler.resolve(), *libraries))
    for name, item in checked['outputs'].items():
        if identity(root/name) != item:raise ValueError('Changed block spectrum parent output')
        pins[item['path']] = item
    paths = (mp, rp, root/'run-manifest.json', root/'results/material/receipt.json',
             root/'results/material/console.log', root/'campaign_launch_watch.json',
             *(R/name for name in SOURCES), Path(sys.executable), Path(sys.executable).resolve())
    for path in paths:
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting block spectrum input')
        pins[str(path)] = item
    return dict(upath=str(compact/'compact-u.bin'), cpath=str(root/'compact-c.bin'), diagonal=state[4],
                scalings=h, counts=m['counts'][:2], rank=m['counts'][3], compiler=str(compiler),
                libraries=list(map(str, libraries)), pins=pins)


def control(m, root, mode):
    paths = (m['upath'], m['cpath'], str(root/'diagonal.bin'), str(root/mode/'scaling.bin'))
    return 'saved-block-factor-spectrum-v1\n'+'\n'.join(paths)+'\n'+' '.join(map(str, (*m['counts'], m['rank'])))+'\n'


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh matched block spectrum root required')
    data = parents(manifest, result); pins = dict(data['pins']); root.mkdir(parents=True)
    for path, values in [(root/'diagonal.bin', data['diagonal']),
                         *((root/mode/'scaling.bin', data['scalings'][mode]) for mode in MODES)]:
        path.parent.mkdir(exist_ok=True)
        with path.open('wb') as stream:array.array('d', values).tofile(stream)
        pins[str(path)] = identity(path)
    m = {k:v for k, v in data.items() if k not in ('diagonal', 'scalings', 'pins')}
    for mode in MODES:
        path = root/mode/'block-factor-control.in'; path.write_text(control(m, root, mode)); pins[str(path)] = identity(path)
    m.update(cwd=str(root), command=[sys.executable, str(Path(__file__).resolve())], files=list(pins.values()),
             parent_manifest=str(Path(manifest).absolute()), parent_result=str(Path(result).absolute()),
             modes=list(MODES), temperature_kelvin=2, guard_seconds=90, launch_normal_seconds=120,
             group_rss_cap_bytes=3221225472, guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m); (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def replay_inputs(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd'])
    data = parents(m['parent_manifest'], m['parent_result']); pins = check_pins(m)
    if (mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or any(pins.get(k) != v for k, v in data['pins'].items())
            or any(m[k] != data[k] for k in ('upath', 'cpath', 'counts', 'rank', 'compiler', 'libraries'))):
        raise ValueError('Different matched block spectrum parent closure')
    if (root/'diagonal.bin').read_bytes() != array.array('d', data['diagonal']).tobytes():
        raise ValueError('Different matched block derivative')
    for mode in MODES:
        if ((root/mode/'scaling.bin').read_bytes() != array.array('d', data['scalings'][mode]).tobytes()
                or (root/mode/'block-factor-control.in').read_text() != control(m, root, mode)):
            raise ValueError('Different matched block scaling/control')
    return m


def readback(m):
    root = Path(m['cwd']); n = sum(m['counts'])
    with (root/'diagonal.bin').open('rb') as stream:d = column(stream, n)
    measured = {}
    for mode in MODES:
        with (root/mode/'scaling.bin').open('rb') as stream:h = column(stream, n)
        measured[mode] = check(root/mode, m['upath'], m['cpath'], d, h, m['counts'], m['rank'])
    return measured


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root) or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['modes'] != list(MODES) or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 90
            or m['launch_normal_seconds'] != 120 or m['group_rss_cap_bytes'] != 3221225472
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different matched block spectrum owner/limits')
    if any(p.name in ('block-spectrum.x', 'block-build-command.json', 'block-spectrum-readback.json') or p.name in PAYLOADS
           for p in root.rglob('*')):raise ValueError('Fresh block spectrum outputs required')
    pins = check_pins(m)
    require(pins, (*(R/name for name in SOURCES), Path(m['compiler']), *(Path(p) for p in m['libraries']),
                   Path(m['upath']), Path(m['cpath']), root/'diagonal.bin',
                   *(root/mode/name for mode in MODES for name in ('scaling.bin', 'block-factor-control.in'))))
    for mode in MODES:
        if (root/mode/'block-factor-control.in').read_text() != control(m, root, mode):raise ValueError('Different block spectrum control')
    command = [m['compiler'], '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
               str(R/'block_factor_spectrum.f90'), *m['libraries'], '-o', str(root/'block-spectrum.x')]
    (root/'block-build-command.json').write_text(json.dumps(command)+'\n')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    built = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, check=True)
    print(built.stdout, end=''); print(built.stderr, end='', file=sys.stderr)
    for mode in MODES:
        done = subprocess.run([str(root/'block-spectrum.x')], cwd=root/mode, env=env, capture_output=True, text=True, check=True)
        print(mode, done.stdout, end='', flush=True); print(done.stderr, end='', file=sys.stderr, flush=True)
        if done.stdout.count('SAVED_BLOCK_FACTOR_SPECTRUM_PASS; no kernels or full-space certificate') != 1:
            raise ValueError('Incomplete saved block spectrum console')
    measured = readback(m); check_pins(m)
    if mp.read_bytes() != before:raise ValueError('Changed matched block spectrum manifest')
    names = ('block-spectrum.x', 'block-build-command.json', *(f'{mode}/{name}' for mode in MODES for name in PAYLOADS))
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp),
        measured=measured, outputs={name:identity(root/name) for name in names},
        native_kernels_evaluated=False, full_space_norm_measured=False, outward_certified=False,
        conditioned_gap_error_bounded=False, physical_response_verified=False)
    (root/'block-spectrum-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    return report


if __name__ == '__main__':run(Path.cwd())
