"""Own a fresh BOTH-input-orientation saved projected pilot; no global adoption."""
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
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from joint_projected_tile import projected_columns,tile_covariance,covariance_norms
from joint_summary_tile_enclosure import enclose
from projected_gram_enclosure import projected_gram
from stream_inverse_action import column
import joint_proof_stream as proof

R=Path(__file__).resolve().parent
SECONDS=180
SOURCES=(*proof.SOURCES,'joint_projected_tile.py','joint_projected_pilot.py','projected_gram_enclosure.py')
OUTPUTS=('projected-columns.bin','projected-progress.jsonl','projected-result.json')


def reserve(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+SECONDS>cap):
        raise ValueError('Whole projected pilot guard requires prospective reservation')


def basis(path,data,pm,pins):
    accepted_pins=dict(pins);report=proof.report(path,pins);rank=data['rank'];width=min(16,rank)
    inputs={item['path']:item for item in report['inputs']}
    require(inputs,(Path(pm['gram_manifest']),Path(pm['gram_result'])))
    if (report['input_factor_treated_as_exact_binary64'] is not True
            or report['transform_treated_as_exact_binary64'] is not True or len(report['blocks'])!=2):
        raise ValueError('Unqualified selected basis report')
    transforms=[];bounds=[]
    for side,block in enumerate(report['blocks'],1):
        if block['side']!=side:raise ValueError('Different selected basis block order')
        paths=[]
        for suffix in ('singular','vt'):
            candidates=[Path(p) for p in inputs if Path(p).name==f'block-{side}-factor-{suffix}.bin']
            if len(candidates)!=1:raise ValueError('Unique selected factor payload required')
            require(accepted_pins,candidates);paths.extend(candidates)
        singular=vector(paths[0],rank);vt=vector(paths[1],rank*rank)
        if min(singular)<=0 or any(b>a for a,b in zip(singular,singular[1:])):
            raise ValueError('Invalid selected singular point ordering')
        s=[[vt[i*rank+j]/singular[j] for j in range(width)] for i in range(rank)]
        bounded=projected_gram(data['blocks'][side-1]['gram'],s)
        chosen=[c for c in block['candidates'] if c['width']==width]
        if chosen!=[dict(width=width,transform_rows=s,**bounded)] or not bounded['positive_lower_bound']:
            raise ValueError('Different or nonpositive independently bounded basis')
        transforms.append(s);bounds.append(bounded)
    return dict(transforms=transforms,basis_gram_lower=min(b['gram_eigenvalue_lower'] for b in bounds),
                basis_gram_upper=max(b['gram_eigenvalue_upper'] for b in bounds))


def parents(manifest,result,selection):
    pm,pr,pins=accepted(manifest,result,'proof','joint-proof-readback.json')
    data=proof.parents(*(pm[k] for k in proof.PARENTS))
    n=sum(data['counts'])
    if (any(pm[k]!=v for k,v in data.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in data['pins'].items())
            or pr.get('independent_persisted_recheck') is not True or pr.get('source_ci')!=pm.get('source_ci')
            or pm['source_ci']['conclusion']!='success' or pm['source_ci']['status']!='completed'
            or pm['source_ci']['headSha']!=pm['source_commit'] or pr['independent_persisted_column_checks']!=n
            or pr['measured']['completed_input_columns']!=n
            or pr['measured']['complete_stored_kernel_operator_bounds'] is not True):
        raise ValueError('Unaccepted complete stored-kernel bound parent')
    proof.merge(pins,data['pins']);data.update(basis(selection,data,pm,pins));data['pins']=pins
    return data


def prepare(data):
    counts=data['counts'];rank=data['rank'];n=sum(counts);paths={k:Path(v) for k,v in data['paths'].items()}
    if len(counts)!=2 or min(counts)<1 or not 1<=rank<=64:raise ValueError('Invalid pilot dimensions')
    sizes=dict(state=5*n,c=rank*n,q=rank*n,d0=n,derivative=2*n,h=rank*n,g=rank*n,p=rank*n,amax=n,**{'column-square':n})
    if any(paths[k].stat().st_size!=8*size for k,size in sizes.items()):raise ValueError('Stale projected input shape')
    state=vector(paths['state'],5*n);z=state[3*n:4*n];d0=state[4*n:]
    if min(z)<=-1 or min(d0)<0 or d0.tobytes()!=vector(paths['d0'],n).tobytes():raise ValueError('Different chosen D0/state')
    derivative=vector(paths['derivative'],2*n)
    if any(a>b for a,b in zip(derivative[:n],derivative[n:])):raise ValueError('Invalid derivative bounds')
    return d0,derivative,proof.factors(data,z,d0)


def inputs(data,prepared,side,first,last):
    d0,derivative,bounds=prepared;rank=data['rank'];n=sum(data['counts']);width=last-first
    def read(key,multiple=1):
        with Path(data['paths'][key]).open('rb') as stream:
            stream.seek(8*first*multiple);return column(stream,width*multiple)
    centers=[proof.unpack(read(key,rank),rank,width) for key in ('h','g','p')]
    projected=enclose(*centers,read('amax'),read('column-square'),**bounds[1-side])['projections']
    cc=read('c',rank)
    cinput=[[[outward(F(cc[j*rank+k])*F(d0[first+j]),up) for up in (False,True)] for j in range(width)] for k in range(rank)]
    qd=[]
    with Path(data['paths']['q']).open('rb') as stream:
        for k in range(rank):
            stream.seek(8*(k*n+first));q=column(stream,width)
            qd.append([[outward(F(q[j])*F(d0[first+j]),up) for up in (False,True)] for j in range(width)])
    return (projected['h'],projected['g'],projected['p'],cinput,qd,
            [[derivative[j],derivative[n+j]] for j in range(first,last)])


def reference(side,args,data):
    """Independent exact interval algebra for each projected FIRST input column."""
    def mm(a,b):
        output=[]
        for row in a:
            result=[]
            for col in zip(*b):
                total=(F(0),F(0))
                for x,y in zip(row,col):total=add(total,multiply(x,y))
                result.append(total)
            output.append(result)
        return output
    convert=lambda a:[[interval(pair) for pair in row] for row in a]
    combine=lambda a,b,sign:[[add(x,y if sign==1 else (-y[1],-y[0])) for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    h,g,p,c,qd=[convert([[row[0]] for row in a]) for a in args[:5]];d=interval(args[5][0])
    w0=convert(data['w0']);p=mm(w0,p);v=mm(w0,qd);output=[]
    for s,block in enumerate(data['blocks']):
        w,n,k=(convert(block[key]) for key in ('w','n','gram'));l=mm(n,p)
        if s!=side:l=combine(l,mm(w,h),1)
        z=combine([[multiply(x,d) for x in row] for row in l],mm(n,v),-1)
        if s==side:z=combine(z,mm(w,c),-1)
        image=mm(k,z)
        if s!=side:image=combine(image,[[multiply(x,d) for x in row] for row in g],1)
        st=[[(F(x),F(x)) for x in row] for row in zip(*data['transforms'][s])]
        output.extend(row[0] for row in mm(st,image))
    return output


def probe(y,side,args,data):
    target=reference(side,args,data)
    if len(y)!=len(target) or any(not F(row[0][0])<=lo<=hi<=F(row[0][1]) for row,(lo,hi) in zip(y,target)):
        raise ValueError('Independent exact projected entry enclosure failed')
    return len(target)


def ranges(data):return [(side,start,start+min(256,count)) for side,(start,count) in enumerate(zip((0,data['counts'][0]),data['counts']))]


def engine(data,root):
    root=Path(root)
    if any((root/name).exists() for name in OUTPUTS):raise ValueError('Fresh projected pilot outputs required')
    began=time.perf_counter();prepared=prepare(data);prepare_s=time.perf_counter()-began
    rows=sum(len(s[0]) for s in data['transforms']);total=[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)]
    controls=0;seen=0;timing=[]
    with (root/OUTPUTS[0]).open('xb') as payload,(root/OUTPUTS[1]).open('x') as progress:
        for side,first,last in ranges(data):
            start=time.perf_counter();args=inputs(data,prepared,side,first,last);input_s=time.perf_counter()-start;start=time.perf_counter()
            y=projected_columns(data['executable'],side,*args,data['w0'],data['blocks'],data['transforms'],timeout_s=30)['projected_intervals']
            projected_s=time.perf_counter()-start;start=time.perf_counter();controls+=probe(y,side,args,data);reference_s=time.perf_counter()-start
            start=time.perf_counter();cov=tile_covariance(data['executable'],y,timeout_s=30);covariance_s=time.perf_counter()-start
            for i in range(rows):
                for j in range(rows):total[i][j]=add(total[i][j],interval(cov[i][j]))
            array('d',[x for j in range(last-first) for row in y for x in row[j]]).tofile(payload)
            seen+=last-first;row=dict(side=side,first=first,last=last,completed=seen,input_s=input_s,projection_s=projected_s,reference_s=reference_s,covariance_s=covariance_s)
            timing.append(row);progress.write(json.dumps(row)+'\n');progress.flush()
    cov=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
    return dict(selected_input_columns=seen,projected_rows=rows,ranges=ranges(data),timing=timing,
        exact_entry_controls=controls,covariance_intervals=cov,projected_norms=covariance_norms(cov),
        prepare_s=prepare_s,engine_wall_s=time.perf_counter()-began,full_input_coverage=False,
        full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False)


def stage(manifest,result,selection,destination,*,native_total_before_s,native_cap_s):
    reserve(native_total_before_s,native_cap_s);root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh projected pilot directory required')
    data=parents(manifest,result,selection);pins=dict(data['pins'])
    for path in (*map(lambda x:Path(x).absolute(),(manifest,result,selection)),*(R/name for name in SOURCES),Path(sys.executable).resolve()):
        proof.merge(pins,{str(path):identity(path)})
    root.mkdir(parents=True);shutil.copy2(data['executable'],root/'interval-pilot.x')
    proof.merge(pins,{str(root/'interval-pilot.x'):identity(root/'interval-pilot.x')})
    m={k:v for k,v in data.items() if k!='pins'}
    m.update(proof_manifest=str(Path(manifest).absolute()),proof_result=str(Path(result).absolute()),selection=str(Path(selection).absolute()),
        cwd=str(root),command=[str(Path(sys.executable).resolve()),str(R/'joint_projected_pilot.py'),str(root/'run-manifest.json')],
        files=list(pins.values()),guard_seconds=SECONDS,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(R/'macos_native_guard_v2.py'),new_native_total_before_s=native_total_before_s,admitted_native_cap_s=native_cap_s)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def context(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
    reserve(m['new_native_total_before_s'],m['admitted_native_cap_s']);data=parents(m['proof_manifest'],m['proof_result'],m['selection'])
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes() or any(m[k]!=v for k,v in data.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in data['pins'].items()) or m['guard_seconds']!=SECONDS
            or m['launch_normal_seconds']!=120 or m['group_rss_cap_bytes']!=3221225472
            or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')
            or m['command']!=[str(Path(sys.executable).resolve()),str(R/'joint_projected_pilot.py'),str(root/'run-manifest.json')]):
        raise ValueError('Different projected pilot context or limits')
    require(pins,(*(R/name for name in SOURCES),root/'interval-pilot.x'))
    if digest(root/'interval-pilot.x')!=digest(Path(data['executable'])):raise ValueError('Changed projected interval executable')
    data['executable']=str(root/'interval-pilot.x');return mp,m,root,data


def run(manifest):
    mp,m,root,data=context(manifest);before=digest(mp);result=engine(data,root);check_pins(m)
    if digest(mp)!=before:raise ValueError('Changed projected manifest during run')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp))
    (root/OUTPUTS[2]).write_text(json.dumps(result,indent=2)+'\n');print('COMPLETE_JOINT_PROJECTED_PILOT',result['selected_input_columns'])
    return result


def analyze(manifest):
    mp,m,root,data=context(manifest);raw=json.loads((root/OUTPUTS[2]).read_text());receipt=json.loads((root/'results/pilot/receipt.json').read_text())
    chosen=ranges(data);n=sum(last-first for _,first,last in chosen);rows=sum(len(s[0]) for s in data['transforms'])
    progress=[json.loads(line) for line in (root/OUTPUTS[1]).read_text().splitlines()]
    expected=[];seen=0
    for side,first,last in chosen:seen+=last-first;expected.append((side,first,last,seen))
    if (receipt['status']!='PASS' or receipt['exit']!=0 or receipt['error'] is not None
            or receipt['command']!=m['command'] or receipt['cwd']!=m['cwd'] or receipt['guard_source_sha256']!=m['guard_source_sha256']
            or receipt['continuous_deadline_s']!=SECONDS or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<SECONDS
            or any(not 0<=receipt[k]<=m['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'
            or (root/'results/pilot/console.log').read_text().splitlines()!=['COMPLETE_JOINT_PROJECTED_PILOT '+str(n)]
            or raw['terminal_guard_pass'] is not False or raw['inputs_unchanged'] is not True or raw['manifest_sha256']!=digest(mp)
            or raw['selected_input_columns']!=n or raw['projected_rows']!=rows or raw['ranges']!=[list(x) for x in chosen]
            or raw['full_input_coverage'] is not False or raw['full_space_norm_certified'] is not False
            or [(r['side'],r['first'],r['last'],r['completed']) for r in progress]!=expected or raw['timing']!=progress
            or any(not math.isfinite(r[k]) or r[k]<0 for r in progress for k in ('input_s','projection_s','reference_s','covariance_s'))):
        raise ValueError('Unaccepted projected pilot terminal or coverage')
    values=vector(root/OUTPUTS[0],2*rows*n);prepared=prepare(data);offset=0;controls=0
    total=[[(F(0),F(0)) for _ in range(rows)] for _ in range(rows)]
    for side,first,last in chosen:
        width=last-first;y=[[[values[offset+2*(j*rows+i)+k] for k in (0,1)] for j in range(width)] for i in range(rows)];offset+=2*rows*width
        controls+=probe(y,side,inputs(data,prepared,side,first,first+1),data)
        cov=tile_covariance(data['executable'],y,timeout_s=30)
        for i in range(rows):
            for j in range(rows):total[i][j]=add(total[i][j],interval(cov[i][j]))
    cov=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
    if raw['covariance_intervals']!=cov or raw['projected_norms']!=covariance_norms(cov) or raw['exact_entry_controls']!=controls:
        raise ValueError('Different independently persisted projected covariance')
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),receipt=receipt,
        measured=raw,independent_persisted_column_checks=n,independent_exact_entry_controls=controls,
        outputs={name:identity(root/name) for name in OUTPUTS},full_space_norm_certified=False,physical_response_verified=False)


if __name__=='__main__':run(sys.argv[1])
