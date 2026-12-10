# Saved conditioning decision replay001

Use only published endpoint records and their binding to the same 2K state.
Combine the already accepted global stored-kernel K with the earlier target
radius and STORED corrected-residual norm as a planning proxy. Do not recompute
kernels or the existing complete nonlinear bound. Check exact rational self-map
and strict-contraction inequalities and the fixed inverse norm exclusion.
This is not an eta certificate, a new inverse certificate or a physical result.
The bound K belongs to the existing fixed inverse; it cannot be transferred to
a new116-direction inverse without deriving its transport. No full run, native
build, cap increase or optimization round is admitted.

Single saved endpoint replay forecast<1s/<40MiB, additional unguarded work.
No source changes. Existing qualified arithmetic helpers are reused; public
source/input recipe below is prospectively published before execution. Check
independent Decimal feasibility margins after generation. Do not treat endpoint
replay as revalidating every microscopic parent or scientific acceptance.

```python
import json,math,resource,time,sys
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward
began=time.perf_counter();out=R/'conditioning_next_gate001_result.json';assert not out.exists()
names=('conditioning_target001_result.json','joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','joint_projected_full001_manifest.json','joint_projected_full001_result.json','direct_reuse_pilot001_terminal_accounting.json')
pins=[identity(R/n) for n in names];t,m,p,ym,y,a=[json.loads((R/n).read_text()) for n in names]
assert p['terminal_guard_pass'] and p['independent_persisted_recheck'] and p['independent_persisted_column_checks']==134807
assert p['source_ci']==m['source_ci'] and p['source_ci']['conclusion']=='success'
assert p['measured']['complete_stored_kernel_operator_bounds'] and not p['measured']['kernel_construction_error_enclosed']
assert y['terminal_guard_pass'] and y['independent_persisted_recheck'] and y['independent_persisted_column_checks']==134807
state=next(item for item in t['context_inputs'] if item['path']==m['paths']['state'])
assert state in m['files'] and t['target_and_resolvent_same_state_and_diagonal']
r=F(t['target_gap_radius_Ry']);eta=F(t['stored_vector_norm2_interval'][1]);K=F(p['measured']['stored_kernel_nonlinear_upper'])
qself=1-eta/r-K*r/2;qcontract=1-K*r;q=min(qself,qcontract);display=outward(q,False)
assert 0<F(display)<=q and qself<qcontract
lower=F(y['measured']['covariance_intervals'][18][18][0])/F(ym['basis_gram_upper'])
assert lower>F(19,10)**2 and F(19,10)>q
scenarios=[]
for trial in (F(9,10),F(95,100),F(96,100)):
 margin=r-trial*r-K*r*r/2-eta;contract=1-trial-K*r
 scenarios.append(dict(q0=float(trial),additional_eta_margin_Ry=[outward(margin,False),outward(margin,True)],strict_contraction_margin=[outward(contract,False),outward(contract,True)],planning_selfmap_pass=margin>=0,planning_contraction_pass=contract>0))
assert [x['planning_selfmap_pass'] for x in scenarios]==[True,True,False]
assert pins==[identity(R/n) for n in names]
result=dict(scope='Public endpoint planning replay for the already bounded fixed preconditioner; no new root certificate',inputs=pins,target_radius_Ry=float(r),eta_planning_proxy=float(eta),stored_kernel_K_upper=float(K),sufficient_q0_ceiling_lower=display,ceiling_exact=dict(numerator=q.numerator,denominator=q.denominator),nonlinear_reduction_in_q_allowance=[outward(K*r/2,False),outward(K*r/2,True)],scenarios=scenarios,fixed_inverse_two_norm_above_1p9=True,new_basis_inverse_K_transferred=False,actual_eta_certified=False,new_inverse_q0_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,new_native_kernel_calls=0,guarded_receipts_unchanged=a['all_terminal_receipt_count'],guarded_native_total_unchanged_s=a['new_guarded_after_s'],new_run_admitted=False,cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
