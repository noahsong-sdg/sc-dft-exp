# Normalized H result001: visited RIGHT-output / first64LEFT-input

## Execution path, target and evidence

The qualified cross_projection_native_pass_v2.f90 loads stored C, then rounds
CD(:,j)=C(:,j)*storedD(j). cross_projection_summary.f90 pair_nn accumulates
H(:,j)=sum_i CD(:,i)*A(i,j) in ascending RIGHT-output order, without FMA.
First64LEFT-input columns are complete over67940RIGHT outputs. Other H columns
are incomplete and are not adopted here.

The previously accepted G bound cannot be substituted for H: its left factor
is U, whereas H uses rounded C*D. This calculation encloses that extra product
rounding using the existing tested radius(1,maxC,maxD), actual row maxima of
rounded CD, and mandatory per-column A formation errors. The latter include
actual native thermal-weight error and normalization rounding. dot_interval
then encloses67940-term native summation plus both factor perturbations.

Target is exact stored C times exact stored D times A formed from exact thermal
weights and frozen stored kernels/Z. C/U are not assumed interchangeable, and
stored D is not claimed equal to the mathematical occupation derivative.
Kernel construction, state/input uncertainty and true derivative errors remain
separate; no full-space norm, conditioned equilibrium or response certification.
No unvisited-column extrapolation or inverse-identity shortcut.

All3712H entries enclosed; all3597merged accepted-parent identities checked
before/after. C streamed one58-element column at a time; no dense CD copy.
Rounded CD multiplication independently compared with exact rational rounding
at9selected controls (3rows by3columns). This supports implementation replay,
not a substitute for the uniform arithmetic bound or a hardware proof.
Largest CD absolute formation upper4.9297980681721997e-17.
Largest diagnostic binary64 H interval width3.950019800830207e-09 (not itself
an outward certificate). Complete intervals/maxima/pins in normalized_h001_result.json.
Original accepted native pilot/readback establishes stored H center provenance
and strict arithmetic/coverage; this calculation does not launch a new producer.

## Cost and checks

Saved-data analysis13.076302874833345s, process peak40960000B (~39.06MiB).
JSON serialization/publication and source checks additional. Zero native calls;
35965.964857998624s/cap36500/headroom534.0351420013758s unchanged. No equivalent
workload memory reduction, whole-result energy cost or physical prediction claimed.
Brave/Docker/OrbStack and unrelated jobs unchanged. No study/watcher left running.

Existing exact source445e169 and public results1d65238 have passing CI46324981422
and46325064220 respectively: offline regression/native build fixtures plus
moment refinement. Prior local940tests PASS178.251s,663compile/moment/diffPASS.
No executable library source changed for this saved-data application; actual
result checks3712ordered intervals/3597pins/9exact controls/all open flags PASS.
No separate typecheck configured. git diff --check required at publication.

Next remaining numerical transport: M/inverse residual, corrected cross L/Y,
true derivative and kernel error and complete coverage. The physical current
functional,4K state, grids, matched reference and public cold-start gates remain
independent. Scientific goal remains incomplete. No native budget extension or
full sweep admitted by this result.

## Exact saved-data recipe

Run from repository root with Python3.13, without -O; output must not exist.
Accepted manifests/raw inputs are required locally. Source and bounded summaries
are public, but unresolved raw-input redistribution/ancestry prevents claiming
public cold-start reproduction.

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
R=Path.cwd()/'research';start=time.perf_counter();out=R/'normalized_h001_result.json';assert not out.exists()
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
with hpath.open('rb') as stream:centers=column(stream,rank*width)
intervals=[dot_interval(centers[j*rank+k],right,maxcd[k],amax[j],cderr[k],aerrors[j]) for j in range(width) for k in range(rank)]
check_pins(dict(files=list(pins.values())))
r=dict(target='H=C*storedD*A with exact stored C/D and exact thermal normalization of stored kernels',
       orientation='RIGHT-output contracted into first64LEFT-input',rows=rank,columns=width,
       all_h_entries_enclosed=rank*width,h_intervals_fortran_order=intervals,
       right_stored_C_row_maxima=maxc,right_native_CD_row_maxima=maxcd,
       right_CD_formation_errors=cderr,right_stored_D_maximum=maxd,
       A_formation_errors_by_left_input=aerrors,actual_native_weight_relative_error_upper=epsilon,
       rounded_CD_controls_checked=9,checked_input_identities=len(pins),
       kernel_error_enclosed=False,mathematical_derivative_error_enclosed=False,
       full_space_norm_certified=False,physical_response_verified=False,
       inputs=[identity(p) for p in (cpath,hpath,paths[1],paths[-1])],
       sources=[identity(R/p) for p in ('stored_kernel_normalization_error.py','contraction_summary_enclosure.py','gram_dot_enclosure.py')],
       wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in r.items() if k not in ('h_intervals_fortran_order','A_formation_errors_by_left_input','right_stored_C_row_maxima','right_native_CD_row_maxima','right_CD_formation_errors')},indent=2))
print('max_CD_error',max(cderr),'max_H_width',max(b-a for a,b in intervals))
```
