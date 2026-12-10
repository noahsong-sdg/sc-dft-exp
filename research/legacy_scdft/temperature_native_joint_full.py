"""Own one fresh complete2K v4 joint sweep; no norm/root/physical adoption."""
import hashlib
import json
import math
from pathlib import Path
import re
import shutil

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from native_joint_full_readback import check
import temperature_cross_projection_build_v4 as build
import temperature_native_cross_pilot_v2 as pilot_owner
import temperature_joint_projection as joint_owner

R=Path(__file__).resolve().parent
PARENTS=('build_manifest','build_result','pilot_manifest','pilot_result','joint_manifest','joint_result')
SOURCES=('temperature_native_joint_full.py','native_joint_full_readback.py','native_weight_readback.py',
         'thermal_weight_enclosure.py','macos_native_guard_v2.py')
OUTPUTS=('cross-h.bin','cross-g.bin','cross-p.bin','cross-column-square.bin','cross-amax.bin',
         'cross-summary.bin','cross-checkpoint.meta','cross-progress.txt','cross-weights.bin',
         'cross-kernel-1.bin','cross-kernel-2.bin','cross-right-kernels.bin')
GUARD_SECONDS=1500


def merge(pins,other):
    for path,item in other.items():
        if path in pins and pins[path]!=item:raise ValueError('Conflicting full joint identity')
        pins[path]=item


def budget(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) for x in (before,cap))
            or not all(math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+GUARD_SECONDS>cap):
        raise ValueError('Whole full joint guard must fit a prospectively admitted budget')


def parents(build_manifest,build_result,pilot_manifest,pilot_result,joint_manifest,joint_result):
    bm,br,pins=accepted(build_manifest,build_result,'build','native-cross-build-result.json')
    if (bm['phase']!='cross-v4' or br['phase']!='cross-v4' or br['fresh_compile_count']!=19
            or br['cache_checks']!=902 or br['cache_all_bitwise_equal'] is not True
            or br['build_plan_matches_console'] is not True or br['historical_custom_objects_used'] is not False
            or br['material_runtime_qualified'] is not False or br.get('independent_persisted_recheck') is not True
            or br.get('source_ci')!=bm.get('source_ci') or bm['source_ci']['conclusion']!='success'):
        raise ValueError('Unaccepted full joint v4 build')
    qe,closure=build.parent(bm['inverse_manifest'],bm['inverse_result'])
    if str(qe)!=bm['qe_root'] or any(pins.get(k)!=v for k,v in closure.items()):
        raise ValueError('Different full joint build closure')
    build.plan_check((Path(bm['cwd'])/'build-plan.txt').read_text(),pins,'cross-v4',qe)
    pm,pr,prior=accepted(pilot_manifest,pilot_result,'material','native-cross-pilot-readback.json')
    old=pilot_owner.parents(*(pm[k] for k in ('build_manifest','build_result','reference_manifest','reference_result')))
    if (pm['counts']!=[66867,67940] or pm['rank']!=58 or pm['temperature_kelvin']!=2
            or pr.get('independent_persisted_recheck') is not True or pr['source_ci']!=pm['source_ci']
            or pm['source_ci']['conclusion']!='success' or pr['measured']['completed_left_rows']!=64
            or any(pm[k]!=v for k,v in old.items() if k!='pins')
            or any(prior.get(k)!=v for k,v in old['pins'].items())):
        raise ValueError('Unaccepted full joint native pilot')
    old_build=Path(pm['build_manifest']);require(prior,(old_build,))
    if json.loads(old_build.read_text())['inverse_manifest']!=bm['inverse_manifest']:
        raise ValueError('Different full joint inverse context')
    merge(pins,prior)
    jm,jr,jpins=accepted(joint_manifest,joint_result,'projection','joint-projection-readback.json')
    data=joint_owner.parents(jm['parent_manifest'],jm['parent_result']);measured=jr['measured']
    if (Path(jm['parent_manifest'])!=Path(pilot_manifest).absolute()
            or Path(jm['parent_result'])!=Path(pilot_result).absolute()
            or any(jm[k]!=v for k,v in data.items() if k!='pins')
            or any(jpins.get(k)!=v for k,v in data['pins'].items())
            or (Path(jm['cwd'])/'joint-projection-control.in').read_text()!=joint_owner.control(data)
            or jr.get('independent_persisted_recheck') is not True or jr['source_ci']!=jm['source_ci']
            or jm['source_ci']['conclusion']!='success' or jr['native_kernels_evaluated'] is not False
            or measured['independent_column_squares']!=sum(pm['counts'])
            or any(measured['projections'][label]['independent_coefficients']!=18 for label in ('h','g','p'))):
        raise ValueError('Unaccepted full joint saved references')
    merge(pins,jpins)
    compact=Path(pm['compact']);pilot=Path(pm['cwd']);joint=Path(jm['cwd'])
    reference={label:str(pilot/f'cross-{label}.bin') for label in ('h','g')}
    reference.update(p=str(joint/'joint-p.bin'),squares=str(joint/'joint-column-square.bin'),
                     weights=str(pilot/'cross-weights.bin'),kernels=[str(pilot/f'cross-kernel-{i}.bin') for i in (1,2)])
    exe=Path(bm['cwd'])/'temperature-cross-projection.x'
    paths=[exe,compact/'compact-u.bin',compact/'compact-q.bin',*(Path(reference[k]) for k in ('h','g','p','squares','weights')),
           *(Path(p) for p in reference['kernels']),Path(pm['statepath']),Path(pm['cpath']),Path(pm['weight_reference'])]
    require(pins,paths)
    dependencies=dict(schema='native-full-joint-v4',build_result=identity(Path(build_result).absolute()),
                      pilot_result=identity(Path(pilot_result).absolute()),joint_result=identity(Path(joint_result).absolute()),
                      startup=pm['dependencies']['startup'],executable=identity(exe),C=identity(Path(pm['cpath'])),
                      stopat=pm['counts'][0],reference=reference)
    fingerprint=hashlib.sha256(json.dumps(dependencies,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return dict(compact=str(compact),executable=str(exe),native=pm['native'],startup=pm['startup'],meta=pm['meta'],
                counts=pm['counts'],rank=pm['rank'],beta=pm['beta'],cpath=pm['cpath'],statepath=pm['statepath'],
                upath=str(compact/'compact-u.bin'),qpath=str(compact/'compact-q.bin'),weight_reference=pm['weight_reference'],
                reference=reference,stopat=pm['counts'][0],dependencies=dependencies,fingerprint=fingerprint,pins=pins)


def controls(data,root):
    return {'temperature-compact-start.in':data['startup'],
            'seed-control.in':str(root)+'\n'+data['meta'][3]+'\n',
            'cross-projection-control.in':'\n'.join(('ordered-cross-projection-pass-v4',data['compact'],
                data['cpath'],str(data['rank']),*data['meta'][3:],data['fingerprint'],str(data['stopat'])))+'\n',
            'cross-context.json':json.dumps(data['dependencies'],indent=2,allow_nan=False)+'\n'}


def stage(build_manifest,build_result,pilot_manifest,pilot_result,joint_manifest,joint_result,destination,*,
          native_total_before_s,native_cap_s):
    budget(native_total_before_s,native_cap_s)
    root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh full joint root required')
    paths=[Path(p).absolute() for p in (build_manifest,build_result,pilot_manifest,pilot_result,joint_manifest,joint_result)]
    data=parents(*paths);pins=dict(data['pins'])
    merge(pins,{str(path):identity(path) for path in (*paths,*(R/name for name in SOURCES))})
    root.mkdir(parents=True)
    for source,name in ((data['executable'],'cross-native.x'),(data['native'],'native.in')):shutil.copy2(source,root/name)
    for name,text in controls(data,root).items():(root/name).write_text(text)
    merge(pins,{str(root/name):identity(root/name) for name in ('cross-native.x','native.in',*controls(data,root))})
    m={k:v for k,v in data.items() if k!='pins'}
    m.update(dict(zip(PARENTS,map(str,paths))),cwd=str(root),command=[str(root/'cross-native.x'),'-in',str(root/'native.in')],
             files=list(pins.values()),temperature_kelvin=2,guard_seconds=GUARD_SECONDS,launch_normal_seconds=120,
             group_rss_cap_bytes=3221225472,guard_source_sha256=digest(R/'macos_native_guard_v2.py'),scope=__doc__,
             new_native_total_before_s=native_total_before_s,admitted_native_cap_s=native_cap_s)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2,allow_nan=False)+'\n');return m


def analyze(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
    budget(m['new_native_total_before_s'],m['admitted_native_cap_s'])
    data=parents(*(m[k] for k in PARENTS))
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes()
            or any(pins.get(k)!=v for k,v in data['pins'].items())
            or any(m[k]!=v for k,v in data.items() if k!='pins')
            or m['command']!=[str(root/'cross-native.x'),'-in',str(root/'native.in')]
            or m['temperature_kelvin']!=2 or m['guard_seconds']!=GUARD_SECONDS or m['launch_normal_seconds']!=120
            or m['group_rss_cap_bytes']!=3221225472 or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different full joint context/limits')
    require(pins,(*(R/name for name in SOURCES),*(root/name for name in ('cross-native.x','native.in',*controls(data,root)))))
    if any((root/name).read_text()!=text for name,text in controls(data,root).items()):
        raise ValueError('Different full joint control')
    for source,name in ((data['executable'],'cross-native.x'),(data['native'],'native.in')):
        if digest(Path(source))!=digest(root/name):raise ValueError('Different full joint executable/input')
    receipt=json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status']!='PASS' or receipt['exit']!=0 or receipt['error'] is not None
            or receipt['command']!=m['command'] or receipt['cwd']!=m['cwd']
            or receipt['guard_source_sha256']!=m['guard_source_sha256'] or receipt['continuous_deadline_s']!=GUARD_SECONDS
            or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<GUARD_SECONDS
            or any(not 0<=receipt[k]<=m['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'):
        raise ValueError('Unaccepted full joint receipt')
    console=(root/'results/material/console.log').read_text();left=data['counts'][0]
    if (console.count('NATIVE_JOINT_CROSS_COMPLETE')!=1 or console.count('TEMPERATURE_2K_COMPACT_START_PASS')!=1
            or not re.search(r'NATIVE_JOINT_CROSS_COMPLETE rows=\s*'+str(left)+r'\s+left=\s*'+str(left)+r'\s*(?:\n|$)',console)
            or 'PARTIAL CROSS' in console):raise ValueError('Incomplete full joint console')
    measured=check(root,data['reference'],data['statepath'],data['cpath'],data['upath'],data['qpath'],
                   data['counts'],data['rank'],data['fingerprint'],data['meta'][3:],data['weight_reference'])
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),receipt=receipt,
                fingerprint=data['fingerprint'],verified_input_count=len(pins),measured=measured,
                outputs={name:identity(root/name) for name in OUTPUTS},independent_kernel_evaluation=False,
                full_space_norm_certified=False,conditioned_gap_error_bounded=False,physical_response_verified=False)
