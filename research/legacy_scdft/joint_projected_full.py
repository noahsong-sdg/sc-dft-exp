"""Complete stored-kernel projected covariance; no kernel/root/physical adoption."""
from array import array
from fractions import Fraction as F
import json
import math
from pathlib import Path
import shutil
import sys
import time

from block_frobenius_enclosure import add,interval,outward
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from projected_error_bound import operator_bound
from symmetric_spectral_enclosure import spectral_upper
import joint_projected_pilot as pilot

R=Path(__file__).resolve().parent
SECONDS=1950
SOURCES=(*pilot.SOURCES,'joint_projected_full.py','symmetric_spectral_enclosure.py','projected_error_bound.py')
OUTPUTS=('projected-columns.bin','projected-progress.jsonl','projected-result.json')
PARENTS=('proof_manifest','proof_result','selection','pilot_manifest','pilot_result','spectral_manifest','spectral_result')


def reserve(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+SECONDS>cap):
        raise ValueError('Complete projected guard needs prospective reservation')


def parents(pm,pr,selection,pilot_m,pilot_r,spectral_m,spectral_r):
    data=pilot.parents(pm,pr,selection);pins=data['pins']
    m,p,pp=accepted(pilot_m,pilot_r,'pilot','joint-projected-pilot-readback.json')
    sm,s,sp=accepted(spectral_m,spectral_r,'spectral','spectral-readback.json')
    if (any(m[k]!=str(Path(v).absolute()) for k,v in zip(PARENTS[:3],(pm,pr,selection)))
            or any(m[k]!=v for k,v in data.items() if k!='pins')
            or p.get('independent_persisted_recheck') is not True or p['independent_persisted_column_checks']!=sum(min(256,n) for n in data['counts'])
            or sm['parent_result']!=str(Path(pilot_r).absolute()) or s.get('independent_persisted_recheck') is not True
            or s['measured']['parent_result']!=identity(Path(pilot_r).absolute())
            or s['measured']['spectral']['eigenvalue_upper']>=s['measured']['selected_trace_lower']):
        raise ValueError('Mismatched or unqualified projected/spectral pilot parents')
    for manifest,result in ((m,p),(sm,s)):
        if (result['source_ci']!=manifest['source_ci'] or manifest['source_ci']['conclusion']!='success'
                or manifest['source_ci']['status']!='completed' or manifest['source_ci']['headSha']!=manifest['source_commit']):
            raise ValueError('Unqualified projected parent source CI')
    pilot.proof.merge(pins,pp);pilot.proof.merge(pins,sp)
    data['total_defect_square_upper']=json.loads(Path(pr).read_text())['measured']['squared_frobenius_intervals']['defect'][1]
    return data


def ranges(data):
    left,right=data['counts']
    return [(side,first,min(first+256,last)) for side,start,last in ((0,0,left),(1,left,left+right)) for first in range(start,last,256)]


def bounds(cov,data):
    sharp=spectral_upper(cov);trace=pilot.covariance_norms(cov)['projected_frobenius_square_lower']
    bound=operator_bound(data['total_defect_square_upper'],sharp['eigenvalue_upper'],trace,data['basis_gram_lower'],data['basis_gram_upper'])
    return dict(spectral=sharp,projected_frobenius_square_lower=trace,stored_kernel_operator_bound=bound,
                kernel_construction_error_enclosed=False,conditioned_equilibrium_verified=False,physical_response_verified=False)


def engine(data,root):
    root=Path(root)
    if any((root/name).exists() for name in OUTPUTS):raise ValueError('Fresh complete projected outputs required')
    began=time.perf_counter();prepared=pilot.prepare(data);prepare_s=time.perf_counter()-began
    rows=sum(len(s[0]) for s in data['transforms']);total=[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)]
    controls=0;seen=0;timing=[]
    with (root/OUTPUTS[0]).open('xb') as payload,(root/OUTPUTS[1]).open('x') as progress:
        for side,first,last in ranges(data):
            start=time.perf_counter();args=pilot.inputs(data,prepared,side,first,last);input_s=time.perf_counter()-start;start=time.perf_counter()
            y=pilot.projected_columns(data['executable'],side,*args,data['w0'],data['blocks'],data['transforms'],timeout_s=30)['projected_intervals']
            projected_s=time.perf_counter()-start;start=time.perf_counter();controls+=pilot.probe(y,side,args,data);reference_s=time.perf_counter()-start
            start=time.perf_counter();cov=pilot.tile_covariance(data['executable'],y,timeout_s=30);covariance_s=time.perf_counter()-start
            for i in range(rows):
                for j in range(rows):total[i][j]=add(total[i][j],interval(cov[i][j]))
            array('d',[x for j in range(last-first) for row in y for x in row[j]]).tofile(payload)
            seen+=last-first;row=dict(side=side,first=first,last=last,completed=seen,input_s=input_s,projection_s=projected_s,reference_s=reference_s,covariance_s=covariance_s)
            timing.append(row);progress.write(json.dumps(row)+'\n');progress.flush()
    if seen!=sum(data['counts']) or (root/OUTPUTS[0]).stat().st_size!=16*rows*seen:raise ValueError('Incomplete projected coverage')
    cov=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
    return dict(completed_input_columns=seen,projected_rows=rows,ranges=ranges(data),timing=timing,
        exact_entry_controls=controls,covariance_intervals=cov,**bounds(cov,data),prepare_s=prepare_s,
        engine_wall_s=time.perf_counter()-began,full_input_coverage=True,full_space_norm_certified=False)


def stage(*args,native_total_before_s,native_cap_s):
    *parent_paths,destination=args
    if len(parent_paths)!=len(PARENTS):raise ValueError('All complete projected parents required')
    reserve(native_total_before_s,native_cap_s);root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh complete projected root required')
    data=parents(*parent_paths);pins=dict(data['pins'])
    for path in (*map(lambda x:Path(x).absolute(),parent_paths),*(R/name for name in SOURCES),Path(sys.executable).resolve()):
        pilot.proof.merge(pins,{str(path):identity(path)})
    root.mkdir(parents=True);shutil.copy2(data['executable'],root/'interval-full.x')
    pilot.proof.merge(pins,{str(root/'interval-full.x'):identity(root/'interval-full.x')})
    m={k:v for k,v in data.items() if k!='pins'};m.update({k:str(Path(v).absolute()) for k,v in zip(PARENTS,parent_paths)})
    m.update(cwd=str(root),command=[str(Path(sys.executable).resolve()),str(R/'joint_projected_full.py'),str(root/'run-manifest.json')],
        files=list(pins.values()),guard_seconds=SECONDS,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(R/'macos_native_guard_v2.py'),new_native_total_before_s=native_total_before_s,admitted_native_cap_s=native_cap_s)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def context(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
    reserve(m['new_native_total_before_s'],m['admitted_native_cap_s']);data=parents(*(m[k] for k in PARENTS))
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes() or any(m[k]!=v for k,v in data.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in data['pins'].items()) or m['guard_seconds']!=SECONDS
            or m['launch_normal_seconds']!=120 or m['group_rss_cap_bytes']!=3221225472
            or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')
            or m['command']!=[str(Path(sys.executable).resolve()),str(R/'joint_projected_full.py'),str(root/'run-manifest.json')]):
        raise ValueError('Different complete projected context or limits')
    require(pins,(*(R/name for name in SOURCES),root/'interval-full.x'))
    if digest(root/'interval-full.x')!=digest(Path(data['executable'])):raise ValueError('Changed complete interval executable')
    data['executable']=str(root/'interval-full.x');return mp,m,root,data


def run(manifest):
    mp,m,root,data=context(manifest);before=digest(mp);result=engine(data,root);check_pins(m)
    if digest(mp)!=before:raise ValueError('Changed complete projected manifest')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp))
    (root/OUTPUTS[2]).write_text(json.dumps(result,indent=2)+'\n');print('COMPLETE_JOINT_PROJECTED_FULL',result['completed_input_columns'])
    return result


def analyze(manifest):
    mp,m,root,data=context(manifest);raw=json.loads((root/OUTPUTS[2]).read_text());receipt=json.loads((root/'results/projected/receipt.json').read_text())
    n=sum(data['counts']);rows=sum(len(s[0]) for s in data['transforms']);chosen=ranges(data)
    progress=[json.loads(line) for line in (root/OUTPUTS[1]).read_text().splitlines()];seen=0;expected=[]
    for side,first,last in chosen:seen+=last-first;expected.append((side,first,last,seen))
    if (receipt['status']!='PASS' or receipt['exit']!=0 or receipt['error'] is not None
            or receipt['command']!=m['command'] or receipt['cwd']!=m['cwd'] or receipt['guard_source_sha256']!=m['guard_source_sha256']
            or receipt['continuous_deadline_s']!=SECONDS or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<SECONDS
            or any(not 0<=receipt[k]<=m['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'
            or (root/'results/projected/console.log').read_text().splitlines()!=['COMPLETE_JOINT_PROJECTED_FULL '+str(n)]
            or raw['terminal_guard_pass'] is not False or raw['inputs_unchanged'] is not True or raw['manifest_sha256']!=digest(mp)
            or raw['completed_input_columns']!=n or raw['projected_rows']!=rows or raw['ranges']!=[list(x) for x in chosen]
            or raw['full_input_coverage'] is not True or raw['full_space_norm_certified'] is not False
            or [(r['side'],r['first'],r['last'],r['completed']) for r in progress]!=expected or raw['timing']!=progress
            or any(not math.isfinite(r[k]) or r[k]<0 for r in progress for k in ('input_s','projection_s','reference_s','covariance_s'))
            or (root/OUTPUTS[0]).stat().st_size!=16*rows*n):
        raise ValueError('Unaccepted complete projected terminal or coverage')
    prepared=pilot.prepare(data);controls=0;total=[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)]
    with (root/OUTPUTS[0]).open('rb') as stream:
        for side,first,last in chosen:
            width=last-first;values=array('d');values.fromfile(stream,2*rows*width)
            if any(not math.isfinite(x) for x in values):raise ValueError('Nonfinite persisted projected column')
            y=[[[values[2*(j*rows+i)+k] for k in (0,1)] for j in range(width)] for i in range(rows)]
            controls+=pilot.probe(y,side,pilot.inputs(data,prepared,side,first,first+1),data)
            cov=pilot.tile_covariance(data['executable'],y,timeout_s=30)
            for i in range(rows):
                for j in range(rows):total[i][j]=add(total[i][j],interval(cov[i][j]))
        if stream.read(1):raise ValueError('Extra persisted projected column')
    cov=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
    if (raw['covariance_intervals']!=cov or raw['exact_entry_controls']!=controls
            or any(raw[k]!=v for k,v in bounds(cov,data).items())):
        raise ValueError('Different persisted complete covariance or norm bound')
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),receipt=receipt,
        measured=raw,independent_persisted_column_checks=n,independent_exact_entry_controls=controls,
        outputs={name:identity(root/name) for name in OUTPUTS},full_space_norm_certified=False,physical_response_verified=False)


if __name__=='__main__':run(sys.argv[1])
