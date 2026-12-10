"""Own original saved-U Gram calculation; no kernels, Gram inverse or physical response."""
import json
import os
from pathlib import Path
import subprocess
import sys

from compact_tile_material import accepted
from saved_u_gram_readback import check
from temperature_cross_projection_combined import parents as combined_parents
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require

R = Path(__file__).resolve().parent
SOURCES = ('temperature_u_gram.py','saved_u_gram.f90','saved_u_gram_readback.py',
           'gram_dot_enclosure.py','block_frobenius_enclosure.py','macos_native_guard_v2.py')


def parents(manifest,result):
    mp,rp=Path(manifest).absolute(),Path(result).absolute()
    m,recorded,pins=accepted(mp,rp,'projection','combined-projection-readback.json')
    if (m['counts']!=[66867,67940] or m['rank']!=58 or recorded.get('independent_persisted_recheck') is not True
            or recorded.get('source_ci')!=m.get('source_ci') or m.get('source_ci',{}).get('conclusion')!='success'
            or recorded.get('native_kernels_evaluated') is not False):
        raise ValueError('Unaccepted original-U Gram parent')
    data=combined_parents(m['parent_manifest'],m['parent_result'])
    if any(m[k]!=v for k,v in data.items() if k!='pins') or any(pins.get(k)!=v for k,v in data['pins'].items()):
        raise ValueError('Different original-U Gram context')
    for path in (*(R/name for name in SOURCES),Path(sys.executable),Path(sys.executable).resolve()):
        item=identity(path)
        if str(path) in pins and pins[str(path)]!=item:raise ValueError('Conflicting Gram source')
        pins[str(path)]=item
    return dict(upath=m['upath'],counts=m['counts'],rank=58,compiler=m['compiler'],pins=pins)


def control(m):
    return f"original-u-gram-v1\n{m['upath']}\n"+' '.join(map(str,(*m['counts'],m['rank'])))+'\n'


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh original Gram root required')
    data = parents(manifest, result); pins = dict(data['pins']); root.mkdir(parents=True)
    m = {k:v for k, v in data.items() if k != 'pins'}
    (root/'saved-u-gram-control.in').write_text(control(m)); pins[str(root/'saved-u-gram-control.in')] = identity(root/'saved-u-gram-control.in')
    m.update(cwd=str(root), command=[sys.executable, str(Path(__file__).resolve())], files=list(pins.values()),
        parent_manifest=str(Path(manifest).absolute()), parent_result=str(Path(result).absolute()), temperature_kelvin=2,
        guard_seconds=60, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m); (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def replay(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd'])
    data = parents(m['parent_manifest'], m['parent_result']); pins = check_pins(m)
    if (mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or any(pins.get(k) != v for k, v in data['pins'].items())
            or any(m[k] != data[k] for k in data if k != 'pins')
            or (root/'saved-u-gram-control.in').read_text() != control(m)):
        raise ValueError('Different matched original Gram closure/control')
    return m


def readback(m):
    return check(m['cwd'],m['upath'],m['counts'],m['rank'])


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root) or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 60 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')
            or m['counts'] != [66867,67940] or m['rank'] != 58):
        raise ValueError('Different original Gram owner/limits')
    if any(p.name not in ('saved-u-gram-control.in', 'run-manifest.json', 'campaign_launch_watch.json', 'results') for p in root.iterdir()):
        raise ValueError('Fresh original Gram outputs required')
    pins = check_pins(m)
    require(pins,(*(R/name for name in SOURCES),Path(m['upath']),root/'saved-u-gram-control.in',Path(m['compiler'])))
    if (root/'saved-u-gram-control.in').read_text()!=control(m):raise ValueError('Different Gram control')
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(R/'saved_u_gram.f90'),'-o',str(root/'saved-u-gram.x')]
    (root/'projection-build-command.json').write_text(json.dumps(command)+'\n')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    built = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, check=True)
    print(built.stdout, end=''); print(built.stderr, end='', file=sys.stderr)
    done = subprocess.run([str(root/'saved-u-gram.x')], cwd=root, env=env, capture_output=True, text=True, check=True)
    print(done.stdout, end='', flush=True); print(done.stderr, end='', file=sys.stderr, flush=True)
    if done.stdout.count('SAVED_ORIGINAL_U_GRAM_COMPLETE; no kernels or inverse adoption') != 1:raise ValueError('Incomplete original Gram console')
    measured = readback(m); check_pins(m)
    if before != mp.read_bytes():raise ValueError('Changed original Gram manifest')
    names=('saved-u-gram.x','projection-build-command.json','block-1-gram.bin','block-2-gram.bin',
           'block-1-maxima.bin','block-2-maxima.bin','gram-arithmetic.txt')
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp), measured=measured,
        outputs={name:identity(root/name) for name in names}, native_kernels_evaluated=False, inverse_adopted=False,
        complete_H=False, complete_G=False, full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
    (root/'original-u-gram-readback.json').write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    return report


if __name__ == '__main__':run(Path.cwd())
