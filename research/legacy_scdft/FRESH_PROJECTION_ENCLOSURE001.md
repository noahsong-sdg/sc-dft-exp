# Fresh projection and raw-column intervals001

## Target and reason

The joint kernel pass saves p_hat=fl(fl(Q^T*storedD0)*A_hat) and raw column
squares. Precisely adding those rounded centers would not enclose the desired
normalized operator: native weights, multiply/divide normalization, QD0 products
and dot/square reductions all round. The path was traced through
cross_projection_joint_benchmark.f90 factor preparation and
cross_projection_joint.accumulate_joint pair_nn/column_square recurrence.

The new saved-data calculations enclose these errors for first64LEFT-input
columns with ALL67940RIGHT outputs, using exact STORED Q/D0/kernel/Z and exact
thermal weights. This is a conditional stored-kernel target, not a mathematical
kernel-construction or uncertain-state/true-derivative certificate. Historical
C/P formation identities are not assumed. Stored D0 defines a fixed chosen
preconditioner; true D=phi'(g0) must be handled separately in the Jacobian.

First report joint_projection_enclosure001_result.json supplies3712raw
Q^T*D0*A intervals and64unweighted column squared-norm intervals. Native
round-to-nearest/gradual conditions were observed by the accepted joint source;
strict no-FMA flags and ascending products/sums were already checked at its
terminal acceptance. Actual native weight relative-error upper
4.428254511642619e-16 comes from the accepted native-v2 all-state comparison.
Measured per-input A maxima, exact stored-Z denominator minimum and existing
entry_error bound enclose normalization. AllRIGHT Q/D0 values are streamed to
reconstruct native QD0 maxima; radius(1,maxQ,maxD0) bounds product error.
Dot_interval then combines mandatory product/A errors and67940-term summation
rounding. Square_sum_interval encloses the per-column raw sum plus A errors.
This applies tested scalar bounds to actual saved summaries without a new kernel
sweep or a replacement approximation. Sources are unchanged from green32f1f58.

All3612accepted joint/native identities agree before/after. Counts/rank64-column
coverage/Q/state context matched;9selected rounded QD0 products also agree with
exact rational rounding. Every endpoint is ordered, includes its stored center;
raw squared lower endpoints nonnegative. Diagnostic maximum raw projection
width6.836925560199311e-10 and raw column-square width1.2321914322210858e-13;
these rounded width statistics are NOT extra outward uncertainty certificates.
Raw analysis12.034963625017554s/52477952B (~50.05MiB), no native kernels.

## Fresh fixed-preconditioner projection

Second report fresh_projection_enclosure001_result.json supplies all3712
intervals for FRESH P=W0*(Q^T*D0*A). W0 is the exact stored chosen matrix from
the same compact state/Q context. It is not asserted to be an exact small inverse.
For each row, signed affine box minima/maxima are summed as exact Fractions and
rounded outward once. No native matrix-product rounding is added because the
target here is the exact fixed-matrix expression; future numerical application
or eta evaluation still needs its own error enclosure.

All3712endpoint enclosures checked exactly;18independent explicit affine-corner
controls at selected rows/columns passed. Stored column-major W0 indexing follows
compact_defect_state.actions (w[j*rank+i]); no transpose/inverse or U=AQ shortcut.
All3612accepted pins, raw report, its input/source identities and chosen W0 match
before/after. Diagnostic largest interval width2.8360639323099512e-09. Exact
interval transport13.69751691678539s/31981568B (~30.5MiB), zero native kernels.
These controls check indexing/outward implementation; the signed affine formula
itself supplies the mathematical enclosure for all input interval boxes.

## Remaining scope and accounting

No full matrix/conditioned root or nonlinear K certified. Next block correction
N_s=I+W_s C_s D0_s U_s and L_s=W_s H_s+N_s P must be independently enclosed,
then combined with complete-output raw/G/Gram intervals for corrected column
squares. Both output blocks matter, including low-rank same-side contributions.
AllRIGHT-input columns still lack mostLEFT outputs; no pilot extrapolation.
Before full admission qualify kernel/true-D/residual errors and complete producer
control retention, and price full cost/value. No old P relabeling as fresh P.

Native total35992.47109883124s/cap36500 unchanged;507.5289011687564s remain,
historical11357.646588s separate. Measurements end before JSON serialization;
source checks/publication/model work additional. No owned study/watcher or
unrelated process changes. Benchmark publication9bd254e CI46332485431 SUCCESS;
source32f1f58 CI46331665335 SUCCESS/966tests172.937s/680compile/moment/diffPASS.
Actual git diff32f1f58 through current WORKTREE confirms no Python/Fortran source
changes. Only saved-data reports/recipes added; no new source gate claimed or
required. git diff --check required for publication. No separate typecheck.
Public cold-start input rights/ancestry remain open; these exact recipes require
accepted local microscopic payloads. Physical current/reference/4K/grid/1%total
uncertainty and the full scientific goal remain incomplete.

## Exact one-shot recipes

Neither recipe overwrites an existing output. Run raw enclosure first, then
fixed-matrix transport. Python3.13, accepted local manifests/payloads required.

```python
import json,math,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from stream_inverse_action import column
from block_frobenius_enclosure import outward
from gram_dot_enclosure import radius
from stored_kernel_normalization_error import entry_error
from contraction_summary_enclosure import dot_interval,square_sum_interval
start=time.perf_counter();out=R/'joint_projection_enclosure001_result.json';assert not out.exists()
assert subprocess.call(['git','diff','--exit-code','32f1f58','HEAD','--','research/*.py','research/*.f90'],cwd=R.parent)==0
jm,jr,pins=accepted(R/'joint_projection001_manifest.json',R/'joint_projection001_result.json','projection','joint-projection-readback.json')
pm,pr,ppins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
for key,item in ppins.items():
 if key in pins and pins[key]!=item:raise ValueError('Conflicting native/joint input')
 pins[key]=item
left,right=jm['counts'];n=left+right;rank=jm['rank'];width=jm['stopat'];root=Path(jm['cwd'])
assert [left,right,rank,width]==[66867,67940,58,64]
assert jm['parent_manifest']==str(R/'native_cross_pilot_v2_001_manifest.json') and jm['statepath']==pm['statepath']
assert jm['qpath']==str(Path(pm['compact'])/'compact-q.bin')
state=vector(Path(jm['statepath']),5*n);d=state[4*n+left:5*n]
assert min(d)>=0;maxd=max(d);qmin=outward(1+F(min(state[3*n+left:4*n])),False)
maxima=vector(root/'joint-amax.bin',n);squares=vector(root/'joint-column-square.bin',n)
with (root/'joint-p.bin').open('rb') as stream:centers=column(stream,rank*width)
weight=pr['measured']['native_weight_error_bound']
assert weight['all_native_weights_compared']==n and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper'];assert 0<=epsilon<1
errors=[entry_error(maxima[j],qmin,epsilon) for j in range(width)]
maxq=[];maxqd=[];controls=0
with Path(jm['qpath']).open('rb') as stream:
 for k in range(rank):
  stream.seek(8*(k*n+left));q=column(stream,right);products=[a*b for a,b in zip(q,d)]
  assert all(math.isfinite(x) for x in products)
  maxq.append(max(map(abs,q)));maxqd.append(max(map(abs,products)))
  if k in (0,rank//2,rank-1):
   for j in (0,right//2,right-1):
    assert products[j]==float(F(q[j])*F(d[j]));controls+=1
 assert stream.tell()==Path(jm['qpath']).stat().st_size
qd_error=[outward(radius(1,a,maxd),True) for a in maxq]
intervals=[dot_interval(centers[j*rank+k],right,maxqd[k],maxima[j],qd_error[k],errors[j]) for j in range(width) for k in range(rank)]
raw=[square_sum_interval(squares[j],right,maxima[j],errors[j]) for j in range(width)]
assert len(intervals)==3712 and len(raw)==64
for center,(lo,hi) in zip(centers,intervals):assert lo<=center<=hi
for center,(lo,hi) in zip(squares[:width],raw):assert 0<=lo<=center<=hi
sources=[R/name for name in ('gram_dot_enclosure.py','stored_kernel_normalization_error.py','contraction_summary_enclosure.py','block_frobenius_enclosure.py')]
sourcepins={str(p):identity(p) for p in sources};check_pins(dict(files=list(pins.values())+list(sourcepins.values())))
r=dict(target='raw Q^T*storedD0*A and unweighted column squares; A uses exact thermal normalization of frozen stored kernels/Z',
 orientation='Complete RIGHT outputs for first64 LEFT inputs only',rows=rank,columns=width,
 raw_projection_intervals_fortran_order=intervals,column_square_intervals=raw,
 right_Q_row_maxima=maxq,right_native_QD_row_maxima=maxqd,right_QD_formation_errors=qd_error,
 right_stored_D0_maximum=maxd,A_formation_errors_by_left_input=errors,
 actual_native_weight_relative_error_upper=epsilon,rounded_QD_exact_controls=controls,
 diagnostic_maximum_projection_interval_width=max(hi-lo for lo,hi in intervals),
 diagnostic_maximum_column_square_interval_width=max(hi-lo for lo,hi in raw),
 checked_input_identities=len(pins),inputs=[identity(p) for p in (R/'joint_projection001_manifest.json',R/'joint_projection001_result.json',Path(jm['qpath']),Path(jm['statepath']),root/'joint-p.bin',root/'joint-amax.bin',root/'joint-column-square.bin')],
 sources=list(sourcepins.values()),W0_applied=False,kernel_construction_error_enclosed=False,
 mathematical_derivative_error_enclosed=False,nonlinear_operator_K_certified=False,
 full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in r.items() if k not in ('raw_projection_intervals_fortran_order','column_square_intervals','right_Q_row_maxima','right_native_QD_row_maxima','right_QD_formation_errors','A_formation_errors_by_left_input','inputs','sources')},indent=2))
```

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from block_factor_readback import vector
from block_frobenius_enclosure import outward
from inverse_material_run import identity,check_pins
start=time.perf_counter();out=R/'fresh_projection_enclosure001_result.json';assert not out.exists()
m,r,pins=accepted(R/'joint_projection001_manifest.json',R/'joint_projection001_result.json','projection','joint-projection-readback.json')
rawpath=R/'joint_projection_enclosure001_result.json';rawid=identity(rawpath);raw=json.loads(rawpath.read_text())
assert raw['rows']==m['rank']==58 and raw['columns']==m['stopat']==64 and raw['W0_applied'] is False
assert raw['inputs'][0]==identity(R/'joint_projection001_manifest.json') and raw['inputs'][1]==identity(R/'joint_projection001_result.json')
for item in raw['inputs']+raw['sources']:assert identity(Path(item['path']))==item
wpath=Path(m['qpath']).with_name('compact-w.bin');assert pins[str(wpath)]==identity(wpath)
rank=m['rank'];width=m['stopat'];stored=vector(wpath,rank*rank);w=[F(x) for x in stored]
rawpairs=raw['raw_projection_intervals_fortran_order'];assert len(rawpairs)==rank*width
pairs=[tuple(F(x) for x in pair) for pair in rawpairs];assert all(lo<=hi for lo,hi in pairs)
intervals=[];corner_controls=0
for j in range(width):
 for k in range(rank):
  low=F(0);high=F(0)
  for s in range(rank):
   weight=w[s*rank+k];lo,hi=pairs[j*rank+s]
   low+=weight*(lo if weight>=0 else hi);high+=weight*(hi if weight>=0 else lo)
  endpoint=[outward(low,False),outward(high,True)]
  assert F(endpoint[0])<=low<=high<=F(endpoint[1]);intervals.append(endpoint)
  if j in (0,width//2,width-1) and k in (0,rank//2,rank-1):
   # Independent explicit corner matrix product using the stored row layout.
   row=[F(stored[s*rank+k]) for s in range(rank)]
   corners=[[pair[0] if (a>=0)==(side==0) else pair[1] for a,pair in zip(row,pairs[j*rank:(j+1)*rank])] for side in (0,1)]
   assert [sum(a*b for a,b in zip(row,corner)) for corner in corners]==[low,high]
   corner_controls+=2
check_pins(dict(files=list(pins.values())));assert identity(rawpath)==rawid
for item in raw['inputs']+raw['sources']:assert identity(Path(item['path']))==item
report=dict(target='Fresh P=W0*(Q^T*storedD0*A), fixed stored W0/Q/D0, exact thermal normalization of frozen stored kernels/Z',
 rows=rank,columns=width,fresh_P_intervals_fortran_order=intervals,
 stored_W0_treated_as_exact_chosen_preconditioner=True,exact_inverse_assumed=False,U_equals_AQ_assumed=False,
 raw_interval_transport='Exact rational signed affine box extrema; outward binary64 endpoints',
 independent_affine_corner_controls=corner_controls,all_ordered_outward_endpoints_checked=len(intervals),
 diagnostic_maximum_interval_width=max(hi-lo for lo,hi in intervals),
 checked_input_identities=len(pins),inputs=[rawid,identity(wpath),identity(R/'joint_projection001_manifest.json'),identity(R/'joint_projection001_result.json')],
 kernel_construction_error_enclosed=False,mathematical_derivative_error_enclosed=False,
 nonlinear_operator_K_certified=False,full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('fresh_P_intervals_fortran_order','inputs')},indent=2))
```
