# Corrected pilot columns001

The first64 LEFT input columns now have both output blocks enclosed: all134807
output states per adopted input column. Maximum column2norm upper is
0.06125395504651476. Combining the individual squared upper endpoints with the
corresponding qualified occupation-curvature endpoints gives restricted
nonlinear bound1450.7479409779855. This is ONLY the operator restricted to those
64 input coordinates, not a bound on full K. No extrapolation to unseen columns,
q0, a solution radius, penetration depth or total1% uncertainty is justified.

## Derivation and evidence

JOINT_COLUMN_ALGEBRA001.md derives Bnew=T B0 from exact chosen stored factors,
without W*M=I or U=AQ. For these LEFT inputs, A_LEFT=H_LEFT=G_LEFT=0;
portable_gap/tiled_operator.f90 lines181–186 explicitly couple opposite blocks.
The pilot/kernel-normalization artifacts target that same cross operator.
Thus L_LEFT=N_LEFT P and L_RIGHT=W_RIGHT H_RIGHT+N_RIGHT P. Each output block
uses raw+2 L^T G+L^T Gram L; disjoint block squared intervals are added.
Signed terms are retained; only the final norm-square lower endpoint is
intersected with nonnegativity. Every interval matrix product uses exact
Fraction endpoints, followed by outward binary64 conversion and the existing
tested projected_square oracle. Both actual original-U Grams are used.
The algebra's independent unequal-block/noninverse dense fixture remains the
cross-check of the identity; curvature and signed interval helpers have their
own regression tests. No new solver implementation was introduced.

All3634 merged accepted parent pins checked before/after; report inputs pin the
six component reports. Their saved input/source identities were also checked.
H/G/raw formation-error lists and thermal-error endpoints agree exactly; row,
column and material counts match. See resultJSON for every signed block and
combined column interval. Prerequisite source/result CI46333695257/46333913982
both succeeded. Historical unobserved-nearest matrices are not promoted: N uses
the new all-standard-rounding/FTZ-DAZ enclosure and its strict-operation premises.
Stored kernels/Z/factors remain the mathematical targets; kernel construction,
true-D, residual application, functional/current and physical errors remain open.

## Resource cost and next decision

Saved analysis22.427686166018248s, peak51740672B (~49.34MiB), zero native calls.
An earlier arithmetic-complete attempt failed JSON serialization of an array;
its additional runtime was not instrumented to completion and is not hidden
inside this successful timing. Temporary recipe converts that array to a list.
Serialization/checks/publication/model work are additional. Native total remains
35992.47109883124s/cap36500;507.5289011687564s headroom. No owned heavy study,
cap increase, Brave/Docker/OrbStack action or new full sweep.

The subset bound is well below the earlier hypothetical q0=.9 planning ceiling
3452142.5157289985, but that comparison is a feasibility clue only: actual q0,
eta and all-column K remain unqualified. Next price complementary column
coverage and corrected-defect certification; do not spend the remaining native
budget on an unpriced full pass. Public input rights/cold-start remain open.

## Exact saved-data recipe

```python
import json, resource, sys, time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from block_frobenius_enclosure import add,multiply,interval,outward,projected_square,sqrt_upper
from column_curvature_bound import column_lipschitz_upper
start=time.perf_counter();out=R/'corrected_column001_result.json';assert not out.exists()
names=['all_rounding_N001_result.json','fresh_projection_enclosure001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_curvature_input001_result.json']
ids=[identity(R/name) for name in names];data=[json.loads((R/name).read_text()) for name in names]
ns,p,h,g,raw,curv=data
pins={}
for stem,label,readback in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json')]:
 m,r,pp=accepted(R/(stem+'_manifest.json'),R/(stem+'_result.json'),label,readback);pins.update(pp)
 if label=='resolvent': rm=m
 if label=='gram': grams=r['measured']['blocks']
for d in data:
 for key in ('inputs','sources','archived_source_evidence'):
  for item in d.get(key,[]):assert identity(Path(item['path']))==item
rank=58;width=64
assert p['rows']==h['rows']==raw['rows']==g['g_rows']==rank
assert p['columns']==h['columns']==raw['columns']==g['g_columns']==width
assert h['actual_native_weight_relative_error_upper']==g['actual_native_weight_relative_error_upper']==raw['actual_native_weight_relative_error_upper']
assert h['A_formation_errors_by_left_input']==g['A_formation_errors_by_left_input']==raw['A_formation_errors_by_left_input']
assert curv['counts']==rm['counts']==[66867,67940]
assert identity(Path(curv['payload']['path']))==curv['payload']
ell=list(vector(Path(curv['payload']['path']),sum(rm['counts']))[:width])
def mat(flat,rows,cols):
 assert len(flat)==rows*cols
 return [[interval(flat[j*rows+i]) for j in range(cols)] for i in range(rows)]
def mm(a,b):
 return [[sum_pair([multiply(x,b[k][j]) for k,x in enumerate(row)]) for j in range(len(b[0]))] for row in a]
def sum_pair(items):
 result=(F(0),F(0))
 for item in items:result=add(result,item)
 return result
P=mat(p['fresh_P_intervals_fortran_order'],rank,width);H=mat(h['h_intervals_fortran_order'],rank,width)
G=mat(g['g_intervals_fortran_order'],rank,width)
root=Path(rm['cwd']);squares=[]
for side in range(2):
 N=mat(ns['blocks'][side]['N_intervals_fortran_order'],rank,rank);L=mm(N,P)
 if side==1:
  w=vector(root/'block-2-inverse.bin',rank*rank)
  W=[[(F(w[j*rank+i]),)*2 for j in range(rank)] for i in range(rank)]
  WH=mm(W,H);L=[[add(x,y) for x,y in zip(a,b)] for a,b in zip(L,WH)]
 # Outward endpoint conversion before the existing independently tested norm oracle.
 L=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in L]
 gram=grams[side]['gram_intervals_fortran_order'];K=[[gram[j*rank+i] for j in range(rank)] for i in range(rank)]
 block=[]
 for j in range(width):
  gg=[[[outward(G[i][j][0],False),outward(G[i][j][1],True)]] if side else [[0.,0.]] for i in range(rank)]
  block.append(projected_square(raw['column_square_intervals'][j] if side else [0.,0.],[[row[j]] for row in L],gg,K,[[1.,1.]]))
 squares.append(block)
combined=[]
for a,b in zip(*squares):
 lo,hi=add(interval(a),interval(b));assert hi>=0
 combined.append([outward(max(F(0),lo),False),outward(hi,True)])
check_pins(dict(files=list(pins.values())+ids))
report=dict(target='Complete output-block squared norms of Bnew*A restricted to the first 64 LEFT input columns',
 input_columns=64,complete_output_states=sum(rm['counts']),block_square_intervals=squares,column_square_intervals=combined,
 selected_input_curvature_upper=ell,restricted_nonlinear_bound_upper=column_lipschitz_upper([x[1] for x in combined],ell),
 maximum_column_norm_upper=max(sqrt_upper(x[1]) for x in combined),
 formula='L_LEFT=N_LEFT P; L_RIGHT=W_RIGHT H_RIGHT+N_RIGHT P; BA_s=A_s+U_s L_s',
 nonnegative_lower_intersected_only_after_signed_sum=True,inputs=ids,checked_parent_pins=len(pins),
 full_input_coverage=False,full_space_norm_certified=False,nonlinear_operator_K_certified=False,
 kernel_construction_error_enclosed=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,new_native_kernel_calls=0)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','block_square_intervals','column_square_intervals','selected_input_curvature_upper')},indent=2))
```

## Final verification

Focused column_curvature_bound3tests and block_frobenius_enclosure6tests PASS.
64 persisted signed-sum and squared bound endpoint checks PASS.
All682 research Python files compiled; moment_refinement.py and git diff --check
PASS. Full macos_research_checks_v2.py gate:

```text
----------------------------------------------------------------------
Ran 968 tests in 174.975s

OK
```

Pressure level1 (normal) observed after analysis. Public CI for this result
will run after push; no new native launch is admitted by this publication.
