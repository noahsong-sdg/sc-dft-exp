# Balanced residual reduction: prospective scalar price001

Scope: price a proposed single-RHS method from public saved scalar bounds only.
No kernel, native build, raw input scan, material admission or implementation.
Forecast: <5 seconds, <50 MiB RSS; one process, no system/app changes.

For each output, pad the opposite-side inputs to p=2**ceil(log2(m)).
Round each K*chi product once, then reduce on a complete balanced binary tree.
Each leaf traverses d=1+log2(p) rounding steps. Under finite binary64,
nearest/gradual arithmetic, no reassociation/FMA, the relative contribution is
bounded by gamma_d=d*u/(1-d*u). At most 2*p-1 operation-local additive errors
of magnitude eta=2**-1075 each propagate through at most d factors (1+u).
Thus absolute dot error <= gamma_d*sum(abs(K*chi)) +
(2*p-1)*eta*(1+u)**d. Zero padding is exact; this deliberately overcounts it.
A carry-bin implementation must preserve this tree, including its final merge;
an arbitrary fold of occupied bins is not automatically this depth bound.

Use the previous normalized-image/subtraction inequalities unchanged, with
this dot bound and the existing exact-weight input error. Cauchy-Schwarz
bounds the vector of absolute normalized sums by A_F*||phi||. The qmin bound
converts raw dot underflow to normalized units. This is conditional stored-K
arithmetic, excluding kernel construction and unqualified compiled behavior.
Compare the B-amplified input error with the existing few-e-9 eta budget;
that comparison is necessary, never sufficient (B evaluation and powered
transport remain). Estimated carry scratch is right_count*(log2(p)+1)*8
bytes, excluding all other arrays; it is not measured process memory.

Execute exactly this scalar recipe after public byte verification:

```python
import hashlib,json,resource,time
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,'research')
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();R=Path('research')
names=['nonlinear_weight_price001_result.json','complete_e_error_price001_result.json','a_curvature_budget001_result.json']
paths=[R/x for x in names];a,e,c=[json.loads(p.read_text()) for p in paths]
m=max(a['counts']);n=sum(a['counts']);depth=(m-1).bit_length();p=2**depth;d=depth+1
u=F(1,2**53);eta=F(1,2**1075);AF=F(e['A_frobenius_upper']);eff=F(a['effective_native_phi_norm_upper']);err=F(a['effective_phi_input_error_norm_upper']);gn=F(a['gap_norm_upper']);BN=F(a['B_factor_norm_upper']);q=F(c['minimum_stored_Z_denominator_lower']);rt=F(sqrt_upper(outward(F(n),True)))
gamma=d*u/(1-d*u);tiny=(2*p-1)*eta*(1+u)**d
dot=gamma*AF*eff+tiny*rt/q
image=(1+u)/(1-u)*dot+2*u/(1-u)*AF*eff+eta*rt
res=AF*err+(1+u)*image+u*(AF*eff+gn)+eta*rt
out=dict(scope='Conditional balanced-tree scalar planning only; not implemented or certified eta',inputs=[dict(path=str(x),sha256=hashlib.sha256(x.read_bytes()).hexdigest()) for x in paths],padded_leaves=p,product_plus_add_path=d,underflow_operation_ceiling=2*p-1,conditional_residual_error_upper=outward(res,True),conditional_B_times_residual_error_upper=outward(BN*res,True),carry_bin_scratch_bytes=m*(depth+1)*8,extra_full_kernel_sweeps_proposed=0,material_eta_certified=False,kernel_construction_error_enclosed=False,new_native_kernel_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
(R/'balanced_residual_price001_result.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
