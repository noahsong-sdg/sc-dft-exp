# Independent saved-factor error-price validation001

Independently square and sum EVERY entry of U,Q,C exactly as integers at a common
power-of-two denominator; compare all six block sums to the primary streamed
roundoff intervals. No rounded floating square/sum or chunk gamma formula is
used in this independent sum. Expected23456418entries, one4096value buffer,
forecast<60s/<100MiB, no native kernel/material run or ledger charge. Record any
forecast overrun/failure; do not replace it silently. Recheck input hashes.

Re-derive stage rounding propagation in expanded multiplicative form using the
public outward factor-norm endpoints. This yields a separately conservative
price. Compare against primary published uppers allowing only their documented
final outward binary64 rounding, and adopt the independent reported upper for
planning. No physical/norm certificate follows; true D, forward A, input errors,
material ownership and actual power/residual remain separate requirements.
Publish/download-byte-verify exact whole recipe before execution.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'frozen_action_error_price001_validation.json';assert not out.exists()
x=json.loads((R/'frozen_action_error_price001_result.json').read_text())
for item in x['inputs']:assert identity(item['path'])==item
m=json.loads((R/'joint_proof_stream001_manifest.json').read_text());fm=json.loads(Path(m['native_manifest']).read_text());counts=x['counts'];rank=x['rank']
paths={'U':Path(fm['upath']),'Q':Path(m['paths']['q']),'C':Path(m['paths']['c'])}
# Exact integer accumulation at a dynamically common power-of-two denominator.
# Independent of rounded square products, additions or the primary gamma bound.
def exact_norms(path,lengths,repetitions):
 acc=[[0,0] for _ in lengths];sizes=[0]*len(lengths)
 with path.open('rb') as stream:
  for rep in range(repetitions):
   for side,length in enumerate(lengths):
    remain=length
    while remain:
     a=array.array('d');a.fromfile(stream,min(remain,4096));remain-=len(a)
     total,exponent=acc[side]
     for v in a:
      assert math.isfinite(v)
      numerator,denominator=v.as_integer_ratio();power=2*(denominator.bit_length()-1);term=numerator*numerator
      if power>exponent:total<<=power-exponent;exponent=power
      total+=term<<(exponent-power)
     acc[side]=[total,exponent];sizes[side]+=len(a)
  assert not stream.read(1)
 return [F(total,1<<power) for total,power in acc],sizes
exact={};verified=0
for label,path in paths.items():
 values,sizes=exact_norms(path,counts if label!='C' else [v*rank for v in counts],rank if label!='C' else 1)
 assert sizes==[v*rank for v in counts]
 for value,pair in zip(values,x['chunk_square_intervals'][label]):assert F(pair[0])<=value<=F(pair[1]);verified+=1
 exact[label]=[dict(numerator=str(v.numerator),denominator=str(v.denominator)) for v in values]
# Re-derive the propagation in expanded multiplicative form, using PUBLIC
# outward norm endpoints (therefore at least as conservative as the primary).
u=F(1,2**53);eta=F(1,2**1075)
def root(v):return F(sqrt_upper(outward(v,True)))
def g(k):return k*u/(1-k*u)
def t(k):return k*eta/(1-k*u)
def stage(m,U,L,W,D):
 P=L*D;gm=g(2*m);gr=g(2*rank)
 ca=((1+gm)*(1+u)-1)*P+(1+gm)*eta*root(F(m*rank));cb=t(2*m)*root(F(rank))
 da=(1+gr)*W*ca+gr*W*P;db=(1+gr)*W*cb+t(2*rank)*root(F(rank))
 return 1+U*W*P,(1+gr)*U*da+gr*(1+U*W*P),(1+gr)*U*db+t(2*rank)*root(F(m))
sq={k:[F(pair[1]) for pair in pairs] for k,pairs in x['chunk_square_intervals'].items()};D=list(map(F,x['d0_maxima']))
s0,a0,b0=stage(sum(counts),root(sum(sq['U'])),root(sum(sq['Q'])),F(x['W0_frobenius_upper']),max(D))
local=[stage(counts[s],root(sq['U'][s]),root(sq['C'][s]),F(x['Ws_frobenius_upper'][s]),D[s]) for s in range(2)]
S=max(v[0] for v in local);A=root(sum(v[1]**2 for v in local));B=root(sum(v[2]**2 for v in local))
a=S*a0+A*(s0+a0);b=S*b0+A*b0+B
# A published upper is at least its underlying exact rational quantity; allow
# the final single outward rounding when comparing the two conservative bounds.
assert math.nextafter(x['Bnew_roundoff_alpha_upper'],-math.inf)<=outward(a,True)
assert math.nextafter(x['Bnew_roundoff_beta_upper'],-math.inf)<=outward(b,True)
for item in x['inputs']:assert identity(item['path'])==item
result=dict(scope='Independent all-entry exact-integer factor-norm validation and expanded roundoff-price replay; no material or powered norm certificate',inputs=[identity(R/'frozen_action_error_price001_result.json'),identity(R/'FROZEN_ACTION_ERROR_VALIDATION001.md')],all_factor_entries_exactly_squared=3*sum(counts)*rank,side_norm_intervals_verified=verified,exact_squared_norms=exact,independent_Bnew_roundoff_alpha_upper=outward(a,True),independent_Bnew_roundoff_beta_upper=outward(b,True),independent_sign_vector_roundoff_upper=outward(a*root(F(sum(counts)))+b,True),true_derivative_or_forward_error_included=False,material_or_root_accepted=False,new_native_kernel_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='exact_squared_norms'},indent=2))
```
