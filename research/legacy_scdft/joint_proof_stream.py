"""Own bounded complete stored-kernel column proof; no physical/root adoption."""
from array import array
from fractions import Fraction as F
import json
import math
from pathlib import Path
import shutil
import sys
import time

from block_factor_readback import vector
from block_frobenius_enclosure import outward,sqrt_upper
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from gram_dot_enclosure import radius
from inverse_material_run import check_pins,identity,require
from joint_column_tile_proof import columns
from joint_summary_tile_enclosure import enclose
from stream_inverse_action import column
import temperature_native_joint_full as native

R=Path(__file__).resolve().parent
SECONDS=3000
PARENTS=('native_manifest','native_result','resolvent_manifest','resolvent_result','gram_manifest','gram_result',
         'N_report','derivative_report','curvature_report','executable_report')
SOURCES=('joint_proof_stream.py','joint_column_tile_proof.py','joint_summary_tile_enclosure.py',
 'interval_tile_transport.py','interval_tile_product.c','block_frobenius_enclosure.py',
 'contraction_summary_enclosure.py','gram_dot_enclosure.py','stored_kernel_normalization_error.py',
 'block_factor_readback.py','stream_inverse_action.py','macos_native_guard_v2.py')
OUTPUTS=('proof-column-bounds.bin','proof-progress.jsonl','proof-result.json')


def merge(pins,other):
    for key,item in other.items():
        if key in pins and pins[key]!=item:raise ValueError('Conflicting stream proof input')
        pins[key]=item


def reserve(before,cap):
    if (any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (before,cap))
            or before<0 or cap>360000 or before+SECONDS>cap):
        raise ValueError('Whole proof guard requires prospective budget reservation')


def report(path,pins):
    path=Path(path).absolute();data=json.loads(path.read_text());merge(pins,{str(path):identity(path)})
    for key in ('inputs','sources','archived_source_evidence'):
        for item in data.get(key,[]):
            if identity(Path(item['path']))!=item:raise ValueError('Changed proof component input')
            merge(pins,{item['path']:item})
    source=data.get('source',[])
    for item in ([source] if isinstance(source,dict) else source):
        if identity(Path(item['path']))!=item:raise ValueError('Changed proof component source')
        merge(pins,{item['path']:item})
    return data


def interval_executable(path,pins):
    record=report(path,pins);build=record['build'];terminal=record['terminal'];exe=terminal['executable']
    flags=['-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
           str(R/'interval_tile_product.c'),'-lm','-o',exe['path']]
    if (terminal['exit']!=0 or terminal['source_ci']!=build['source_ci']
            or build['source_ci']['conclusion']!='success' or build['source']!=identity(R/'interval_tile_product.c')
            or build['executable']!=exe or build['compile_command'][1:]!=flags
            or identity(Path(exe['path']))!=exe):
        raise ValueError('Unqualified strict interval executable')
    merge(pins,{exe['path']:exe})
    return exe


def N_context(ns,rm,manifest,result):
    """Bind N's top-level factors/parent and per-block chosen matrices."""
    inputs={item['path']:item for item in ns['inputs']}
    require(inputs,tuple(Path(rm[k]) for k in ('upath','cpath','diagonal_path'))+
            (Path(manifest).absolute(),Path(result).absolute()))
    if len(ns['blocks'])!=2:raise ValueError('Two N output blocks required')
    root=Path(rm['cwd'])
    for side,block in enumerate(ns['blocks'],1):
        if block['side']!=side or block['states']!=rm['counts'][side-1]:
            raise ValueError('Different N output block ordering')
        require({item['path']:item for item in block['inputs']},
                (root/f'block-{side}-matrix.bin',root/f'block-{side}-inverse.bin'))


def parents(native_manifest,native_result,resolvent_manifest,resolvent_result,gram_manifest,gram_result,
            N_report,derivative_report,curvature_report,executable_report):
    fm,fr,pins=accepted(native_manifest,native_result,'material','native-joint-full-readback.json')
    frozen=native.parents(*(fm[k] for k in native.PARENTS))
    if (any(fm[k]!=v for k,v in frozen.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in frozen['pins'].items())
            or fr.get('independent_persisted_recheck') is not True or fr.get('source_ci')!=fm.get('source_ci')
            or fm['source_ci']['conclusion']!='success' or fr['measured']['complete_summaries'] is not True
            or fr['measured']['completed_left_rows']!=fm['counts'][0]
            or fr['measured']['all_projection_entries_finite']!=3*fm['rank']*sum(fm['counts'])):
        raise ValueError('Unaccepted complete native proof parent')
    rm,rr,rpins=accepted(resolvent_manifest,resolvent_result,'resolvent','block-resolvent-readback.json')
    gm,gr,gpins=accepted(gram_manifest,gram_result,'gram','original-u-gram-readback.json')
    merge(pins,rpins);merge(pins,gpins)
    if (rm['counts']!=fm['counts'] or gm['counts']!=fm['counts'] or rm['rank']!=fm['rank'] or gm['rank']!=fm['rank']
            or rm['upath']!=fm['upath'] or gm['upath']!=fm['upath'] or rm['cpath']!=fm['cpath']
            or rm['temperature_kelvin']!=2 or gr['measured']['input_factor_treated_as_exact_binary64'] is not True):
        raise ValueError('Different complete proof factor context')
    ns=report(N_report,pins);deriv=report(derivative_report,pins);curv=report(curvature_report,pins)
    if (ns['rank']!=fm['rank'] or ns['chosen_W_treated_as_exact'] is not True
            or ns['exact_inverse_assumed'] is not False or ns['U_equals_AQ_assumed'] is not False
            or deriv['counts']!=fm['counts'] or curv['counts']!=fm['counts'] or curv['rank']!=fm['rank']
            or deriv['beta']!=fm['beta'] or curv['beta']!=fm['beta']
            or deriv['temperature_kelvin']!=2 or curv['temperature_kelvin']!=2
            or deriv['inputs'][0]!=identity(Path(fm['statepath']))
            or curv['inputs'][0]!=identity(Path(fm['statepath']))
            or curv['derivative_is_uniform_over_all_real_gaps'] is not True):
        raise ValueError('Different complete derivative/N context')
    for component in (deriv,curv):
        item=component['payload']
        if identity(Path(item['path']))!=item:raise ValueError('Changed derivative/curvature payload')
        merge(pins,{item['path']:item})
    exe=interval_executable(executable_report,pins)
    root=Path(fm['cwd']);res=Path(rm['cwd']);compact=Path(fm['upath']).parent;rank=fm['rank']
    wpaths=[str(res/f'block-{i}-inverse.bin') for i in (1,2)]
    required=[Path(rm['diagonal_path']),compact/'compact-w.bin',*(Path(p) for p in wpaths)]
    require(pins,required)
    N_context(ns,rm,resolvent_manifest,resolvent_result)
    weight=fr['measured']['native_weight_error_bound'];n=sum(fm['counts'])
    if weight['all_native_weights_compared']!=n or weight['reference_zero_lower_count']!=0:
        raise ValueError('Incomplete native weight proof')
    point=lambda path:[[ [v,v] for v in row] for row in matrix_file(path,rank)]
    blocks=[dict(w=point(p),n=unpack(ns['blocks'][s]['N_intervals_fortran_order'],rank,rank),
                 gram=unpack(gr['measured']['blocks'][s]['gram_intervals_fortran_order'],rank,rank)) for s,p in enumerate(wpaths)]
    paths=dict(state=fm['statepath'],c=fm['cpath'],q=fm['qpath'],d0=rm['diagonal_path'],
               derivative=deriv['payload']['path'],curvature=curv['payload']['path'],
               **{label:str(root/f'cross-{label}.bin') for label in ('h','g','p','amax','column-square')})
    umax=[str(Path(gm['cwd'])/f'block-{i}-maxima.bin') for i in (1,2)]
    require(pins,(*(Path(p) for p in paths.values()),*(Path(p) for p in umax)))
    return dict(counts=fm['counts'],rank=rank,paths=paths,umax=umax,blocks=blocks,
                w0=point(compact/'compact-w.bin'),executable=exe['path'],
                weight_error=weight['maximum_relative_error_upper'],pins=pins)


def unpack(flat,rows,cols):
    if len(flat)!=rows*cols:raise ValueError('Different proof matrix shape')
    return [[flat[j*rows+i] for j in range(cols)] for i in range(rows)]


def matrix_file(path,rank):return unpack(vector(Path(path),rank*rank),rank,rank)


def factors(data,z,d0):
    """Conservative native CD0/QD0 maxima, without assuming host product equality."""
    counts=data['counts'];rank=data['rank'];n=sum(counts);cm=[[0.]*rank for _ in counts];qm=[[0.]*rank for _ in counts]
    with Path(data['paths']['c']).open('rb') as stream:
        for side,count in enumerate(counts):
            for _ in range(count):
                for k,value in enumerate(column(stream,rank)):cm[side][k]=max(cm[side][k],abs(value))
        if stream.read(1):raise ValueError('Trailing chosen C data')
    with Path(data['paths']['q']).open('rb') as stream:
        for k in range(rank):
            for side,count in enumerate(counts):qm[side][k]=max(map(abs,column(stream,count)))
        if stream.read(1):raise ValueError('Trailing chosen Q data')
    result=[];first=0
    for side,count in enumerate(counts):
        last=first+count;maximum=max(d0[first:last]);umax=list(vector(Path(data['umax'][side]),rank))
        if min(umax)<0:raise ValueError('Negative original-U maxima')
        maxima=dict(g=umax);errors=dict(g=[0.]*rank)
        for label,values in (('h',cm[side]),('p',qm[side])):
            errors[label]=[outward(radius(1,value,maximum),True) for value in values]
            maxima[label]=[outward(F(value)*F(maximum)+F(error),True) for value,error in zip(values,errors[label])]
        result.append(dict(count=count,denominator_min=outward(1+F(min(z[first:last])),False),
            weight_relative_error=data['weight_error'],factor_maxima=maxima,factor_errors=errors));first=last
    return result


def engine(data,root,tile=256):
    """Compute every column exactly once; caller binds and rechecks provenance."""
    if isinstance(tile,bool) or not isinstance(tile,int) or not 1<=tile<=256:raise ValueError('Bounded proof tile required')
    counts=data['counts'];rank=data['rank']
    if len(counts)!=2 or any(isinstance(x,bool) or not isinstance(x,int) or x<1 for x in counts) or not 1<=rank<=64:
        raise ValueError('Invalid complete proof dimensions')
    root=Path(root);paths={key:Path(value) for key,value in data['paths'].items()};n=sum(counts)
    if any((root/name).exists() for name in OUTPUTS):raise ValueError('Fresh proof outputs required')
    sizes=dict(state=5*n,c=rank*n,q=rank*n,d0=n,derivative=2*n,curvature=n,h=rank*n,g=rank*n,p=rank*n,amax=n,**{'column-square':n})
    if any(paths[k].stat().st_size!=8*size for k,size in sizes.items()):raise ValueError('Stale complete proof payload shape')
    state=vector(paths['state'],5*n);z=state[3*n:4*n];d0=state[4*n:];del state
    if d0.tobytes()!=vector(paths['d0'],n).tobytes() or min(d0)<0 or min(z)<=-1:raise ValueError('Different chosen D0/state')
    derivative=vector(paths['derivative'],2*n);ell=vector(paths['curvature'],n)
    if min(ell)<0 or any(a>b for a,b in zip(derivative[:n],derivative[n:])):raise ValueError('Invalid derivative/curvature bounds')
    bounds=factors(data,z,d0);del z
    # O(1) aggregate storage and a constant number of bounded resident tiles.
    totals={key:[F(0),F(0)] for key in ('preconditioned','defect')};k2=F(0);seen=0;tiles=0;began=time.perf_counter()
    from contextlib import ExitStack
    with ExitStack() as stack:
        streams={key:stack.enter_context(paths[key].open('rb')) for key in ('h','g','p','c','q','amax','column-square')}
        payload=stack.enter_context((root/OUTPUTS[0]).open('xb'));progress=stack.enter_context((root/OUTPUTS[1]).open('x'))
        for side,count in enumerate(counts):
            start=sum(counts[:side]);stop=start+count
            for first in range(start,stop,tile):
                last=min(stop,first+tile);width=last-first
                def read(key,multiple=1):
                    streams[key].seek(8*first*multiple);return column(streams[key],width*multiple)
                centers=[unpack(read(key,rank),rank,width) for key in ('h','g','p')]
                summary=enclose(*centers,read('amax'),read('column-square'),**bounds[1-side])
                cc=read('c',rank);cinput=[[ [outward(F(cc[j*rank+k])*F(d0[first+j]),up) for up in (False,True)] for j in range(width)] for k in range(rank)]
                qd=[]
                for k in range(rank):
                    streams['q'].seek(8*(k*n+first));q=column(streams['q'],width)
                    qd.append([[outward(F(q[j])*F(d0[first+j]),up) for up in (False,True)] for j in range(width)])
                d=[[derivative[j],derivative[n+j]] for j in range(first,last)];p=summary['projections']
                result=columns(data['executable'],side,p['h'],p['g'],p['p'],summary['column_square_intervals'],
                               cinput,qd,d,data['w0'],data['blocks'],timeout_s=30)
                values=[]
                for j in range(width):
                    for key in totals:
                        lo,hi=result[key+'_column_squares'][j];totals[key][0]+=F(lo);totals[key][1]+=F(hi);values.extend((lo,hi))
                    k2=max(k2,F(ell[first+j])**2*F(result['preconditioned_column_squares'][j][1]))
                array('d',values).tofile(payload);seen+=width;tiles+=1
                progress.write(json.dumps(dict(side=side,first=first,last=last,completed=seen,wall_s=time.perf_counter()-began))+'\n');progress.flush()
    if seen!=n or (root/OUTPUTS[0]).stat().st_size!=32*n:raise ValueError('Incomplete proof input coverage')
    return dict(completed_input_columns=seen,tiles=tiles,column_order='LEFT then RIGHT; BA lower/upper, E lower/upper',
        squared_frobenius_intervals={key:[outward(v,up) for v,up in zip(pair,(False,True))] for key,pair in totals.items()},
        stored_kernel_defect_operator_upper=sqrt_upper(outward(totals['defect'][1],True)),
        stored_kernel_nonlinear_upper=sqrt_upper(outward(k2,True)),complete_stored_kernel_operator_bounds=True,
        kernel_construction_error_enclosed=False,conditioned_equilibrium_verified=False,physical_response_verified=False)


def stage(*arguments,native_total_before_s,native_cap_s):
    reserve(native_total_before_s,native_cap_s)
    *parent_paths,destination=arguments
    if len(parent_paths)!=len(PARENTS):raise ValueError('Explicit complete proof parents required')
    root=Path(destination).absolute()
    if root.exists():raise ValueError('Fresh proof root required')
    data=parents(*parent_paths);pins=dict(data['pins']);sources=[R/name for name in SOURCES]
    merge(pins,{str(path):identity(path) for path in (*map(lambda p:Path(p).absolute(),parent_paths),*sources,Path(sys.executable).resolve())})
    root.mkdir(parents=True);shutil.copy2(data['executable'],root/'interval-proof.x')
    merge(pins,{str(root/'interval-proof.x'):identity(root/'interval-proof.x')})
    m={k:v for k,v in data.items() if k!='pins'};m.update(dict(zip(PARENTS,map(lambda p:str(Path(p).absolute()),parent_paths))))
    m.update(cwd=str(root),command=[str(Path(sys.executable).resolve()),str(R/'joint_proof_stream.py'),str(root/'run-manifest.json')],
        files=list(pins.values()),guard_seconds=SECONDS,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(R/'macos_native_guard_v2.py'),new_native_total_before_s=native_total_before_s,
        admitted_native_cap_s=native_cap_s)
    check_pins(m);(root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def context(manifest):
    mp=Path(manifest).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
    reserve(m['new_native_total_before_s'],m['admitted_native_cap_s']);data=parents(*(m[k] for k in PARENTS))
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes() or any(m[k]!=v for k,v in data.items() if k!='pins')
            or any(pins.get(k)!=v for k,v in data['pins'].items()) or m['guard_seconds']!=SECONDS
            or m['launch_normal_seconds']!=120 or m['group_rss_cap_bytes']!=3221225472
            or m['guard_source_sha256']!=digest(R/'macos_native_guard_v2.py')
            or m['command']!=[str(Path(sys.executable).resolve()),str(R/'joint_proof_stream.py'),str(root/'run-manifest.json')]):
        raise ValueError('Different complete proof context/limits')
    require(pins,(*(R/name for name in SOURCES),root/'interval-proof.x'))
    if digest(root/'interval-proof.x')!=digest(Path(data['executable'])):raise ValueError('Changed proof executable copy')
    data['executable']=str(root/'interval-proof.x')
    return mp,m,root,data,pins


def run(manifest):
    mp,m,root,data,pins=context(manifest)
    before=digest(mp);result=engine(data,root);check_pins(m)
    if digest(mp)!=before:raise ValueError("Changed proof manifest during computation")
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),verified_input_count=len(pins))
    (root/'proof-result.json').write_text(json.dumps(result,indent=2)+'\n');print('COMPLETE_STORED_KERNEL_COLUMN_PROOF',result['completed_input_columns'])
    return result


def analyze(manifest):
    mp,m,root,data,pins=context(manifest);raw=json.loads((root/'proof-result.json').read_text());n=sum(data['counts'])
    receipt=json.loads((root/'results/proof/receipt.json').read_text())
    if (receipt['status']!='PASS' or receipt['exit']!=0 or receipt['error'] is not None
            or receipt['command']!=m['command'] or receipt['cwd']!=m['cwd']
            or receipt['guard_source_sha256']!=m['guard_source_sha256'] or receipt['continuous_deadline_s']!=SECONDS
            or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<SECONDS
            or any(not 0<=receipt[k]<=m['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'
            or (root/'results/proof/console.log').read_text().splitlines()!=['COMPLETE_STORED_KERNEL_COLUMN_PROOF '+str(n)]
            or raw['completed_input_columns']!=n or raw['manifest_sha256']!=digest(mp)
            or raw['terminal_guard_pass'] is not False or raw['inputs_unchanged'] is not True
            or raw['complete_stored_kernel_operator_bounds'] is not True):
        raise ValueError('Unaccepted terminal complete proof')
    expected=[];seen=0
    for side,count in enumerate(data['counts']):
        start=sum(data['counts'][:side])
        for first in range(start,start+count,256):
            last=min(first+256,start+count);seen+=last-first
            expected.append((side,first,last,seen))
    progress=[json.loads(line) for line in (root/'proof-progress.jsonl').read_text().splitlines()]
    if ([(row['side'],row['first'],row['last'],row['completed']) for row in progress]!=expected
            or raw['tiles']!=len(expected) or any(not math.isfinite(row['wall_s']) or row['wall_s']<0 for row in progress)
            or any(b['wall_s']<a['wall_s'] for a,b in zip(progress,progress[1:]))):
        raise ValueError('Incomplete proof progress')
    values=vector(root/'proof-column-bounds.bin',4*n);ell=vector(Path(data['paths']['curvature']),n)
    totals={key:[F(0),F(0)] for key in ('preconditioned','defect')};k2=F(0)
    for j in range(n):
        for offset,key in enumerate(totals):
            lo,hi=values[4*j+2*offset:4*j+2*offset+2]
            if not 0<=lo<=hi:raise ValueError('Invalid complete column bounds')
            totals[key][0]+=F(lo);totals[key][1]+=F(hi)
        k2=max(k2,F(ell[j])**2*F(values[4*j+1]))
    squared={key:[outward(v,up) for v,up in zip(pair,(False,True))] for key,pair in totals.items()}
    if (squared!=raw['squared_frobenius_intervals']
            or sqrt_upper(outward(totals['defect'][1],True))!=raw['stored_kernel_defect_operator_upper']
            or sqrt_upper(outward(k2,True))!=raw['stored_kernel_nonlinear_upper']):
        raise ValueError('Different persisted complete proof aggregate')
    check_pins(m)
    return dict(terminal_guard_pass=True,inputs_unchanged=True,manifest_sha256=digest(mp),receipt=receipt,
                measured=raw,independent_persisted_column_checks=n,
                outputs={name:identity(root/name) for name in OUTPUTS},
                conditioned_equilibrium_verified=False,physical_response_verified=False)


if __name__=='__main__':run(sys.argv[1])
