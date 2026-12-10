# Stored RIGHT small-system and corrected visited cross enclosure001

## Result and scientific scope

The earlier restricted cross calculation was a point screen. This checkpoint
combines independently justified stored-factor H/G/Gram/raw intervals, including
normalization and CD rounding, with a small-system M enclosure and the ACTUALLY
stored inverse W. It retains I-WM; it never substitutes an exact inverse.

- RIGHT M=I-C_RIGHT*storedD_RIGHT*storedU_RIGHT: all3364entries enclosed under
  the stated native arithmetic model. Maximum entry error upper3.941069360075715e-09.
- All3364entries of I-storedW*M enclosed by exact rational interval products;
  infinity-norm upper2.2474903388163394e-07<1. Stored W is an exact matrix in this
  conditional target, not a claim about an exact numerical inverse.
- Corrected RIGHT-output / first64LEFT-input cross squared Frobenius interval
  [0.011300981771512742,0.011301043161263034]; outward square-root upper
  0.10630636463195905. Earlier point square~0.011301012466 is inside.
- Only4348160visited pairs (67940RIGHT outputs,64LEFT inputs). No omitted-column
  extrapolation, opposite-side completeness, full operator contraction, gap-error
  or physical response claim.

The interval width is small enough that arithmetic uncertainty in THIS stored
partial block does not explain a large change in the earlier point estimate.
This is evidence to retain the calculation, not evidence of complete-study value,
novelty/demand, physical current normalization or a <=1%response certificate.

## Root cause and exact arithmetic argument

H/G differ in their left factors, so their error bounds are not interchangeable.
M additionally contains a separately rounded CD formation and diagonal addition.
Ignoring either, or treating W*M as identity, would discard actual error terms.
In plain terms, the correction matrix is approximate too; its error must travel
with the correction rather than disappear from the final answer.

block_resolvent.f90 forms CD=C*storedD, calls reference DGEMM('N','N') with
alpha=-1,beta=0, then adds1to each diagonal. The retained reference dgemm.f NN
branch starts each output at0 and accumulates in ascending L; multiplication by
-1 is exact for finite binary64. Recorded build-result.json and BLAS flags show
-O2 -ffp-contract=off. Library/source/producer identities are in accepted parent
closures and evidence hashes; no historical source or output is modified.
All134807resolvent diagonal values equal the pilot's stored D, and C/U/counts/
rank match. C and rounded CD row maxima are independently streamed again.

Required model: finite nearest binary64 with gradual underflow and no FMA or
reordering. Historical runtime rounding mode was NOT explicitly observed by the
old producer; this result records that limitation, rather than retroactively
claiming a runtime observation. A future fully qualified producer must enforce
these arithmetic premises. The result is conditional on them.

For each RIGHT row-factor k, CD error eCD=radius(1,maxC[k],maxD). For M[k,j],
use radius(nRIGHT,maxCD[k],maxU[j])+nRIGHT*eCD*maxU[j]. This encloses the negative
sum and its factor error. If saved diagonal m=fl(s+1), the addition allowance is
(u*abs(m)+eta)/(1-u), u=2^-53,eta=2^-1075: from |m-x|<=u|x|+eta and
|x|<=|m|+|m-x|. Independent exact rational corners exercise this inequality at
zero/subnormal/cancellation/ordinary values. Off-diagonals have no diagonal-add
allowance. Exact rational endpoints then compute I-WM and its row-sum norm.

The tested corrected_cross_enclosure implementation forms
L=W(H+C_LEFT)+(I-WM)C_LEFT and encloses
raw+2sum D_LEFT^2*L*G+sum D_LEFT^2*L^T*Gram*L.
Signed endpoints remain signed; no negative result is clamped into acceptance.
Stored C/U/Z/D are exact inputs for this model; thermal weight normalization is
exact relative to stored xi/dk/beta and frozen kernels. Kernel construction,
mathematical derivative and state/input uncertainties remain unbounded here.

## Costs and checks

Small-system analysis15.713890499901026s/46972928B (~44.80MiB),3597merged parent
identities checked before/after;9CD exact rational multiplication controls and
8addition-model sign corners PASS. All3364M/residual interval order checks PASS.
Corrected combination20.93686579214409s/51544064B (~49.16MiB),3600identities
checked; all3712L intervals present; prior point enclosed; exact sqrt-upper check
PASS. JSON serialization/publication/checks additional to measured analysis.
Neither analysis launches native kernels or constructs a dense state-square
matrix. Native35965.964857998624s/cap36500/headroom534.0351420013758s unchanged.
No memory-savings comparison or whole-response energy/cost claim.

No library code changed; existing source gate940localtests PASS178.251s,
663compile/moment/diffPASS; no separate typecheck. Source CI46324981422 and
result CI46325064220 PASS; H result CI46325536507 independently verified SUCCESS
(offline/native fixtures + moment refinement). Actual saved-data checks above
are additional. git diff --check required for this publication. No native study,
watcher or unrelated-process changes. Full scientific goal remains incomplete.

Next: projected conditioning remainder/complete-coverage cost-value review,
true derivative/kernel error, conditioned equilibrium, current functional,4K,
grids/matched reference and rights-cleared public cold start. No automatic full
sweep, budget extension or physical prediction is admitted by this checkpoint.

## Exact saved-data recipes

Python3.13 from repository root without -O; outputs must not exist. Accepted
raw inputs required locally; source and bounded results public, raw-input rights
and ancestry remain incomplete. Run small-system recipe before combination.

### Small system

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'research'))
from compact_tile_material import accepted
from block_factor_readback import vector
from stream_inverse_action import column
from inverse_material_run import identity,check_pins
from block_frobenius_enclosure import outward
from stored_kernel_normalization_error import entry_error
from contraction_summary_enclosure import dot_interval,square_sum_interval
from gram_dot_enclosure import radius
R=Path.cwd()/'research';start=time.perf_counter();out=R/'stored_m_right001_result.json';assert not out.exists()
pm,pr,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
gm,gr,gpins=accepted(R/'original_u_gram002_manifest.json',R/'original_u_gram002_result.json','gram','original-u-gram-readback.json')
for k,v in gpins.items():
 if k in pins and pins[k]!=v:raise ValueError('Conflicting factor identities')
 pins[k]=v
left,right=pm['counts'];n=left+right;rank=pm['rank'];width=pr['measured']['completed_left_rows']
assert [left,right,rank,width]==[66867,67940,58,64]
assert gm['counts']==pm['counts'] and gm['rank']==rank and gm['upath']==str(Path(pm['compact'])/'compact-u.bin')
assert gr['measured']['input_factor_treated_as_exact_binary64'] is True
assert pr['measured']['all_h_coefficients_bitwise_equal']==rank*n and pr['measured']['all_g_coefficients_bitwise_equal']==rank*n
root=Path(pm['cwd']);groot=Path(gm['cwd']);state=vector(Path(pm['statepath']),5*n)
paths=[root/'cross-g.bin',root/'cross-amax.bin',root/'cross-summary.bin',groot/'block-2-maxima.bin',Path(pm['statepath'])]
for p in paths:assert pins[str(p)]==identity(p)
amax=vector(paths[1],n);summary=vector(paths[2],6);umax=vector(paths[3],rank)
with paths[0].open('rb') as stream:centers=column(stream,rank*width)
weight=pr['measured']['native_weight_error_bound'];assert weight['all_native_weights_compared']==n and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper'];assert epsilon is not None and 0<=epsilon<1
qleft=outward(1+F(min(state[3*n:3*n+width])),False)
qright=outward(1+F(min(state[3*n+left:4*n])),False)
aerrors=[entry_error(amax[j],qright,epsilon) for j in range(width)]

import math
cpath=Path(pm['cpath']);hpath=root/'cross-h.bin'
for p in (cpath,hpath):assert pins[str(p)]==identity(p)
assert cpath.stat().st_size==8*rank*n
maxc=[0.]*rank;maxcd=[0.]*rank
maxd=max(state[4*n+left:5*n]);assert math.isfinite(maxd) and maxd>=0
with cpath.open('rb') as stream:
 stream.seek(8*rank*left)
 for j in range(right):
  c=column(stream,rank);d=state[4*n+left+j]
  assert math.isfinite(d) and d>=0
  for k,value in enumerate(c):
   product=value*d
   assert math.isfinite(value) and math.isfinite(product)
   maxc[k]=max(maxc[k],abs(value));maxcd[k]=max(maxcd[k],abs(product))
  if j in (0,right//2,right-1):
   for k in (0,rank//2,rank-1):
    assert c[k]*d==float(F(c[k])*F(d))
 assert not stream.read(1)
cderr=[outward(radius(1,maxc[k],maxd),True) for k in range(rank)]

rm,rr,rpins=accepted(R/'temperature_block_resolvent001_manifest.json',R/'temperature_block_resolvent001_result.json','resolvent','block-resolvent-readback.json')
assert rr['independent_full_matrix_recheck'] and rr['independent_persisted_recheck']
assert rm['upath']==gm['upath'] and rm['cpath']==pm['cpath'] and rm['counts']==pm['counts'] and rm['rank']==rank
assert vector(Path(rm['diagonal_path']),n)==state[4*n:5*n]
for k,v in rpins.items():
 if k in pins and pins[k]!=v:raise ValueError('Conflicting resolvent identities')
 pins[k]=v
rrroot=Path(rm['cwd']);mpath=rrroot/'block-2-matrix.bin';wpath=rrroot/'block-2-inverse.bin'
for p in (mpath,wpath):assert pins[str(p)]==identity(p)
m=vector(mpath,rank*rank);w=vector(wpath,rank*rank)
u,eta=F(1,2**53),F(1,2**1075)
# A diagonal's saved m=fl(s+1) supplies |m-(s+1)| <=(u|m|+eta)/(1-u).
# Exercise independent exact relative/absolute error corners, including cancellation.
for exact in (F(0),F(1,2**1074),F(-2),F(1,3)):
 for sign in (-1,1):
  rounded=(1+sign*u)*exact+sign*eta
  assert abs(rounded-exact)<=(u*abs(rounded)+eta)/(1-u)
boxes=[];errors=[]
for j in range(rank):
 for k in range(rank):
  center=F(m[j*rank+k]);e=radius(right,maxcd[k],umax[j])+right*F(cderr[k])*F(umax[j])
  if j==k:e+=(u*abs(center)+eta)/(1-u)
  boxes.append([outward(center-e,False),outward(center+e,True)]);errors.append(outward(e,True))
# Treat actually stored W as exact. No assumed W*M=I or inverse backward-error estimate.
residual=[]
for j in range(rank):
 for i in range(rank):
  lo=hi=F(i==j)
  for k in range(rank):
   a=F(w[k*rank+i]);b,c=map(F,boxes[j*rank+k]);x,y=sorted((a*b,a*c));lo-=y;hi-=x
  residual.append([outward(lo,False),outward(hi,True)])
rownorms=[sum(max(abs(F(residual[j*rank+i][0])),abs(F(residual[j*rank+i][1]))) for j in range(rank)) for i in range(rank)]
infupper=outward(max(rownorms),True)
check_pins(dict(files=list(pins.values())))
evidence=[R/'block_resolvent.f90',R/'raw/public-response-build-004/lapack/BLAS/SRC/dgemm.f',R/'raw/public-response-build-004/build-result.json',R/'raw/public-response-build-004/lapack-build/BLAS/SRC/CMakeFiles/blas.dir/flags.make']
r=dict(target='RIGHT M=I-C*storedD*storedU, exact stored factors; conditional native arithmetic model',
       rank=rank,states=right,matrix_intervals_fortran_order=boxes,maximum_M_entry_error_upper=max(errors),
       residual_intervals_fortran_order=residual,residual_infinity_norm_upper=infupper,
       residual_below_one=infupper<1,stored_W_treated_as_exact=True,
       arithmetic_requirements='finite binary64 nearest, gradual underflow, no FMA/reordering; reference DGEMM NN ascending; alpha=-1 beta=0',
       historical_runtime_rounding_mode_observed=False,
       mathematical_derivative_error_enclosed=False,full_space_norm_certified=False,physical_response_verified=False,
       checked_input_identities=len(pins),diagonal_values_all_equal_current_state=True,
       inputs=[identity(p) for p in (mpath,wpath,Path(rm['diagonal_path']),cpath,Path(gm['upath']))],
       arithmetic_source_evidence=[identity(p) for p in evidence],
       wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in r.items() if k not in ('matrix_intervals_fortran_order','residual_intervals_fortran_order')},indent=2))
```

### Corrected combination

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'research'))
from compact_tile_material import accepted
from block_factor_readback import vector
from stream_inverse_action import column
from inverse_material_run import identity,check_pins
from block_frobenius_enclosure import outward
from stored_kernel_normalization_error import entry_error
from contraction_summary_enclosure import dot_interval,square_sum_interval
from gram_dot_enclosure import radius
R=Path.cwd()/'research';start=time.perf_counter();out=R/'corrected_cross_partial001_result.json';assert not out.exists()
pm,pr,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
gm,gr,gpins=accepted(R/'original_u_gram002_manifest.json',R/'original_u_gram002_result.json','gram','original-u-gram-readback.json')
for k,v in gpins.items():
 if k in pins and pins[k]!=v:raise ValueError('Conflicting factor identities')
 pins[k]=v
left,right=pm['counts'];n=left+right;rank=pm['rank'];width=pr['measured']['completed_left_rows']
assert [left,right,rank,width]==[66867,67940,58,64]
assert gm['counts']==pm['counts'] and gm['rank']==rank and gm['upath']==str(Path(pm['compact'])/'compact-u.bin')
assert gr['measured']['input_factor_treated_as_exact_binary64'] is True
assert pr['measured']['all_h_coefficients_bitwise_equal']==rank*n and pr['measured']['all_g_coefficients_bitwise_equal']==rank*n

from corrected_cross_enclosure import corrected_square
from block_frobenius_enclosure import sqrt_upper
records={}
for key,name in (('h','normalized_h001_result.json'),('g','normalized_g_raw001_result.json'),('m','stored_m_right001_result.json')):
 p=R/name;record=json.loads(p.read_text())
 for item in record['inputs']:
  assert identity(Path(item['path']))==item
 for item in record.get('sources',[]):assert identity(Path(item['path']))==item
 assert record['full_space_norm_certified'] is False and record['physical_response_verified'] is False
 item=identity(p);pins[item['path']]=item;records[key]=record
hh,gg,mm=(records[k] for k in ('h','g','m'))
assert hh['all_h_entries_enclosed']==gg['all_g_entries_enclosed']==rank*width
assert mm['rank']==rank and mm['states']==right and mm['diagonal_values_all_equal_current_state'] is True
assert gg['actual_native_weight_relative_error_upper']==hh['actual_native_weight_relative_error_upper']
assert mm['stored_W_treated_as_exact'] is True
wpath=Path(next(x['path'] for x in mm['inputs'] if x['path'].endswith('/block-2-inverse.bin')))
assert pins[str(wpath)]==identity(wpath)
state=vector(Path(pm['statepath']),5*n)
with Path(pm['cpath']).open('rb') as stream:c=column(stream,rank*width)
w=vector(wpath,rank*rank)
def mat(values,rows,cols):
 assert len(values)==rows*cols
 return [[values[j*rows+i] for j in range(cols)] for i in range(rows)]
def points(values):return [[x,x] for x in values]
assert gr['measured']['blocks'][1]['side']==2 and gr['measured']['blocks'][1]['all_entries_enclosed']==rank*rank
raw=gg['raw'][1];assert raw['pairs']==width*right and raw['orientation']=='RIGHT-output/first64LEFT-input'
answer=corrected_square(raw['squared_sum_interval'],mat(hh['h_intervals_fortran_order'],rank,width),
 mat(gg['g_intervals_fortran_order'],rank,width),mat(points(c),rank,width),mat(points(w),rank,rank),
 mat(mm['matrix_intervals_fortran_order'],rank,rank),mat(gr['measured']['blocks'][1]['gram_intervals_fortran_order'],rank,rank),
 points(state[4*n:4*n+width]))
square=answer['signed_squared_frobenius_interval']
assert square[0]<=square[1]
check_pins(dict(files=list(pins.values())))
r=dict(target='RIGHT T*(A+U*C_LEFT)*storedD_LEFT, first64LEFT inputs only, stored-factor/exact-normalized stored-kernel model',
       operator='T=I+storedU*storedW*storedC_RIGHT*storedD_RIGHT; no exact inverse assumption',
       squared_frobenius_interval=square,frobenius_upper=sqrt_upper(square[1]),
       low_intervals=answer['low_intervals'],imperfect_inverse_residual_included=True,
       visited_pairs=right*width,rank=rank,input_columns=width,output_rows=right,
       historical_runtime_rounding_mode_observed=False,kernel_error_enclosed=False,mathematical_derivative_error_enclosed=False,
       full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
       checked_input_identities=len(pins),input_reports=[identity(R/name) for name in ('normalized_h001_result.json','normalized_g_raw001_result.json','stored_m_right001_result.json')],
       sources=[identity(R/name) for name in ('corrected_cross_enclosure.py','block_frobenius_enclosure.py')],
       wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='low_intervals'},indent=2))
```
