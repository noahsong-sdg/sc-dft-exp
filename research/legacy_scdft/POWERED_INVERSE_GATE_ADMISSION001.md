# Powered fixed-preconditioner alternative gate001

The112family Frobenius obstruction does not prove operator-norm failure. A new
full kernel sweep solely to extend that obstruction to116directions has limited
value. Price a route that can certify the existing explicit fixed Bnew, even
when its one-step Euclidean norm exceeds1. This is a conditional design, not
admission of material actions, a budget increase or probabilistic acceptance.

Freeze J0=I-AD at the same2K state, B=Bnew=T B0 with chosen point factors exactly
as JOINT_COLUMN_ALGEBRA001; E=I-BJ0. Do not use stream_inverse_action.solve_small:
that applies a different inverse-of-low-rank definition and omits the T factor.
For fixed integer k, Pk=(I+E+...+E^(k-1))B gives I-PkJ0=E^k by telescoping.
No symmetry, exact inverse, invariant basis or adjoint is required. If a valid
bound qk>=||E^k||2 is<1, this supplies the relevant linear certificate. The
nonlinear bound is Kk<=sum(M^j)*K0 for qualified M>=||E||2. Own eta_k=||PkF0||
requires new application/error bounds: a previous residual cannot be transferred.
Old eta is a planning proxy only. Price its coarse amplification to show when
that proxy already fails the target radius, and a prospective k3,q=.8 eta gate.

A prospective finite-sign norm test avoids silently treating machine Gaussian
samples as continuous normals. For fixed matrix H, top unit right singular v,
X=(v^T sign)^2 has EX=1 and EX²=3-2sum(v_i^4)<=3. Paley-Zygmund at1/4 gives
Pr(X>=1/4)>=3/16. Thus ||H||2<=2max_i||H sign_i||2 except with probability
(13/16)^s for independent uniform signs independent of H. With rigorous action
norm uppers the same statement holds. Register k2/k3 only and split a2^-40
failure budget in half. Selecting an inverse or power adaptively requires fresh
independent tests or an explicit union bound. This is a proposed confidence
contract, not an already adopted deterministic physical guarantee. OS/PRNG
sampling assumptions and all arithmetic errors must be made explicit later.

Primary precedent for matrix-vector randomized norm verification: Halko,
Martinsson and Tropp, Lemma4.1 (Gaussian test, different distribution),
https://arxiv.org/abs/0909.4061 . The finite-sign bound above is derived here;
do not attribute that formula to their Gaussian lemma. Physical measurements,
current functional, grids,4K and reference remain necessary independent gates.

The existing enrichment action source caps13RHS, so this route needs a separate
versioned bounded forward-action owner and tests; no silent widening. A source
fixture/partial pilot must measure timing/memory and certify action errors before
any full sweep/cap decision. Existing native costs are not a measured forecast
for many RHS. Current293.036s headroom cannot admit a full kernel sweep. Merely
fitting inside the conditional16h ceiling is not authorization to spend it.

Prospective exact saved scalar pricing below: forecast<5s/<64MiB, no nativecall,
source modification/build/cap expansion. Publish/download-byte-verify recipe
before execution. The calculation derives thresholds, not a material result.

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'powered_inverse_gate001_result.json';assert not out.exists()
m,p,pins=accepted(R/'joint_proof_stream001_manifest.json',R/'joint_proof_stream001_result.json','proof','joint-proof-readback.json');assert p['independent_persisted_recheck'] and p['measured']['complete_stored_kernel_operator_bounds']
x=json.loads((R/'conditioning_next_gate001_result.json').read_text());assert x['actual_eta_certified'] is False
for item in x['inputs']:assert identity(item['path'])==item
M=F(p['measured']['stored_kernel_defect_operator_upper']);K=F(p['measured']['stored_kernel_nonlinear_upper']);r=F(x['target_radius_Ry']);eta=F(x['eta_planning_proxy']);assert K==F(x['stored_kernel_K_upper'])
rows=[];S=F(0)
for k in range(1,5):
 S+=M**(k-1);KK=S*K;proxy=S*eta;selfmap=1-proxy/r-KK*r/2;strict=1-KK*r
 rows.append(dict(power=k,geometric_sum_upper=outward(S,True),K_power_upper=outward(KK,True),eta_coarse_proxy_upper=outward(proxy,True),self_map_q_ceiling_using_proxy=outward(selfmap,False),strict_contraction_q_ceiling=outward(strict,False),coarse_proxy_radius_feasible=selfmap>0))
per_test_target=F(1,2**41);probes=1
while F(13,16)**probes>per_test_target:probes+=1
assert 2*F(13,16)**probes<=F(1,2**40)
k=3;S=sum((M**j for j in range(k)),F(0));KK=S*K;q=F(4,5);margin=r*(1-q)-KK*r*r/2
charge=json.loads((R/'projected_inverse_tile001_terminal_accounting.json').read_text());headroom=F(57600)-F(charge['combined_guarded_after_s']);n=134807
result=dict(scope='Conditional powered fixed-preconditioner algebra/probability/radius pricing; no material action or statistical certificate',fixed_preconditioner='Bnew=T B0 from JOINT_COLUMN_ALGEBRA001, chosen exact stored W0/Ws/C/U/Q/D0; not solve_small inverse',inputs=[identity(R/name) for name in ('joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','conditioning_next_gate001_result.json','JOINT_COLUMN_ALGEBRA001.md','projected_inverse_tile001_terminal_accounting.json','POWERED_INVERSE_GATE_ADMISSION001.md')],old_E_norm_upper=float(M),old_K_upper=float(K),target_radius_Ry=float(r),rows=rows,power3_target_q=float(q),power3_actual_eta_upper_required=outward(margin,False),power3_strict_contraction_at_target=q+KK*r<1,own_powered_eta_not_measured=True,own_powered_q_not_measured=True,sign_probe_factor=2,probe_columns_for_each_of_two_fixed_powers=probes,per_test_failure_exact=dict(numerator=str((F(13,16)**probes).numerator),denominator=str((F(13,16)**probes).denominator)),two_test_union_failure_at_most='2^-40 assuming independent uniform signs independent of frozen matrices and valid action enclosures',two_test_union_failure_upper=outward(2*F(13,16)**probes,True),one_probe_matrix_bytes=8*n*probes,one_probe_file_under256MiB=8*n*probes<256*1024**2,conditional16h_remaining_s=outward(headroom,False),current_native_cap_unchanged_s=42000,current_remaining_s=charge['remaining_new_guarded_s'],operator_source_limit_existing_enrichment=13,operator_source_limit_extension_admitted=False,full_material_timing_established=False,budget_increase_admitted=False,native_run_admitted=False,kernel_construction_error_enclosed=False,conditioned_equilibrium_verified=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
