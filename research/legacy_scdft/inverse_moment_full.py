"""Own complete saved moments with streamed tile receipts; no norm acceptance."""
from array import array
from fractions import Fraction as F
import json
import math
from pathlib import Path
import shutil
import sys
import time

from block_factor_readback import vector
from block_frobenius_enclosure import add,interval,multiply,outward
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from inverse_moment_tile import enclose_g,projections,moments
from stream_inverse_action import column
import joint_projected_pilot as parent

R=Path(__file__).resolve().parent
SECONDS=600
SOURCES=(*parent.SOURCES,'inverse_moment_pilot.py','inverse_moment_full.py','inverse_moment_tile.py','inverse_frobenius_fit.py')
OUTPUTS=('moment-columns.bin','moment-progress.jsonl','moment-result.json','moment-tiles.jsonl')
PARENTS=('proof_manifest','proof_result','selection')


def reserve(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+SECONDS>cap):
        raise ValueError('Whole complete moment guard requires prospective budget reservation')


def parents(manifest,result,selection):
    data=parent.parents(manifest,result,selection);pm=json.loads(Path(manifest).read_text())
    native=json.loads(Path(pm['native_manifest']).read_text());upath=Path(native['upath'])
    require(data['pins'],(upath,))
    if native['counts']!=data['counts'] or native['rank']!=data['rank']:
        raise ValueError('Different original-U pilot context')
    data['upath']=str(upath);return data


def prepare(data):
    n=sum(data['counts']);rank=data['rank'];paths=data['paths']
    sizes=dict(state=5*n,derivative=2*n,g=rank*n,amax=n,**{'column-square':n})
    if (Path(data['upath']).stat().st_size!=8*n*rank
            or any(Path(paths[k]).stat().st_size!=8*size for k,size in sizes.items())):
        raise ValueError('Stale bounded moment input shape')
    state=vector(paths['state'],5*n);z=state[3*n:4*n];derivative=vector(paths['derivative'],2*n)
    if min(z)<=-1 or any(a>b for a,b in zip(derivative[:n],derivative[n:])):
        raise ValueError('Invalid moment normalization or derivative bounds')
    bounds=[];first=0
    for side,count in enumerate(data['counts']):
        umax=list(vector(data['umax'][side],rank))
        if min(umax)<0:raise ValueError('Nonnegative original-U maxima required')
        bounds.append(dict(count=count,umax=umax,weight_relative_error=data['weight_error'],
                           denominator_min=outward(1+F(min(z[first:first+count])),False)))
        first+=count
    return derivative,bounds


def inputs(data,prepared,side,first,last):
    derivative,bounds=prepared;n=sum(data['counts']);rank=data['rank'];width=last-first
    def read(key,multiple=1):
        with Path(data['paths'][key]).open('rb') as f:
            f.seek(8*first*multiple);return column(f,width*multiple)
    g,raw=enclose_g(parent.proof.unpack(read('g',rank),rank,width),read('amax'),
                   read('column-square'),**bounds[1-side])
    u=[]
    with Path(data['upath']).open('rb') as f:
        for k in range(rank):
            f.seek(8*(k*n+first));u.append([[x,x] for x in column(f,width)])
    d=[[derivative[j],derivative[n+j]] for j in range(first,last)]
    return g,raw,u,d


def control(v,zt,side,g,u,d,transforms):
    """Independent exact first-column interval algebra, both projected views."""
    row=0
    for output,s in enumerate(transforms):
        for j in range(len(s[0])):
            gv=(F(0),F(0));uv=(F(0),F(0))
            for k in range(len(s)):
                point=(F(s[k][j]),F(s[k][j]))
                gv=add(gv,multiply(point,interval(g[k][0])))
                uv=add(uv,multiply(point,interval(u[k][0])))
            expected=(multiply(gv,interval(d[0])),(F(0),F(0))) if output!=side else ((F(0),F(0)),uv)
            for actual,target in zip((v[row][0],zt[row][0]),expected):
                if not F(actual[0])<=target[0]<=target[1]<=F(actual[1]):
                    raise ValueError('Independent exact moment entry control failed')
            row+=1
    return 2*row


def ranges(data):
    left,right=data['counts']
    return [(side,offset+j,offset+min(j+256,count))
            for side,offset,count in ((0,0,left),(1,left,right)) for j in range(0,count,256)]


def aggregate(tiles):
    rows=len(tiles[0]['projected_square']);raw=(F(0),F(0));totals={key:[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)] for key in ('projected_square','projected_action')}
    for tile in tiles:
        raw=add(raw,interval(tile['raw_square']))
        for key in totals:
            for i in range(rows):
                for j in range(rows):totals[key][i][j]=add(totals[key][i][j],interval(tile[key][i][j]))
    return dict(raw_square=[outward(raw[0],False),outward(raw[1],True)],
                **{key:[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in a] for key,a in totals.items()})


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
            began=time.perf_counter();tile=moments(data['executable'],v,zt,raw,d,timeout_s=30)
            totals=aggregate([tile] if totals is None else [totals,tile]);moment_s=time.perf_counter()-began
            tile_file.write(json.dumps(tile)+'\n');tile_file.flush()
            array('d',[x for j in range(last-first) for view in (v,zt) for row in view for x in row[j]]).tofile(f)
            seen+=last-first;record=dict(side=side,first=first,last=last,completed=seen,input_s=input_s,projection_s=projection_s,control_s=control_s,moment_s=moment_s)
            timing.append(record);progress.write(json.dumps(record)+'\n');progress.flush()
    return dict(completed_input_columns=seen,projected_rows=rows,ranges=ranges(data),timing=timing,
                prepare_s=prepare_s,engine_wall_s=time.perf_counter()-start,exact_entry_controls=controls,
                **totals,full_input_coverage=True,material_norm_certified=False,physical_response_verified=False)


def stage(manifest,result,selection,destination,*,native_total_before_s,native_cap_s):
    reserve(native_total_before_s,native_cap_s);root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh complete moment root required')
    data=parents(manifest,result,selection);pins=dict(data['pins'])
    for path in (*map(lambda p:Path(p).absolute(),(manifest,result,selection)),*(R/name for name in SOURCES),Path(sys.executable).resolve()):
        parent.proof.merge(pins,{str(path):identity(path)})
    root.mkdir(parents=True);shutil.copy2(data['executable'],root/'interval-moment.x')
    parent.proof.merge(pins,{str(root/'interval-moment.x'):identity(root/'interval-moment.x')})
    m={k:v for k,v in data.items() if k!='pins'};m.update({k:str(Path(v).absolute()) for k,v in zip(PARENTS,(manifest,result,selection))})
    m.update(cwd=str(root),command=[str(Path(sys.executable).resolve()),str(R/'inverse_moment_full.py'),str(root/'run-manifest.json')],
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
            or m['command']!=[str(Path(sys.executable).resolve()),str(R/'inverse_moment_full.py'),str(root/'run-manifest.json')]):
        raise ValueError('Different complete moment context or resource limits')
    require(pins,(*(R/name for name in SOURCES),root/'interval-moment.x'))
    if digest(root/'interval-moment.x')!=digest(Path(data['executable'])):raise ValueError('Changed moment interval executable')
    data['executable']=str(root/'interval-moment.x');return mp,m,root,data


def run(manifest):
    mp,m,root,data=context(manifest);before=digest(mp);result=engine(data,root);check_pins(m)
    if digest(mp)!=before:raise ValueError('Changed saved-moment manifest')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp))
    (root/OUTPUTS[2]).write_text(json.dumps(result,indent=2)+'\n')
    print('INVERSE_MOMENT_FULL_COMPLETE',result['completed_input_columns']);return result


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
            or (root/'results/moment/console.log').read_text().splitlines()!=['INVERSE_MOMENT_FULL_COMPLETE '+str(seen)]
            or raw['terminal_guard_pass'] is not False or raw['inputs_unchanged'] is not True or raw['manifest_sha256']!=digest(mp)
            or raw['full_input_coverage'] is not True or raw['material_norm_certified'] is not False or raw['physical_response_verified'] is not False
            or raw['ranges']!=[list(x) for x in chosen] or raw['projected_rows']!=rows or raw['completed_input_columns']!=seen
            or raw['timing']!=progress or [(r['side'],r['first'],r['last'],r['completed']) for r in progress]!=expected
            or any(not math.isfinite(r[k]) or r[k]<0 for r in progress for k in ('input_s','projection_s','control_s','moment_s'))
            or (root/OUTPUTS[0]).stat().st_size!=32*rows*seen):
        raise ValueError('Unaccepted complete moment terminal, scope or coverage')
    prepared=prepare(data);totals=None;controls=0
    with (root/OUTPUTS[0]).open('rb') as f,(root/OUTPUTS[3]).open() as tile_file:
        for side,first,last in chosen:
            width=last-first;values=column(f,4*rows*width)
            views=[[[[values[j*4*rows+view*2*rows+2*i+k] for k in (0,1)] for j in range(width)] for i in range(rows)] for view in (0,1)]
            g,squares,u,d=inputs(data,prepared,side,first,last)
            original=projections(data['executable'],side,g,d,u,data['transforms'],timeout_s=30)
            if views!=list(original):raise ValueError('Changed persisted moment projection')
            controls+=control(*views,side,g,u,d,data['transforms'])
            tile=moments(data['executable'],*views,squares,d,timeout_s=30)
            if tile!=json.loads(tile_file.readline()):raise ValueError('Changed saved tile moments')
            totals=aggregate([tile] if totals is None else [totals,tile])
        if f.read(1) or tile_file.read(1):raise ValueError('Trailing saved moment data')
    if (any(raw[k]!=v for k,v in totals.items()) or raw['exact_entry_controls']!=controls):
        raise ValueError('Changed persisted moment sums or controls')
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),verified_input_count=len(m['files']),
                measured=raw,independent_persisted_column_checks=seen,independent_exact_entry_controls=controls,
                outputs={name:identity(root/name) for name in OUTPUTS},full_input_coverage=True,material_norm_certified=False,physical_response_verified=False)


if __name__=='__main__':run(sys.argv[1])
