# Conservative-factor material pilot002 — corrected prospective admission

Admit ONE new saved-data attempt after corrected source
7c2996bf19d8034f9232c880a00405900d127394 / CI46362091409 completes SUCCESS.
The prior001 attempt stopped at a wrong N-report provenance layout requirement;
its root, recipe and failure record remain immutable. See
COARSE_FACTOR_MATERIAL_FAILURE001.md. This is a new prospective decision after
a demonstrated root-cause fix, not an automatic retry.

Fresh raw/coarse-factor-material-002 and coarse_factor_material002_result.json.
Scope and numerical calculations match the original pilot: complete BOTH-side
chosen C/Q/D0 factor scans, SAME64LEFT input columns, all134807 output states,
qualified native-summary/BA/E helpers and strict executable. Use N_context for
top-level factor/accepted-parent plus nested block matrix/inverse provenance.
No complete RIGHT inputs, full stream engine, native kernels or physical claim.

Keep the original overlap, finite arithmetic, coarse-factor dominance and
closure checks. Report restricted norms and all interval-width ratios; measure
factor scans, tile arithmetic and parent/final validation separately. This can
falsify the practical utility of the conservative factor bounds. It cannot by
itself certify complete norms or forecast full pipeline runtime.

Execute with `/usr/bin/time -l` outside Python, capturing stdout/stderr and exit
status. Preserve the outer timing log after success OR failure, so failure
before result serialization still has wall/RSS evidence. Recipe reports its
internal wall/process RSS as a separate scope. Copy the exact executed recipe
into the fresh root. Independently reconstruct saved closure and aggregates
before acceptance; do not overwrite or rerun002 on failure.

Recipe SHA256: 558ddafec3adb6dd4ae403666694ea329c8f0e3bb85193a032f8b464fe26042b

Only syntax compilation has run for this recipe. Corrected helper source has
1,025 local tests/704 Python compilations/moment replay PASS; its exact public
CI must be successful before use. No helper code changes accompany this
admission. All saved-analysis/validation/publication/model work costs extra;
native ledger36004.44660149794s/cap36500 unchanged, historical separate. One
low-memory job, Brave/Docker/OrbStack and unrelated processes untouched. Full
native1500s/proof3000s need a later measured value/budget decision; current
495.5533985020593s headroom is insufficient. Scientific goal remains incomplete.

```python
import hashlib,json,resource,subprocess,sys,time
from array import array
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins,require
from block_factor_readback import vector
from stream_inverse_action import column
from block_frobenius_enclosure import outward,sqrt_upper
from column_curvature_bound import column_lipschitz_upper
from joint_column_tile_proof import columns
from joint_summary_tile_enclosure import enclose
from joint_proof_stream import factors,report,merge,interval_executable,SOURCES,N_context
start=time.perf_counter();out=R/'coarse_factor_material002_result.json';root=R/'raw/coarse-factor-material-002'
assert not out.exists() and not root.exists()
ci=json.loads(subprocess.check_output(['gh','run','view','46362091409','--json','status,conclusion,headSha,url']))
assert ci['status']=='completed' and ci['conclusion']=='success' and ci['headSha']=='7c2996bf19d8034f9232c880a00405900d127394'
for name in SOURCES:assert subprocess.check_output(['git','show',ci['headSha']+':research/'+name])==(R/name).read_bytes()
root.mkdir();(root/'recipe.py').write_bytes(Path(__file__).read_bytes());timings={};pins={};parents={};top=[];t=time.perf_counter()
for stem,label,rawname in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json'),('native_cross_pilot_v2_001','material','native-cross-pilot-readback.json')]:
 paths=[R/(stem+s) for s in ('_manifest.json','_result.json')];top.extend(identity(p) for p in paths)
 m,r,pp=accepted(*paths,label,rawname);parents[label]=(m,r);merge(pins,pp)
names=['all_rounding_N001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_derivative_input001_result.json','occupation_curvature_input001_result.json','corrected_column001_result.json','corrected_defect_column001_result.json','interval_transport_defect_pilot001_result.json','column_tile_material001_result.json']
ns,h,g,raw,deriv,curv,oldba,olde,oldnative,previous=[report(R/name,pins) for name in names]
exeid=interval_executable(R/'interval_transport_defect_pilot001_validation.json',pins);exe=Path(exeid['path'])
ids=top+[identity(R/name) for name in (*names,*SOURCES,'interval_transport_defect_pilot001_validation.json','column_curvature_bound.py')]+[exeid,identity(root/'recipe.py')]
merge(pins,{item['path']:item for item in ids})
rm,rr=parents['resolvent'];jm,jr=parents['projection'];gm,gr=parents['gram'];pm,pr=parents['material']
assert rm['counts']==jm['counts']==gm['counts']==pm['counts']==deriv['counts']==curv['counts']==[66867,67940]
assert rm['rank']==jm['rank']==gm['rank']==pm['rank']==ns['rank']==curv['rank']==58
assert rm['temperature_kelvin']==pm['temperature_kelvin']==deriv['temperature_kelvin']==curv['temperature_kelvin']==2
assert deriv['beta']==curv['beta']==jm['beta'] and curv['derivative_is_uniform_over_all_real_gaps'] is True
assert ns['chosen_W_treated_as_exact'] is True and ns['exact_inverse_assumed'] is False and ns['U_equals_AQ_assumed'] is False
assert h['rows']==raw['rows']==g['g_rows']==58 and h['columns']==raw['columns']==g['g_columns']==64
assert oldba['input_columns']==olde['input_columns']==oldnative['input_columns']==previous['unique_input_columns']==64
assert oldba['complete_output_states']==olde['complete_output_states']==oldnative['complete_output_states']==134807
assert jm['stopat']==pr['measured']['completed_left_rows']==64
assert jm['parent_manifest']==str(R/'native_cross_pilot_v2_001_manifest.json')
compact=Path(rm['upath']).parent;statepath=compact/'compact-state.bin'
assert jm['statepath']==pm['statepath']==str(statepath) and jm['cpath']==pm['cpath']==rm['cpath']
assert gm['upath']==rm['upath']==str(Path(pm['compact'])/'compact-u.bin') and jm['qpath']==str(compact/'compact-q.bin')
assert deriv['inputs'][0]==curv['inputs'][0]==identity(statepath)
for component in (deriv,curv):
 item=component['payload'];assert identity(Path(item['path']))==item;merge(pins,{item['path']:item})
weight=pr['measured']['native_weight_error_bound'];assert weight['all_native_weights_compared']==134807 and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper']
assert epsilon==h['actual_native_weight_relative_error_upper']==g['actual_native_weight_relative_error_upper']==raw['actual_native_weight_relative_error_upper']
assert h['A_formation_errors_by_left_input']==g['A_formation_errors_by_left_input']==raw['A_formation_errors_by_left_input']
timings['parents_and_component_validation_s']=time.perf_counter()-t;t=time.perf_counter();rank,width,n=58,64,134807
state=vector(statepath,5*n);d0=vector(Path(rm['diagonal_path']),n);assert d0.tobytes()==state[4*n:5*n].tobytes()
ell=list(vector(Path(curv['payload']['path']),n)[:width])
def point(x):return [float(x),float(x)]
def exact_pair(x):return [outward(x,False),outward(x,True)]
def mat(flat,rows,cols):
 assert len(flat)==rows*cols
 return [[list(flat[j*rows+i]) for j in range(cols)] for i in range(rows)]
def chosen(path):
 require(pins,(path,));assert pins[str(path)]==identity(path)
 return mat([point(x) for x in vector(path,rank*rank)],rank,rank)
require(pins,(Path(rm['cpath']),Path(jm['qpath']),Path(rm['diagonal_path']),statepath))
N_context(ns,rm,R/'temperature_block_resolvent001_manifest.json',R/'temperature_block_resolvent001_result.json')
with Path(rm['cpath']).open('rb') as stream:cc=column(stream,rank*width)
cinput=[[exact_pair(F(cc[j*rank+k])*F(d0[j])) for j in range(width)] for k in range(rank)]
qd=[]
with Path(jm['qpath']).open('rb') as stream:
 for k in range(rank):
  stream.seek(8*k*n);q=column(stream,width);qd.append([exact_pair(F(q[j])*F(d0[j])) for j in range(width)])
w0=chosen(compact/'compact-w.bin');blocks=[]
for side in range(2):
 blocks.append(dict(w=chosen(Path(rm['cwd'])/f'block-{side+1}-inverse.bin'),n=mat(ns['blocks'][side]['N_intervals_fortran_order'],rank,rank),gram=mat(gr['measured']['blocks'][side]['gram_intervals_fortran_order'],rank,rank)))
pilot=Path(pm['cwd']);joint=Path(jm['cwd']);umax=[str(Path(gm['cwd'])/f'block-{side}-maxima.bin') for side in (1,2)]
require(pins,tuple(map(Path,umax)))
def native_tile(path):
 require(pins,(path,));assert identity(path)==pins[str(path)]
 with path.open('rb') as stream:flat=column(stream,rank*width)
 return [[flat[j*rank+k] for j in range(width)] for k in range(rank)]
centers=[native_tile(pilot/'cross-h.bin'),native_tile(pilot/'cross-g.bin'),native_tile(joint/'joint-p.bin')]
require(pins,(joint/'joint-amax.bin',joint/'joint-column-square.bin'))
amax=vector(joint/'joint-amax.bin',n)[:width];squares=vector(joint/'joint-column-square.bin',n)[:width]
dd=deriv['first64_LEFT_derivative_intervals']
timings['chosen_factor_and_native_tile_loading_s']=time.perf_counter()-t;t=time.perf_counter()
factor_data=dict(counts=rm['counts'],rank=rank,paths=dict(c=rm['cpath'],q=jm['qpath']),umax=umax,weight_error=epsilon)
bounds=factors(factor_data,state[3*n:4*n],d0)
timings['complete_both_side_factor_scan_s']=time.perf_counter()-t;t=time.perf_counter()
for label,oldmax,olderr in [('h',h['right_native_CD_row_maxima'],h['right_CD_formation_errors']),('p',raw['right_native_QD_row_maxima'],raw['right_QD_formation_errors'])]:
 assert all(a>=b for a,b in zip(bounds[1]['factor_maxima'][label],oldmax))
 assert all(a>=b for a,b in zip(bounds[1]['factor_errors'][label],olderr))
summary=enclose(*centers,amax,squares,**bounds[1])
timings['coarse_summary_64_columns_s']=time.perf_counter()-t;t=time.perf_counter()
base=columns(exe,0,summary['projections']['h'],summary['projections']['g'],summary['projections']['p'],summary['column_square_intervals'],cinput,qd,dd,w0,blocks,timeout_s=30)
timings['coarse_proof_64_columns_s']=time.perf_counter()-t;t=time.perf_counter()
widths={}
def measure(label,new,old):
 assert len(new)==len(old)
 assert all(max(a[0],b[0])<=min(a[1],b[1]) for a,b in zip(new,old))
 nw=max(F(b)-F(a) for a,b in new);ow=max(F(b)-F(a) for a,b in old)
 widths[label]=dict(max_width_new=outward(nw,True),max_width_reference=outward(ow,True),max_width_ratio=outward(nw/ow,True) if ow else None)
for label,reference,key in [('h',h,'h_intervals_fortran_order'),('g',g,'g_intervals_fortran_order'),('p',raw,'raw_projection_intervals_fortran_order')]:
 measure(label,[summary['projections'][label][k][j] for j in range(width) for k in range(rank)],reference[key])
for label,reference in [('preconditioned',oldba),('defect',olde)]:
 measure(label,base[label+'_column_squares'],reference['column_square_intervals'])
 for actual,prior in zip(base[label+'_block_squares'],reference['block_square_intervals']):assert all(max(a[0],b[0])<=min(a[1],b[1]) for a,b in zip(actual,prior))
measure('defect_previous_accelerated',base['defect_column_squares'],previous['proof']['defect_column_squares'])
assert summary['A_formation_errors']==h['A_formation_errors_by_left_input']
assert array('d',[v for p in summary['column_square_intervals'] for v in p]).tobytes()==array('d',[v for p in raw['column_square_intervals'] for v in p]).tobytes()
timings['overlap_and_widening_checks_s']=time.perf_counter()-t;t=time.perf_counter()
check_pins(dict(files=list(pins.values())));timings['final_complete_closure_recheck_s']=time.perf_counter()-t
result=dict(source_ci=ci,executable=exeid,recipe=identity(root/'recipe.py'),unique_input_columns=64,complete_output_states=n,input_side=0,complete_both_side_factor_scan=True,factor_bounds=bounds,summary=summary,proof=base,width_comparisons=widths,all_frozen_block_and_column_intervals_overlap=True,coarse_RIGHT_factor_maxima_and_errors_not_smaller_than_qualified_pilot=True,restricted_defect_frobenius_upper=sqrt_upper(outward(sum(F(x[1]) for x in base['defect_column_squares']),True)),maximum_preconditioned_column_norm_upper=max(sqrt_upper(x[1]) for x in base['preconditioned_column_squares']),restricted_nonlinear_bound_from_64_inputs=column_lipschitz_upper([x[1] for x in base['preconditioned_column_squares']],ell),timings=timings,wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,checked_parent_pins=len(pins),closure_sha256=hashlib.sha256(json.dumps(pins,sort_keys=True,separators=(',',':')).encode()).hexdigest(),inputs=ids,new_material_kernel_calls=0,full_input_coverage=False,full_space_norm_certified=False,nonlinear_operator_K_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False)
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('proof','summary','factor_bounds','inputs')},indent=2))
```
