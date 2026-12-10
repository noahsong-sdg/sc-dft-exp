# Both block corrections: all-rounding result001

## Actual result

The new all_rounding_matrix_enclosure model was applied to both archived
M_s=I-C_s*D0_s*U_s matrices. All6728 M intervals and6728 N intervals are public
in all_rounding_N001_result.json, where N_s=I+W_s*(I-M_s) and stored W_s is the
EXACT chosen matrix, not an assumed inverse. No U=AQ identity is required.
All actual C-row/U-column/D0 minima/maxima were streamed. Normal-input/product,
operation-budget and finite-intermediate checks passed for every entry.
This broadens the arithmetic premise rather than claiming the old producer
observed a rounding mode it did not record. Historical nearest-conditional
reports remain unchanged. Full derivation/tests:ALL_ROUNDING_MATRIX_ENCLOSURE001.md.

| Output block | N one-norm upper | N infinity-norm upper | N two-norm upper |
|---|---:|---:|---:|
| LEFT66867states |5.211362464374939|11.493823003827979|7.739410686500513|
| RIGHT67940states |5.183597963762999|11.163093620915609|7.606904058989693|

The two-norm bounds use sqrt(||N||1*||N||infinity), exact rational sums/products
and checked upward square root. Every N interval uses signed exact rational
transport of I+W*(I-M), retaining the approximate-inverse residual implicitly;
W*M=I is never substituted. The exact LEFT bound above corrects the earlier
approximate commentary figure. These are SMALL-matrix bounds, not the full
134807-state defect norm or a nonlinear K/solution-radius certificate.

Diagnostic maximum M interval widthsLEFT/RIGHT2.303315262824901e-08/
1.5764290185737995e-08; N widths4.661312602571854e-08/3.909132084700673e-08.
Those rounded width statistics are not separate outward bounds. The broader
all-standard-directions/FTZ-DAZ allowance remains small enough to proceed to
corrected-column evaluation; no earlier nearest witness was invented.

## Evidence and cost

Accepted block-resolvent parent closure3423identities checked before/after,
including C/U/D0/matrix/chosen-W payloads. The earlier independent complete
recheck has3364entries per block and full_matrix_replayed=true; its ordinary
controls are provenance, not substituted for the NEW error derivation. Archived
producer, reference DGEMM NN source, public build result and BLAS flags match
their recorded identities before/after. Source confirms CD, alpha=-1/beta=0,
ascending multiply/add loop, diagonal+1 and-O2/-ffp-contract=off build. The model
still requires that strict binary64 sequence and all extrema premises; it is
not a claim about arbitrary reassociated/unrecorded implementations or faults.

Saved-data analysis10.967769000213593s, processpeak33669120B (~32.11MiB).
No new native kernel or contraction replay; guarded native35992.47109883124s/
cap36500 unchanged,507.5289011687564s headroom. Historical11357.646588s separate.
Serialization/source checks/publication/model work additional. No owned study/
watcher, cap increase or unrelated process changes.

Source1d77f0c published before actual analysis; local968tests PASS170.337s,
682Pythoncompile/moment/diffPASS. SourceCI pending at analysis, so it must be
verified green before future native use/admission. No native study admitted by
this saved-data result. Fullrecipe below and source/input identities in JSON.
Public microscopic input rights/cold-start ancestry remain unresolved.

Next combine these N intervals with fresh P, normalized H, G, raw complete
first64column squares and qualified U Gram. Both output blocks matter, including
same-side low-rank terms even though A itself has only cross blocks. Only the
selected input columns are complete; opposite input columns remain incomplete.
Do not extrapolate to a global K/q0 or conditioned equilibrium. Kernel/true-D/
residual/current/4K/grid/reference/1%total uncertainty remain open. Full producer
control retention and measured cost/value admission precede any full sweep.

## Exact one-shot recipe

Requires the accepted local payloads; refuses to overwrite its result.

```python
import json,math,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from stream_inverse_action import column
from block_frobenius_enclosure import outward,sqrt_upper
from all_rounding_matrix_enclosure import matrix_interval
start=time.perf_counter();out=R/'all_rounding_N001_result.json';assert not out.exists()
sources=[R/'all_rounding_matrix_enclosure.py',R/'block_frobenius_enclosure.py'];sourcepins={str(p):identity(p) for p in sources}
m,r,pins=accepted(R/'temperature_block_resolvent001_manifest.json',R/'temperature_block_resolvent001_result.json','resolvent','block-resolvent-readback.json')
assert r['independent_persisted_recheck'] is True
full=r['independent_full_matrix_recheck'];assert full['full_matrix_replayed'] is True and full['all_blocks_invertible'] is True
assert len(full['blocks'])==2 and all(b['matrix_entries_checked']==58*58 for b in full['blocks'])
assert m['counts']==[66867,67940] and m['rank']==58
root=Path(m['cwd']);n=sum(m['counts']);rank=m['rank'];d=vector(Path(m['diagonal_path']),n)
assert min(d)>=0
oldpath=R/'stored_m_right001_result.json';oldid=identity(oldpath);old=json.loads(oldpath.read_text())
assert old['historical_runtime_rounding_mode_observed'] is False
for item in old['arithmetic_source_evidence']:assert identity(Path(item['path']))==item
flags=Path(old['arithmetic_source_evidence'][-1]['path']).read_text();assert '-ffp-contract=off' in flags and '-O2' in flags
blocks=[];first=0
for side,size in enumerate(m['counts'],1):
 last=first+size;ds=d[first:last];maxd=max(ds);mind=min((x for x in ds if x>0),default=0.)
 maxc=[0.]*rank;minc=[math.inf]*rank
 with Path(m['cpath']).open('rb') as stream:
  stream.seek(8*rank*first)
  for j in range(size):
   values=column(stream,rank)
   for i,value in enumerate(values):
    a=abs(value);maxc[i]=max(maxc[i],a)
    if a:minc[i]=min(minc[i],a)
 minc=[0. if a==math.inf else a for a in minc]
 maxu=[];minu=[]
 with Path(m['upath']).open('rb') as stream:
  for j in range(rank):
   stream.seek(8*(j*n+first));values=column(stream,size)
   maxu.append(max(map(abs,values)));minu.append(min((abs(x) for x in values if x),default=0.))
 centerpath=root/f'block-{side}-matrix.bin';wpath=root/f'block-{side}-inverse.bin'
 centers=vector(centerpath,rank*rank);w=vector(wpath,rank*rank)
 for p in (centerpath,wpath):assert pins[str(p)]==identity(p)
 intervals=[matrix_interval(centers[j*rank+i],size,[maxc[i],maxd,maxu[j]],[minc[i],mind,minu[j]],i==j) for j in range(rank) for i in range(rank)]
 # N=I+W*(I-M), using the exact chosen stored W without an inverse shortcut.
 small=[(F(i==j)-F(intervals[j*rank+i][1]),F(i==j)-F(intervals[j*rank+i][0])) for j in range(rank) for i in range(rank)]
 ni=[]
 for j in range(rank):
  for i in range(rank):
   low=F(i==j);high=F(i==j)
   for k in range(rank):
    a=F(w[k*rank+i]);lo,hi=small[j*rank+k]
    low+=a*(lo if a>=0 else hi);high+=a*(hi if a>=0 else lo)
   endpoints=[outward(low,False),outward(high,True)]
   assert F(endpoints[0])<=low<=high<=F(endpoints[1]);ni.append(endpoints)
 magnitudes=[max(abs(F(lo)),abs(F(hi))) for lo,hi in ni]
 norm1=max(sum(magnitudes[j*rank+i] for i in range(rank)) for j in range(rank))
 norminf=max(sum(magnitudes[j*rank+i] for j in range(rank)) for i in range(rank))
 blocks.append(dict(side=side,states=size,M_intervals_fortran_order=intervals,N_intervals_fortran_order=ni,
  C_row_absolute_maxima=maxc,C_row_minimum_nonzero_absolute_values=minc,
  U_column_absolute_maxima=maxu,U_column_minimum_nonzero_absolute_values=minu,
  D0_maximum=maxd,D0_minimum_nonzero=mind,
  N_one_norm_upper=outward(norm1,True),N_infinity_norm_upper=outward(norminf,True),
  N_two_norm_upper=sqrt_upper(outward(norm1*norminf,True)),
  diagnostic_maximum_M_interval_width=max(hi-lo for lo,hi in intervals),
  diagnostic_maximum_N_interval_width=max(hi-lo for lo,hi in ni),
  inputs=[identity(centerpath),identity(wpath)]))
 first=last
check_pins(dict(files=list(pins.values())+list(sourcepins.values())));assert identity(oldpath)==oldid
for item in old['arithmetic_source_evidence']:assert identity(Path(item['path']))==item
report=dict(target='Both archived M=I-C*D0*U and N=I+storedW*(I-M), exact stored factors under all-standard-rounding/FTZ-DAZ model',
 blocks=blocks,rank=rank,all_M_entries_enclosed=2*rank*rank,all_N_entries_enclosed=2*rank*rank,
 archived_runtime_nearest_assumed=False,historical_runtime_rounding_mode_observed=False,
 chosen_W_treated_as_exact=True,exact_inverse_assumed=False,U_equals_AQ_assumed=False,
 arithmetic_model='Any standard binary64 IEEE direction; strict archived no-FMA ascending sequence; normal inputs/products verified, FTZ/DAZ partial sums covered',
 archived_source_evidence=old['arithmetic_source_evidence'],inputs=[identity(Path(m[k])) for k in ('upath','cpath','diagonal_path')]+[oldid,identity(R/'temperature_block_resolvent001_manifest.json'),identity(R/'temperature_block_resolvent001_result.json')],
 sources=list(sourcepins.values()),checked_input_identities=len(pins),
 full_space_norm_certified=False,nonlinear_operator_K_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(blocks=[{k:v for k,v in b.items() if k in ('side','states','N_one_norm_upper','N_infinity_norm_upper','N_two_norm_upper','diagnostic_maximum_M_interval_width','diagnostic_maximum_N_interval_width')} for b in blocks],checked_input_identities=len(pins),wall_s=report['wall_s'],process_peak_rss_bytes=report['process_peak_rss_bytes']),indent=2))
```
