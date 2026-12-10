# Prospective complete powered eta scalar price001

No material/native build/raw input scan. Forecast<5s/<50MiB RSS, one scalar
process. Public recipe byte verification precedes execution. All hypothetical
norms below are planning assumptions, never observed material values.

Let t0=computed B*Fhat, t1=computed E*t0, t2=computed E*t1, and s be two
ordinary binary64 vector additions (t0+t1)+t2. For exact v=B*F0, define
rho0=t0-v, e1=t1-E*t0, e2=t2-E*t1. Exact expansion gives
s_exact-P3*F0=(I+E+E2)*rho0+(I+E)*e1+e2.
Thus with certified M>=||E||, M2>=||E2|| and observed norm uppers hF,h0,h1,h2:

    delta0 = Bnorm*deltaF + alphaB*hF + betaB
    delta_sum = (1+M+M2)*delta0 + (1+M)*(alphaE*h0+betaE)
                + alphaE*h1+betaE + gamma2*(h0+h1+h2)
                + 2*eta/(1-2*u)*sqrt(n).

The last two terms enclose the two vector additions, including gradual
underflow. Norm readback errors must be included in observed h/s norm uppers.
Then eta3<=||s||upper+delta_sum. The same fixed E2 event already registered for
q2/q3 bounds initial residual transport; no additional/adaptive test is added.
The conservative nonlinear bound can use K3<=(1+M+M2)*K0. At fixed radius r and
q3=.8 require eta3<=r*(1-q3)-K3*r*r/2 and q3+K3*r<1.
All immutable factors/inputs, complete coverage, strict arithmetic and stored-K
premises remain necessary. Kernel-construction error/physical response excluded.

The grid uses hF=1e-8 and h0=h1=h2 in {1e-9,1e-8,1e-7}, and the PREVIOUS
hypothetical M2 from sign-action norms4,.125. These are neither measured nor
predicted material norms. Reject any attempt to adopt these planning rows as eta.

```python
import hashlib,json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'research')
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();R=Path('research')
names=['balanced_residual_price001_result.json','complete_e_error_price001_result.json','frozen_action_error_price001_result.json','frozen_action_error_price001_validation.json','powered_inverse_gate001_result.json']
paths=[R/x for x in names];a,e,b,bv,p=[json.loads(x.read_text()) for x in paths]
u=F(1,2**53);tiny=F(1,2**1075);n=134807;root=F(sqrt_upper(outward(F(n),True)))
M=F(e['fixed_E_norm_upper']);M2=F(next(x for x in e['planning_rows'] if x['assumed_observed_max_E1_norm']==4 and x['assumed_observed_max_E2_norm']==.125)['E2_norm_upper_conditional'])
S=1+M+M2;ab=F(bv['independent_Bnew_roundoff_alpha_upper']);bb=F(bv['independent_Bnew_roundoff_beta_upper']);ae=F(e['E_action_error_alpha_upper']);be=F(e['E_action_error_beta_upper'])
d0=F(a['conditional_B_times_residual_error_upper'])+ab*F(1,10**8)+bb
r=F(p['target_radius_Ry']);K3=S*F(p['old_K_upper']);q=F(4,5);allow=r*(1-q)-K3*r*r/2
rows=[]
for power in (9,8,7):
 h=F(1,10**power);addition=2*u/(1-2*u)*3*h+2*tiny/(1-2*u)*root
 delta=S*d0+(1+M)*(ae*h+be)+ae*h+be+addition
 rows.append(dict(assumed_each_t0_t1_t2_norm=float(h),initial_BF_error_upper=outward(d0,True),powered_sum_error_upper=outward(delta,True),observed_sum_norm_ceiling=outward(allow-delta,False),positive_planning_margin=allow>delta))
result=dict(scope='Conditional complete P3F scalar error price only; hypothetical norms, not material eta',inputs=[dict(path=str(x),sha256=hashlib.sha256(x.read_bytes()).hexdigest()) for x in paths],assumed_Fhat_norm=1e-8,assumed_E2_norm_upper=float(M2),transport_sum_upper=outward(S,True),conditional_K3_upper=outward(K3,True),conditional_eta3_allowed_lower=outward(allow,False),strict_contraction_at_assumed_q=bool(q+K3*r<1),rows=rows,norm_assumptions_measured=False,actual_eta_certified=False,kernel_construction_error_enclosed=False,new_native_kernel_calls=0,native_cap_increase_admitted=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
(R/'powered_eta_price001_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
