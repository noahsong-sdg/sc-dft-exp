# Prospective complete saved-A nonlinear budget001

Question: can a replacement inverse's nonlinear transport be priced using the
already complete saved A column-square summaries, without another kernel pass?
Use native_joint_full001, its terminal acceptance/complete coverage, the same
2K state and accepted uniform occupation-curvature payload. Preserve the full
objective and all existing numerical/physical gates.

For each column let c_j>=||A[:,j]||2² include ordered accumulation/normalization
error for exact STORED kernels. Uniform occupation curvature gives

    ||B(J(g+e)-J(g))||2 <= ||B||2 * max_j(sqrt(c_j)*ell_j) * ||e||2.

Indeed ||A diag(delta D)||2²<=||A diag(delta D)||F²
<=sum_j c_j*ell_j²*e_j²<=max_j(c_j*ell_j²)||e||2². Applying B on the left gives
the stated inequality. The maximum-column bound is sufficient and tighter than
using ||A diag(ell)||F. The existing fixed-inverse proof already uses this
maximum-column mechanism; do not recompute or transfer its K to a new inverse.

This run supplies ONLY the unpreconditioned A factor. No B norm or root is
inferred. All134807 columns must be covered, original thermal-weight errors and
exact stored-Z denominator included, ell bound/state/context identical, pins
unchanged. Per-column enclosures are a new local derived payload. The targets
exclude native kernel-construction, uncertain microscopic input and physical
current errors. No public microscopic redistribution or cold-start claim.

One saved analysis forecast<120s/<128MiB plus separate independent saved replay;
no native job, guard/build, cap increase or changed scientific input. Whole
saved process, parent hashing and independent validation are additional workflow
costs. Leave Brave/Docker/OrbStack and unrelated processes untouched. Existing
qualified arithmetic helpers remain unchanged; no new production API. Publish
and download-byte-verify this exact recipe before execution, then independently
rederive its scalar enclosure endpoints and maximum over all columns before
acceptance. A fail means preserve it, not silently substitute another algorithm.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from block_frobenius_enclosure import outward,sqrt_upper
from contraction_summary_enclosure import square_sum_interval
from stored_kernel_normalization_error import entry_error
began=time.perf_counter();out=R/'a_curvature_budget001_result.json';root=R/'raw/a-curvature-budget-001';assert not out.exists() and not root.exists()
mp=R/'native_joint_full001_manifest.json';rp=R/'native_joint_full001_result.json'
m,r,pins=accepted(mp,rp,'material','native-joint-full-readback.json');n=sum(m['counts']);assert n==134807 and m['stopat']==m['counts'][0] and r['independent_persisted_recheck']
assert r['measured']['complete_summaries'] and r['source_ci']==m['source_ci'] and m['source_ci']['conclusion']=='success'
curvpath=R/'occupation_curvature_input001_result.json';curv=json.loads(curvpath.read_text());state=Path(m['statepath']);assert curv['inputs'][0]==identity(state)
assert curv['counts']==m['counts'] and curv['beta']==m['beta'] and curv['rank']==m['rank'] and curv['derivative_is_uniform_over_all_real_gaps']
assert identity(curv['payload']['path'])==curv['payload']
extra=[mp,rp,curvpath,Path(curv['payload']['path']),R/'A_CURVATURE_BUDGET_ADMISSION001.md',R/'direct_reuse_pilot001_terminal_accounting.json',*(R/name for name in ('contraction_summary_enclosure.py','stored_kernel_normalization_error.py','occupation_curvature_enclosure.py','block_frobenius_enclosure.py'))]
for p in extra:
 item=identity(p);assert str(p) not in pins or pins[str(p)]==item;pins[str(p)]=item
s=vector(state,5*n);ell=vector(curv['payload']['path'],n);assert min(ell)>0
parent=Path(m['cwd']);sq=vector(parent/'cross-column-square.bin',n);amax=vector(parent/'cross-amax.bin',n)
weight=r['measured']['native_weight_error_bound'];assert weight['all_native_weights_compared']==n and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper'];denominator=outward(min(1+F(z) for z in s[3*n:4*n]),False);assert denominator>=2.**-53
records=array.array('d');blocks=[];start=0
for side,count in enumerate(m['counts']):
 output_count=m['counts'][1-side];maximum=F(0);max_index=None;total=F(0)
 for j in range(start,start+count):
  error=entry_error(amax[j],denominator,epsilon);lo,hi=square_sum_interval(sq[j],output_count,amax[j],error);records.extend((lo,hi))
  value=F(hi)*F(ell[j])**2;total+=value
  if value>maximum:maximum=value;max_index=j
 blocks.append(dict(input_side=side,input_states=count,output_states=output_count,maximizing_global_column=max_index,maximum_weighted_column_square_upper_exact=dict(numerator=maximum.numerator,denominator=maximum.denominator),nonlinear_column_bound_upper=sqrt_upper(outward(maximum,True)),frobenius_weighted_square_upper=outward(total,True)))
 start+=count
assert len(records)==2*n;check_pins(dict(files=list(pins.values())))
root.mkdir();payload=root/'a-column-square-intervals.bin';records.tofile(payload.open('wb'))
C=max(b['nonlinear_column_bound_upper'] for b in blocks);a=json.loads((R/'direct_reuse_pilot001_terminal_accounting.json').read_text())
result=dict(target='Complete stored-kernel A nonlinear transport pricing for any later independently bounded B',counts=m['counts'],rank=m['rank'],beta=m['beta'],state=identity(state),inputs=[identity(p) for p in extra],payload=identity(payload),layout='little-endian binary64 lower/upper per input column; LEFT then RIGHT',blocks=blocks,A_nonlinear_column_upper=C,formula='K_B <= ||B||2 * max_j(ell_j * ||A[:,j]||2); no new B norm supplied',complete_input_columns=n,checked_parent_bindings=len(pins),minimum_stored_Z_denominator_lower=denominator,relative_thermal_weight_error_upper=epsilon,kernel_construction_error_enclosed=False,uncertain_xi_Z_beta_enclosed=False,new_inverse_norm_supplied=False,new_inverse_K_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,new_native_kernel_calls=0,guarded_native_total_unchanged_s=a['new_guarded_after_s'],cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
