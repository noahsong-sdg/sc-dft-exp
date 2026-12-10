# Complete ordinary E-action error pricing001

Before any expensive powered kernel chain, combine ordinary rounding with native
normalization and true-derivative input uncertainty. Saved2K fixed Bnew=T B0,
J=I-A D and E=I-Bnew J remain unchanged. This recipe admits no material action,
owner, power/certificate, cap expansion or root/response. One saved-data job,
forecast<30s/<100MiB, all134807columns, no new kernel calls. Publish/download-byte-
verify exact recipe first; preserve failure and actual cost, including overruns.

Use complete qualified A-column square uppers and every true-D interval. Exact
sums bound ||A||F,||A D0||F,||A D||F,||A(D0-D)||F and the normalization-underflow
term weighted by D0. The last error uses individual interval distances, not an
assumption that fixed D0 equals the true mathematical derivative.

For the existing stored_kernel_normalization_error derivation, write
|Ahat-A|<=kappa|Ahat|+alpha elementwise. Solve the norm inequalities to bound
||Ahat||F and||Ahat D0||F; zero diagonal blocks remain exact and do not receive
normalization error. This is relative to exact thermal weights and stored kernel,
not a bound on microscopic kernel construction or uncertain xi/Z/beta.

A proposed owner computes t=fl(D0*x), Aaction=ordered Ahat*t,
Jhat=fl(x-Aaction), Baction=the qualified frozen Bnew application to Jhat,
Ehat=fl(x-Baction). All fl operations require nearest binary64, gradual
underflow, no contraction/reassociation, finite intermediates, correct immutable
pins and complete forward coverage. No owner implementing these steps exists yet.
For t's component error <=u*D0*|x|+eta, the matrix action contribution is bounded
by u*||Ahat D0||F*||x||+eta*||Ahat||F*sqrt(n). Ordered dot errors add gamma_(2m)
times the corresponding nonnegative majorant and tiny(2m)*sqrt(n). Include
both subtractions explicitly. This yields error <=aE||x||+bE for ONE E action
on an exact input vector. Norm errors in persisted vector norm evaluation are
still a material-readback gate and must be added to observed norm upper inputs.

For computed first/second actions with certified observed norm uppers h1/h2,
delta1<=aE*sqrt(n)+bE and delta2<=M*delta1+aE*h1+bE, with existing M>=||E||.
The fixed E2 sign test then supplies M2=2*(h2+delta2), on its registered
probability event. For the fixed E3 test, expand errors as E2*e1+E*e2+e3,
giving delta3<=M2*delta1+M*(aE*h1+bE)+aE*h2+bE. This is sharper than using
M squared for the first error. Sharing probes is permitted by the union bound:
no independence between the E2/E3 failure EVENTS is assumed; each fixed matrix
still needs independent uniform signs independent of the matrix. The previously
registered two-test failure budget remains unchanged. This is conditional
planning, not adoption of a probabilistic physical guarantee. No matrix/power is
chosen adaptively using these probes.

Tables use HYPOTHETICAL h1/h2 values solely to locate useful observations.
They are not measurements or forecasts of actual E powers. Compare h2 with
q2/2-delta2 and h3 with .4-delta3; the k2 q target uses an old eta proxy and
still requires an OWN accepted eta. k3=.8 likewise needs its own eta target.
A negative sufficient margin only rejects that bound under its assumptions;
it does not establish actual numerical error, norm failure or nonexistence.

```python
import array,json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,require
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'complete_e_error_price001_result.json';assert not out.exists()
m,p,pins=accepted(R/'joint_proof_stream001_manifest.json',R/'joint_proof_stream001_result.json','proof','joint-proof-readback.json');counts=m['counts'];n=sum(counts)
a=json.loads((R/'a_curvature_budget001_result.json').read_text());d=json.loads((R/'occupation_derivative_input001_result.json').read_text());b=json.loads((R/'frozen_action_error_price001_result.json').read_text());v=json.loads((R/'frozen_action_error_price001_validation.json').read_text());gate=json.loads((R/'powered_inverse_gate001_result.json').read_text())
inputs=[R/name for name in ('joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','a_curvature_budget001_result.json','occupation_derivative_input001_result.json','frozen_action_error_price001_result.json','frozen_action_error_price001_validation.json','powered_inverse_gate001_result.json')]
for report in (a,d,b):
 for item in report['inputs']:assert identity(item['path'])==item
assert a['counts']==d['counts']==counts and a['state']==d['inputs'][0] and a['beta']==d['beta']
assert identity(a['payload']['path'])==a['payload'] and identity(d['payload']['path'])==d['payload']
require(pins,[Path(m['paths']['d0']),Path(d['payload']['path'])]);inputs += [Path(a['payload']['path']),Path(d['payload']['path']),Path(m['paths']['d0'])]
before=[identity(path) for path in inputs]
def load(path,count):
 assert Path(path).stat().st_size==8*count
 x=array.array('d');x.fromfile(Path(path).open('rb'),count);return x
sq=load(a['payload']['path'],2*n);der=load(d['payload']['path'],2*n);d0=load(m['paths']['d0'],n)
u=F(1,2**53);eta=F(1,2**1075)
def root(x):return F(sqrt_upper(outward(x,True)))
def gamma(k):return k*u/(1-k*u)
def tiny(k):return k*eta/(1-k*u)
AF2=F(0);L02=F(0);LT2=F(0);DD2=F(0);Dweighted2=F(0);dmax=F(0);maxerr=F(0)
for j in range(n):
 lo,hi=map(F,sq[2*j:2*j+2]);dl,dh=F(der[j]),F(der[n+j]);z=F(d0[j]);assert 0<=lo<=hi and 0<=dl<=dh<=1 and z>=0
 err=max(abs(z-dl),abs(z-dh));AF2+=hi;L02+=hi*z*z;LT2+=hi*dh*dh;DD2+=hi*err*err
 Dweighted2+=counts[1 if j<counts[0] else 0]*z*z;dmax=max(dmax,z);maxerr=max(maxerr,err)
AF,L0,LT,DD=map(root,(AF2,L02,LT2,DD2));eps=F(a['relative_thermal_weight_error_upper']);q=F(a['minimum_stored_Z_denominator_lower']);g3=gamma(3);rho=eps/(1-eps)
kappa=(g3+rho)/(1-g3);absalpha=(1+rho)*eta*((1+u)/(q*(1-u))+1)/(1-g3)
absnorm=absalpha*root(F(2*counts[0]*counts[1]));absweighted=absalpha*root(Dweighted2)
hAF=(AF+absnorm)/(1-kappa);hL0=(L0+absweighted)/(1-kappa)
# t=fl(D0 x), ordered Ahat t; max input count bounds both orientations.
g=gamma(2*max(counts));rt=root(F(n));difference=DD+kappa*hL0+absweighted
fa=difference+((1+g)*(1+u)-1)*hL0;fb=(1+g)*eta*hAF*rt+tiny(2*max(counts))*rt
# Jhat=fl(x-Aaction), then Ehat=fl(x-Bhat Jhat).
JN=1+LT;ja=(1+u)*fa+u*(1+LT);jb=(1+u)*fb+eta*rt
BN=F(b['Bnew_factor_norm_upper']);ba=F(v['independent_Bnew_roundoff_alpha_upper']);bb=F(v['independent_Bnew_roundoff_beta_upper'])
ea=(1+u)*(BN*ja+ba*(JN+ja))+u*(1+BN*JN);eb=(1+u)*((BN+ba)*jb+bb)+eta*rt
M=F(p['measured']['stored_kernel_defect_operator_upper']);e1=ea*rt+eb;q2=F(gate['rows'][1]['self_map_q_ceiling_using_proxy']);q3=F(4,5);rows=[]
for h1 in (F(1),F(4),F(16),F(64)):
 t2=ea*h1+eb;delta2=M*e1+t2
 for h2 in (F(0),F(1,8),F(1,4)):
  # If the fixed E2 test succeeds probabilistically, its norm upper can also
  # transport the FIRST action error through E2 in the fixed E3 test.
  M2=2*(h2+delta2);delta3=M2*e1+M*t2+ea*h2+eb
  rows.append(dict(assumed_observed_max_E1_norm=float(h1),assumed_observed_max_E2_norm=float(h2),E2_action_error_upper=outward(delta2,True),E2_norm_upper_conditional=outward(M2,True),E2_observed_norm_ceiling_for_proxy_target=outward(q2/2-delta2,False),E3_action_error_using_E2_bound_upper=outward(delta3,True),E3_observed_norm_ceiling_for_q_point8=outward(q3/2-delta3,False)))
assert before==[identity(path) for path in inputs]
result=dict(scope='Conditional complete ordinary E action error and fixed-power norm-padding price; no material action, q, eta or root accepted',inputs=before,counts=counts,all_input_columns=n,A_frobenius_upper=outward(AF,True),A_D0_frobenius_upper=outward(L0,True),A_trueD_frobenius_upper=outward(LT,True),A_D0_minus_trueD_frobenius_upper=outward(DD,True),max_storedD0_error_upper=outward(maxerr,True),native_normalization_relative_coefficient=outward(kappa,True),Ahat_frobenius_upper=outward(hAF,True),Ahat_D0_frobenius_upper=outward(hL0,True),forward_action_error_alpha_upper=outward(fa,True),forward_action_error_beta_upper=outward(fb,True),J_action_error_alpha_upper=outward(ja,True),J_action_error_beta_upper=outward(jb,True),E_action_error_alpha_upper=outward(ea,True),E_action_error_beta_upper=outward(eb,True),sign_vector_first_E_error_upper=outward(e1,True),pessimistic_two_step_padding_upper=outward(2*(2*M*e1+ea*e1+eb),True),fixed_E_norm_upper=float(M),planning_rows=rows,assumed_intermediate_norms_are_not_measured=True,E2_probability_event_required_for_E3_transport=True,probability_union_allocation_unchanged=True,true_D_vs_fixed_D0_included=True,stored_kernel_only=True,kernel_construction_error_enclosed=False,material_owner_qualified=False,powered_norm_certified=False,actual_eta_certified=False,physical_response_verified=False,new_native_kernel_calls=0,native_cap_increase_admitted=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='inputs'},indent=2))
```
