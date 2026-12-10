# Independent complete E error-price validation001

Recompute all five weighted squared-norm sums on ALL134807columns using exact
integer products and common power-of-two denominators. This differs from the
primary Fraction summation. Re-derive scalar propagation in expanded algebraic
form and require exact equality of all fifteen outward scalar fields, sixty
planning fields and the pessimistic padding, with no numeric tolerance. Two
noncommuting exact-vector controls verify the E2/E3 error-transport identities.
Rehash all input bindings before/after. Forecast<30s/<100MiB, one saved-data job,
no native kernels/material admission/cap charge. Publish/download-byte-verify
exact recipe before execution and preserve any failure/overrun. Acceptance is
of conditional arithmetic price only, not of an actual action, q,eta or root.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'complete_e_error_price001_validation.json';assert not out.exists()
x=json.loads((R/'complete_e_error_price001_result.json').read_text())
for item in x['inputs']:assert identity(item['path'])==item
m=json.loads((R/'joint_proof_stream001_manifest.json').read_text());a=json.loads((R/'a_curvature_budget001_result.json').read_text());d=json.loads((R/'occupation_derivative_input001_result.json').read_text());b=json.loads((R/'frozen_action_error_price001_result.json').read_text());v=json.loads((R/'frozen_action_error_price001_validation.json').read_text());gate=json.loads((R/'powered_inverse_gate001_result.json').read_text());p=json.loads((R/'joint_proof_stream001_result.json').read_text())
counts=x['counts'];n=sum(counts)
def load(path,count):
 values=array.array('d');values.fromfile(Path(path).open('rb'),count);assert Path(path).stat().st_size==8*count;return values
sq=load(a['payload']['path'],2*n);der=load(d['payload']['path'],2*n);diag=load(m['paths']['d0'],n)
def dyadic(value):
 num,den=float(value).as_integer_ratio();return num,den.bit_length()-1
acc=[[0,0] for _ in range(5)]
def collect(slot,num,power):
 total,scale=acc[slot]
 if power>scale:total<<=power-scale;scale=power
 total+=num<<(scale-power);acc[slot]=[total,scale]
maximum=F(0)
for j in range(n):
 s,se=dyadic(sq[2*j+1]);z,ze=dyadic(diag[j]);lo,le=dyadic(der[j]);hi,he=dyadic(der[n+j])
 assert 0<=sq[2*j]<=sq[2*j+1] and 0<=der[j]<=der[n+j]<=1 and diag[j]>=0
 common=max(ze,le,he);zz=z<<(common-ze);ll=lo<<(common-le);hh=hi<<(common-he);err=max(abs(zz-ll),abs(zz-hh));maximum=max(maximum,F(err,1<<common))
 collect(0,s,se);collect(1,s*z*z,se+2*ze);collect(2,s*hi*hi,se+2*he);collect(3,s*err*err,se+2*common)
 collect(4,counts[1 if j<counts[0] else 0]*z*z,2*ze)
values=[F(total,1<<power) for total,power in acc]
def root(value):return F(sqrt_upper(outward(value,True)))
AF,L0,LT,DD=map(root,values[:4]);u=F(1,2**53);eta=F(1,2**1075);eps=F(a['relative_thermal_weight_error_upper']);q=F(a['minimum_stored_Z_denominator_lower'])
def g(k):return k*u/(1-k*u)
def t(k):return k*eta/(1-k*u)
# Expanded forms differ from the primary pipeline's combined expressions.
rho=eps/(1-eps);kap=(g(3)+rho)/(1-g(3));absolute=(1+rho)/(1-g(3))*eta*((1+u)/(q*(1-u))+1)
weighted=absolute*root(values[4]);hA=(AF+absolute*root(F(2*counts[0]*counts[1])))/(1-kap);hL=(L0+weighted)/(1-kap);gm=g(2*max(counts));rt=root(F(n))
fa=DD+kap*hL+weighted+(gm+u+gm*u)*hL;fb=eta*hA*rt+gm*eta*hA*rt+t(2*max(counts))*rt
ja=fa+u*fa+u+u*LT;jb=fb+u*fb+eta*rt;JN=1+LT
BN=F(b['Bnew_factor_norm_upper']);ba=F(v['independent_Bnew_roundoff_alpha_upper']);bb=F(v['independent_Bnew_roundoff_beta_upper'])
ea=(BN+ba)*(1+u)*ja+ba*(1+u)*JN+u*(1+BN*JN);eb=(BN+ba)*(1+u)*jb+(1+u)*bb+eta*rt
scalar={'A_frobenius_upper':AF,'A_D0_frobenius_upper':L0,'A_trueD_frobenius_upper':LT,'A_D0_minus_trueD_frobenius_upper':DD,'max_storedD0_error_upper':maximum,'native_normalization_relative_coefficient':kap,'Ahat_frobenius_upper':hA,'Ahat_D0_frobenius_upper':hL,'forward_action_error_alpha_upper':fa,'forward_action_error_beta_upper':fb,'J_action_error_alpha_upper':ja,'J_action_error_beta_upper':jb,'E_action_error_alpha_upper':ea,'E_action_error_beta_upper':eb,'sign_vector_first_E_error_upper':ea*rt+eb}
for key,val in scalar.items():assert x[key]==outward(val,True),key
M=F(p['measured']['stored_kernel_defect_operator_upper']);q2=F(gate['rows'][1]['self_map_q_ceiling_using_proxy']);e1=ea*rt+eb;comparisons=0
for row in x['planning_rows']:
 h1=F(row['assumed_observed_max_E1_norm']);h2=F(row['assumed_observed_max_E2_norm']);e2=ea*h1+eb;delta2=M*e1+e2;M2=2*h2+2*delta2;delta3=M2*e1+M*e2+ea*h2+eb
 expected={'E2_action_error_upper':(delta2,True),'E2_norm_upper_conditional':(M2,True),'E2_observed_norm_ceiling_for_proxy_target':(q2/2-delta2,False),'E3_action_error_using_E2_bound_upper':(delta3,True),'E3_observed_norm_ceiling_for_q_point8':(F(2,5)-delta3,False)}
 for key,(val,up) in expected.items():assert row[key]==outward(val,up),(key,h1,h2);comparisons+=1
assert x['pessimistic_two_step_padding_upper']==outward(4*M*e1+2*ea*e1+2*eb,True)
# Independent noncommuting exact error-transport control for powers2 and3.
def mv(A,z):return [sum((a*b for a,b in zip(row,z)),F(0)) for row in A]
def add(z,w):return [a+b for a,b in zip(z,w)]
E=[[F(1,3),F(2,5)],[F(-3,7),F(1,11)]];z=[F(2),F(-1)];e=[[F(1,17),F(-1,19)],[F(-1,23),F(1,29)],[F(1,31),F(-1,37)]]
z1=add(mv(E,z),e[0]);z2=add(mv(E,z1),e[1]);z3=add(mv(E,z2),e[2])
assert z2==add(mv(E,mv(E,z)),add(mv(E,e[0]),e[1]))
assert z3==add(mv(E,mv(E,mv(E,z))),add(add(mv(E,mv(E,e[0])),mv(E,e[1])),e[2]))
for item in x['inputs']:assert identity(item['path'])==item
result=dict(scope='Independent exact-integer all-column weighted sums and expanded complete E-price replay only',inputs=[identity(R/'complete_e_error_price001_result.json'),identity(R/'COMPLETE_E_ERROR_VALIDATION001.md')],exact_input_columns=n,integer_weighted_totals=[dict(numerator=str(f.numerator),denominator=str(f.denominator)) for f in values],exact_scalar_fields_matched=len(scalar),exact_planning_fields_matched=comparisons,pessimistic_padding_match=True,noncommuting_error_transport_controls=2,no_numeric_tolerance_used=True,material_q_eta_root_or_response_accepted=False,new_native_kernel_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='integer_weighted_totals'},indent=2))
```
