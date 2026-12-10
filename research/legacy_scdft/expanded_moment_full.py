"""Own complete sparse96 moments with streamed tiles; never a norm certificate."""
from array import array
import json
import math
from pathlib import Path
import shutil
import sys
import time

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from expanded_moment_tile import projections,moments,accumulate
from expanded_moment_basis import parents
from inverse_moment_full import prepare,inputs,control,ranges
import inverse_moment_full as base
from stream_inverse_action import column
import joint_projected_pilot as parent

R=Path(__file__).resolve().parent
SECONDS=1000
LAYOUT="two-active-half-views-column-major-binary64-interval-v1"
SOURCES=(*base.SOURCES,'expanded_moment_tile.py','expanded_moment_basis.py','expanded_moment_pilot.py','expanded_moment_full.py')
OUTPUTS=('moment-columns.bin','moment-progress.jsonl','moment-result.json','moment-tiles.jsonl')
PARENTS=('full_manifest','full_result','screen_manifest','screen_result','screen_validation')


def reserve(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+SECONDS>cap):
        raise ValueError('Whole expanded moment guard requires prospective budget reservation')


def engine(data,root):
    root=Path(root)
    if any((root/name).exists() for name in OUTPUTS):raise ValueError('Fresh saved-moment outputs required')
    start=time.perf_counter();prepared=prepare(data);prepare_s=time.perf_counter()-start
    totals=None;timing=[];seen=controls=0;rows=sum(len(s[0]) for s in data['transforms'])
    with (root/OUTPUTS[0]).open('xb') as f,(root/OUTPUTS[1]).open('x') as progress,(root/OUTPUTS[3]).open('x') as tile_file:
        for side,first,last in ranges(data):
            began=time.perf_counter();g,raw,u,d=inputs(data,prepared,side,first,last);input_s=time.perf_counter()-began
            began=time.perf_counter();v,zt=projections(data['executable'],side,g,d,u,data['transforms'],timeout_s=30);projection_s=time.perf_counter()-began
            began=time.perf_counter();controls+=control(v,zt,side,g,u,d,data['transforms']);control_s=time.perf_counter()-began
            began=time.perf_counter();tile=moments(data['executable'],side,v,zt,raw,d,timeout_s=30)
            totals=accumulate(totals,tile);moment_s=time.perf_counter()-began
            tile_file.write(json.dumps(tile)+'\n');tile_file.flush()
            p=rows//2;active=(v[(1-side)*p:(2-side)*p],zt[side*p:(side+1)*p])
            array('d',[x for j in range(last-first) for view in active for row in view for x in row[j]]).tofile(f)
            seen+=last-first;record=dict(side=side,first=first,last=last,completed=seen,input_s=input_s,projection_s=projection_s,control_s=control_s,moment_s=moment_s)
            timing.append(record);progress.write(json.dumps(record)+'\n');progress.flush()
    return dict(completed_input_columns=seen,projected_rows=rows,ranges=ranges(data),timing=timing,
                prepare_s=prepare_s,engine_wall_s=time.perf_counter()-start,exact_entry_controls=controls,
                stored_column_layout=LAYOUT,**totals,full_input_coverage=True,material_norm_certified=False,physical_response_verified=False)


def stage(full_manifest,full_result,screen_manifest,screen_result,screen_validation,destination,*,native_total_before_s,native_cap_s):
    reserve(native_total_before_s,native_cap_s);root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh expanded full moment root required')
    args=(full_manifest,full_result,screen_manifest,screen_result,screen_validation)
    data=parents(*args);pins=dict(data['pins'])
    for path in (*map(lambda p:Path(p).absolute(),args),*(R/name for name in SOURCES),Path(sys.executable).resolve()):
        parent.proof.merge(pins,{str(path):identity(path)})
    root.mkdir(parents=True);shutil.copy2(data['executable'],root/'interval-moment.x')
    parent.proof.merge(pins,{str(root/'interval-moment.x'):identity(root/'interval-moment.x')})
    m={k:v for k,v in data.items() if k!='pins'};m.update({k:str(Path(v).absolute()) for k,v in zip(PARENTS,args)})
    m.update(stored_column_layout=LAYOUT,cwd=str(root),command=[str(Path(sys.executable).resolve()),str(R/'expanded_moment_full.py'),str(root/'run-manifest.json')],
             files=list(pins.values()),guard_seconds=SECONDS,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'),new_native_total_before_s=native_total_before_s,admitted_native_cap_s=native_cap_s)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def context(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
    reserve(m['new_native_total_before_s'],m['admitted_native_cap_s']);data=parents(*(m[k] for k in PARENTS))
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes() or any(m[k]!=v for k,v in data.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in data['pins'].items()) or m['guard_seconds']!=SECONDS
            or m['stored_column_layout']!=LAYOUT or m['launch_normal_seconds']!=120 or m['group_rss_cap_bytes']!=3221225472
            or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')
            or m['command']!=[str(Path(sys.executable).resolve()),str(R/'expanded_moment_full.py'),str(root/'run-manifest.json')]):
        raise ValueError('Different expanded full moment context or resource limits')
    require(pins,(*(R/name for name in SOURCES),root/'interval-moment.x'))
    if digest(root/'interval-moment.x')!=digest(Path(data['executable'])):raise ValueError('Changed moment interval executable')
    data['executable']=str(root/'interval-moment.x');return mp,m,root,data


def run(manifest):
    mp,m,root,data=context(manifest);before=digest(mp);result=engine(data,root);check_pins(m)
    if digest(mp)!=before:raise ValueError('Changed saved-moment manifest')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp))
    (root/OUTPUTS[2]).write_text(json.dumps(result,indent=2)+'\n')
    print('EXPANDED_MOMENT_FULL_COMPLETE',result['completed_input_columns']);return result


def analyze(manifest):
    mp,m,root,data=context(manifest);raw=json.loads((root/OUTPUTS[2]).read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text())
    progress=[json.loads(line) for line in (root/OUTPUTS[1]).read_text().splitlines()];chosen=ranges(data);seen=0;expected=[]
    for side,first,last in chosen:seen+=last-first;expected.append((side,first,last,seen))
    rows=sum(len(s[0]) for s in data['transforms'])
    if (receipt['status']!='PASS' or receipt['exit']!=0 or receipt.get('error') is not None
            or receipt['command']!=m['command'] or receipt['cwd']!=m['cwd'] or receipt['continuous_deadline_s']!=SECONDS
            or receipt['guard_source_sha256']!=m['guard_source_sha256']
            or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<SECONDS
            or any(not 0<=receipt[k]<=m['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'
            or (root/'results/moment/console.log').read_text().splitlines()!=['EXPANDED_MOMENT_FULL_COMPLETE '+str(seen)]
            or raw['terminal_guard_pass'] is not False or raw['inputs_unchanged'] is not True or raw['manifest_sha256']!=digest(mp)
            or raw['full_input_coverage'] is not True or raw['stored_column_layout']!=LAYOUT or raw['material_norm_certified'] is not False or raw['physical_response_verified'] is not False
            or raw['ranges']!=[list(x) for x in chosen] or raw['projected_rows']!=rows or raw['completed_input_columns']!=seen
            or raw['timing']!=progress or [(r['side'],r['first'],r['last'],r['completed']) for r in progress]!=expected
            or any(not math.isfinite(r[k]) or r[k]<0 for r in progress for k in ('input_s','projection_s','control_s','moment_s'))
            or (root/OUTPUTS[0]).stat().st_size!=16*rows*seen):
        raise ValueError('Unaccepted expanded full moment terminal, scope or coverage')
    prepared=prepare(data);totals=None;controls=0
    with (root/OUTPUTS[0]).open('rb') as f,(root/OUTPUTS[3]).open() as tile_file:
        for side,first,last in chosen:
            width=last-first;p=rows//2;values=column(f,2*rows*width)
            views=[[[[values[j*2*rows+view*2*p+2*(i%p)+k] for k in (0,1)]
                      if i//p==((1-side) if view==0 else side) else [0.,0.] for j in range(width)]
                    for i in range(rows)] for view in (0,1)]
            g,squares,u,d=inputs(data,prepared,side,first,last)
            original=projections(data['executable'],side,g,d,u,data['transforms'],timeout_s=30)
            if views!=list(original):raise ValueError('Changed persisted moment projection')
            controls+=control(*views,side,g,u,d,data['transforms'])
            tile=moments(data['executable'],side,*views,squares,d,timeout_s=30)
            if tile!=json.loads(tile_file.readline()):raise ValueError('Changed saved sparse tile moments')
            totals=accumulate(totals,tile)
        if f.read(1) or tile_file.read(1):raise ValueError('Trailing moment projection or tile data')
    if (any(raw[k]!=v for k,v in totals.items()) or raw['exact_entry_controls']!=controls):
        raise ValueError('Changed persisted moment sums or controls')
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),verified_input_count=len(m['files']),
                measured=raw,independent_persisted_column_checks=seen,independent_exact_entry_controls=controls,
                outputs={name:identity(root/name) for name in OUTPUTS},full_input_coverage=True,material_norm_certified=False,physical_response_verified=False)


if __name__=='__main__':run(sys.argv[1])
