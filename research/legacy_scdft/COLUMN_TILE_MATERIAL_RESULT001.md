# Material column proof001 — accepted pilot and bounded batching check

The admitted saved-data replay passed after public276b9fa and exact numerical
source195a330/CI46357326858SUCCESS. Fresh raw/column-tile-material-001;
session80895terminal0. It used the accepted strict interval executable, not a
new kernel build/sweep. All inputs/outputs and prior accepted artifacts preserved.

Both preconditioned BA and corrected-defect E signed output-block/combined
column intervals overlap their frozen accepted reports; E also overlaps the
prior accelerated pilot. The restricted corrected-defect Frobenius upper is
0.10630653867471297, maximum BA column norm upper0.06125394600309459 and
restricted nonlinear bound1450.7475554104722. These cover only64LEFTinput
coordinates with all134807outputs. They are not global q0/K/root certificates.
Applying W0 natively with outward endpoints changes interval widths slightly;
this does not change the explicit chosen mathematical Bnew or derivative.

## Measured work and batching

- Parent/component validation11.951246083248407s.
- Chosen factor/tile setup0.09034116705879569s.
- BA plus E proof for64columns0.7419380829669535s.
- BA plus E proof for256replicated records2.586236917413771s.
- Reference/replication checks0.0009352909401059151s.
- Final closure recheck3.462124540936202s.

Total19.497999624814838s including CI/source preflight/unpartitioned setup;
peak77430784B (73.84MiB). The256record tile repeats those same64columns four
times. EVERY repeated quarter's signed/combined outputs is binary64byte-equal
the64column result. There are still only64unique scientific input columns.
This tests tile-width invariance and measures batching; it adds no actual RIGHT
input coverage or new physical observations. It is not an isolated timing or
full-pipeline forecast. Complete factor scans, both material orientations,
full-owner IO/aggregation, any projected norm refinement and acceptance remain
outside this measured tile cost.

## Verification and limits

3653parent/component identities validated and rechecked; full closure digest
recorded. Independent persisted postcheck reconstructs all3653pins/digest, checks
all128combined signed-block sums, and independently checks squared Frobenius and
curvature bounds. Postcheck10.909913042094558s extra. It verifies the persisted64
column result; the replicated outputs were checked by the recorded executed
recipe and were not independently rerun/persisted as a second scientific result.
Public column_tile_material001_result.json and column_tile_material001_validation.json
retain evidence, scope, exact source/executable/recipe IDs and phase costs.

No numerical-source change from195a330:1015local testsPASS209.376s,
702compile/momentPASS and exact-source publicCI SUCCESS; git diff --check PASS.
No redundant fullsuite repeated for result/docs. All replay/postcheck/serialization/
publication/model costs extra; new material kernels0, native ledger unchanged
36004.44660149794s/cap36500s, historical separate. No cap increase or owned job/
watcher left, and unrelated Brave/Docker/OrbStack processes untouched.

The next remaining implementation is a full streamed proof owner: reconstruct
context/factor bounds once, process complete orientation-specific summary tiles,
accumulate complete norm/curvature bounds, and revalidate before adoption.
Its full cost and the complete native sweep need a prospective value/budget
admission together. This pilot removes an unmeasured tile-calculation obstacle;
it does not establish complete norms, physical functional/current validity,
other temperatures/grids or a rights-cleared public cold start. Scientific goal
remains incomplete.

## Exact executed analysis recipe

Paths are as executed; existing accepted local inputs are required. Preserve
fixed001 outputs/root; reproduction needs new versioned names. This is not a
rights-cleared public cold-start package.

```python
import hashlib,json,resource,subprocess,sys,time
from array import array
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from stream_inverse_action import column
from block_frobenius_enclosure import outward,sqrt_upper
from column_curvature_bound import column_lipschitz_upper
from joint_column_tile_proof import columns
start=time.perf_counter();out=R/'column_tile_material001_result.json';root=R/'raw/column-tile-material-001'
assert not out.exists() and not root.exists()
ci=json.loads(subprocess.check_output(['gh','run','view','46357326858','--json','status,conclusion,headSha,url']))
assert ci['status']=='completed' and ci['conclusion']=='success' and ci['headSha']=='195a3300ac22f7cd6dbcaebf5cdf0990ddf3271b'
sources=['joint_column_tile_proof.py','interval_tile_transport.py','interval_tile_product.c']
for name in sources:assert subprocess.check_output(['git','show',ci['headSha']+':research/'+name])==(R/name).read_bytes()
exeid=json.loads((R/'interval_transport_defect_pilot001_validation.json').read_text())['terminal']['executable'];exe=Path(exeid['path']);assert identity(exe)==exeid
root.mkdir();(root/'recipe.py').write_bytes(Path(__file__).read_bytes());timings={};pins={};parents={};top=[];t=time.perf_counter()
for stem,label,rawname in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json')]:
 paths=[R/(stem+s) for s in ('_manifest.json','_result.json')];top.extend(identity(p) for p in paths)
 m,r,pp=accepted(*paths,label,rawname);parents[label]=(m,r)
 for path,item in pp.items():
  assert path not in pins or pins[path]==item
  pins[path]=item
names=['all_rounding_N001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_derivative_input001_result.json','occupation_curvature_input001_result.json','corrected_column001_result.json','corrected_defect_column001_result.json','interval_transport_defect_pilot001_result.json']
data=[json.loads((R/name).read_text()) for name in names];ns,h,g,raw,deriv,curv,oldba,olde,oldnative=data
ids=top+[identity(R/name) for name in (*names,*sources)]+[exeid,identity(root/'recipe.py')]
for d in data:
 for key in ('inputs','sources','archived_source_evidence'):
  for item in d.get(key,[]):
   assert identity(Path(item['path']))==item
   assert item['path'] not in pins or pins[item['path']]==item
   pins[item['path']]=item
rm,rr=parents['resolvent'];jm,jr=parents['projection'];gm,gr=parents['gram']
assert rm['counts']==jm['counts']==gm['counts']==deriv['counts']==curv['counts']==[66867,67940]
assert rm['rank']==jm['rank']==gm['rank']==58 and rm['temperature_kelvin']==2
assert h['rows']==raw['rows']==g['g_rows']==58 and h['columns']==raw['columns']==g['g_columns']==64
assert h['actual_native_weight_relative_error_upper']==g['actual_native_weight_relative_error_upper']==raw['actual_native_weight_relative_error_upper']
assert h['A_formation_errors_by_left_input']==g['A_formation_errors_by_left_input']==raw['A_formation_errors_by_left_input']
assert oldba['input_columns']==olde['input_columns']==oldnative['input_columns']==64
assert oldba['complete_output_states']==olde['complete_output_states']==oldnative['complete_output_states']==134807
timings['parents_and_component_validation_s']=time.perf_counter()-t;t=time.perf_counter();rank,width,n=58,64,134807
compact=Path(rm['upath']).parent;statepath=compact/'compact-state.bin'
assert jm['statepath']==str(statepath) and jm['cpath']==rm['cpath'] and gm['upath']==rm['upath'] and jm['qpath']==str(compact/'compact-q.bin')
state=vector(statepath,5*n);d0=vector(Path(rm['diagonal_path']),n);assert d0.tobytes()==state[4*n:5*n].tobytes()
assert deriv['inputs'][0]==identity(statepath)
for item in (deriv['payload'],curv['payload']):assert identity(Path(item['path']))==item
ell=list(vector(Path(curv['payload']['path']),n)[:width])
def point(x):return [float(x),float(x)]
def exact_pair(x):return [outward(x,False),outward(x,True)]
def mat(flat,rows,cols):
 assert len(flat)==rows*cols
 return [[list(flat[j*rows+i]) for j in range(cols)] for i in range(rows)]
def chosen(path):
 assert pins[str(path)]==identity(path)
 return mat([point(x) for x in vector(path,rank*rank)],rank,rank)
assert pins[str(Path(rm['cpath']))]==identity(Path(rm['cpath']))
with Path(rm['cpath']).open('rb') as stream:cc=column(stream,rank*width)
cinput=[[exact_pair(F(cc[j*rank+k])*F(d0[j])) for j in range(width)] for k in range(rank)]
qpath=compact/'compact-q.bin';assert pins[str(qpath)]==identity(qpath);qd=[]
with qpath.open('rb') as stream:
 for k in range(rank):
  stream.seek(8*k*n);q=column(stream,width);qd.append([exact_pair(F(q[j])*F(d0[j])) for j in range(width)])
w0=chosen(compact/'compact-w.bin');blocks=[]
for side in range(2):
 blocks.append(dict(w=chosen(Path(rm['cwd'])/f'block-{side+1}-inverse.bin'),
  n=mat(ns['blocks'][side]['N_intervals_fortran_order'],rank,rank),
  gram=mat(gr['measured']['blocks'][side]['gram_intervals_fortran_order'],rank,rank)))
hh=mat(h['h_intervals_fortran_order'],rank,width);gg=mat(g['g_intervals_fortran_order'],rank,width)
pp=mat(raw['raw_projection_intervals_fortran_order'],rank,width);sq=raw['column_square_intervals'];dd=deriv['first64_LEFT_derivative_intervals']
timings['chosen_factor_and_tile_setup_s']=time.perf_counter()-t;t=time.perf_counter()
base=columns(exe,0,hh,gg,pp,sq,cinput,qd,dd,w0,blocks,timeout_s=30)
timings['proof_64_columns_s']=time.perf_counter()-t;t=time.perf_counter()
rep=lambda m:[row*4 for row in m]
wide=columns(exe,0,rep(hh),rep(gg),rep(pp),sq*4,rep(cinput),rep(qd),dd*4,w0,blocks,timeout_s=30)
timings['proof_256_replicated_columns_s']=time.perf_counter()-t;t=time.perf_counter()
def binary(value):
 def flat(x):
  if isinstance(x,list):
   for y in x:yield from flat(y)
  else:yield float(x)
 return array('d',flat(value)).tobytes()
for label in ('preconditioned','defect'):
 for quarter in range(4):
  assert binary(wide[label+'_column_squares'][quarter*64:(quarter+1)*64])==binary(base[label+'_column_squares'])
  for side in range(2):assert binary(wide[label+'_block_squares'][side][quarter*64:(quarter+1)*64])==binary(base[label+'_block_squares'][side])
for label,reference in [('preconditioned',oldba),('defect',olde),('defect',oldnative)]:
 for a,b in zip(base[label+'_column_squares'],reference['column_square_intervals']):assert max(a[0],b[0])<=min(a[1],b[1])
 for actual,prior in zip(base[label+'_block_squares'],reference['block_square_intervals']):
  for a,b in zip(actual,prior):assert max(a[0],b[0])<=min(a[1],b[1])
timings['reference_and_replicated_batch_checks_s']=time.perf_counter()-t;t=time.perf_counter()
check_pins(dict(files=list(pins.values())));check_pins(dict(files=ids));timings['final_complete_closure_recheck_s']=time.perf_counter()-t
result=dict(source_ci=ci,executable=exeid,recipe=identity(root/'recipe.py'),unique_input_columns=64,replicated_input_records=256,complete_output_states=n,input_side=0,proof=base,replicated_all_block_and_combined_outputs_binary_equal=True,all_frozen_block_and_column_intervals_overlap=True,restricted_defect_frobenius_upper=sqrt_upper(outward(sum(F(x[1]) for x in base['defect_column_squares']),True)),maximum_preconditioned_column_norm_upper=max(sqrt_upper(x[1]) for x in base['preconditioned_column_squares']),restricted_nonlinear_bound_from_64_inputs=column_lipschitz_upper([x[1] for x in base['preconditioned_column_squares']],ell),timings=timings,wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,checked_parent_pins=len(pins),closure_sha256=hashlib.sha256(json.dumps(pins,sort_keys=True,separators=(',',':')).encode()).hexdigest(),inputs=ids,new_material_kernel_calls=0,full_input_coverage=False,full_space_norm_certified=False,nonlinear_operator_K_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False)
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('proof','inputs')},indent=2))
```
