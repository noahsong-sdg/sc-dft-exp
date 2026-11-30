"""Own matched saved64-row joint collector benchmark; no new kernels or norm adoption."""
import json
import os
from pathlib import Path
import subprocess
import sys

from compact_tile_material import accepted
from cross_projection_joint_readback import check
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require

R=Path(__file__).resolve().parent
SOURCES=('temperature_joint_projection.py','cross_projection_joint_readback.py','cross_projection_joint.f90',
         'cross_projection_joint_benchmark.f90','cross_projection_summary.f90','cross_projection_blocked.f90','macos_native_guard_v2.py')
OUTPUTS=tuple(f'{variant}-{label}.bin' for variant in ('frozen','joint') for label in ('h','g','raw','amax','vmax'))+(
    'joint-p.bin','joint-column-square.bin','control-p.bin','control-column-square.bin','joint-timing.txt',
    'joint-projection.x','joint-build-command.json','cross_projection_joint.mod','cross_projection_summary.mod','cross_projection_blocked.mod')


def parents(manifest,result):
    m,r,pins=accepted(manifest,result,'material','native-cross-pilot-readback.json')
    if (m['counts']!=[66867,67940] or m['rank']!=58 or m['temperature_kelvin']!=2
            or r.get('independent_persisted_recheck') is not True
            or r['measured'].get('completed_left_rows')!=64
            or r['measured'].get('all_input_maxima_reconstructed')!=134807
            or r['source_ci']!=m['source_ci'] or m['source_ci']['conclusion']!='success'):
        raise ValueError('Unaccepted joint saved native parent')
    compact=Path(m['compact']);root=Path(m['cwd']);compiler='/opt/homebrew/bin/gfortran'
    paths=dict(cpath=m['cpath'],statepath=m['statepath'],upath=str(compact/'compact-u.bin'),
               qpath=str(compact/'compact-q.bin'),weights=str(root/'cross-weights.bin'),
               kernels=[str(root/f'cross-kernel-{i}.bin') for i in (1,2)])
    require(pins,(Path(p) for p in (paths['cpath'],paths['statepath'],paths['upath'],paths['qpath'],paths['weights'],*paths['kernels'],compiler)))
    if Path(paths['statepath'])!=compact/'compact-state.bin':raise ValueError('Different joint factor state')
    for path in (*(R/name for name in SOURCES),Path(sys.executable),Path(sys.executable).resolve()):
        item=identity(path)
        if str(path) in pins and pins[str(path)]!=item:raise ValueError('Conflicting joint source')
        pins[str(path)]=item
    return dict(paths,counts=m['counts'],rank=m['rank'],beta=m['beta'],stopat=64,repeats=8,compiler=compiler,pins=pins)


def control(m):
    return ('saved-cross-projection-joint-v1\n'+'\n'.join((m['cpath'],m['statepath'],m['upath'],m['qpath'],m['weights'],*m['kernels']))
            +'\n'+' '.join(map(str,(*m['counts'],m['rank'],m['stopat'],m['repeats'])))+'\n')


def stage(manifest,result,destination):
    root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh joint root required')
    data=parents(manifest,result);pins=dict(data['pins']);root.mkdir(parents=True)
    m={k:v for k,v in data.items() if k!='pins'}
    cp=root/'joint-projection-control.in';cp.write_text(control(m));pins[str(cp)]=identity(cp)
    m.update(cwd=str(root),command=[sys.executable,str(Path(__file__).resolve())],files=list(pins.values()),
             parent_manifest=str(Path(manifest).absolute()),parent_result=str(Path(result).absolute()),temperature_kelvin=2,
             guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'),scope=__doc__)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2,allow_nan=False)+'\n');return m


def replay(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd'])
    data=parents(m['parent_manifest'],m['parent_result']);pins=check_pins(m)
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes()
            or any(pins.get(k)!=v for k,v in data['pins'].items())
            or any(m[k]!=data[k] for k in data if k!='pins')
            or (root/'joint-projection-control.in').read_text()!=control(m)):
        raise ValueError('Different joint closure/control')
    return m


def readback(m):
    return check(m['cwd'],m['cpath'],m['upath'],m['qpath'],m['statepath'],m['weights'],m['kernels'],m['counts'],m['rank'],m['stopat'],m['repeats'])


def run(root):
    root=Path(root).absolute();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if (Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]
            or m['temperature_kelvin']!=2 or m['guard_seconds']!=90 or m['launch_normal_seconds']!=120
            or m['group_rss_cap_bytes']!=3221225472 or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')
            or m['counts']!=[66867,67940] or m['rank']!=58 or m['stopat']!=64 or m['repeats']!=8):
        raise ValueError('Different joint owner/limits')
    if any(p.name not in ('joint-projection-control.in','run-manifest.json','campaign_launch_watch.json','results') for p in root.iterdir()):
        raise ValueError('Fresh joint outputs required')
    check_pins(m);replay(mp)
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none','-J',str(root),
             *(str(R/name) for name in ('cross_projection_blocked.f90','cross_projection_summary.f90',
                                       'cross_projection_joint.f90','cross_projection_joint_benchmark.f90')),'-o',str(root/'joint-projection.x')]
    (root/'joint-build-command.json').write_text(json.dumps(command)+'\n')
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1')
    built=subprocess.run(command,cwd=root,env=env,capture_output=True,text=True,check=True)
    print(built.stdout,end='');print(built.stderr,end='',file=sys.stderr)
    done=subprocess.run([str(root/'joint-projection.x')],cwd=root,env=env,capture_output=True,text=True,check=True)
    print(done.stdout,end='',flush=True);print(done.stderr,end='',file=sys.stderr,flush=True)
    if done.stdout.count('SAVED_JOINT_PROJECTION_COMPLETE; nearest gradual; no kernels or inverse adoption')!=1:
        raise ValueError('Incomplete joint console')
    measured=readback(m);check_pins(m)
    if before!=mp.read_bytes():raise ValueError('Changed joint manifest')
    report=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),measured=measured,
                outputs={name:identity(root/name) for name in OUTPUTS},native_kernels_evaluated=False,
                full_space_norm_measured=False,conditioned_gap_error_bounded=False,physical_response_verified=False)
    (root/'joint-projection-readback.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');return report


if __name__=='__main__':run(Path.cwd())
