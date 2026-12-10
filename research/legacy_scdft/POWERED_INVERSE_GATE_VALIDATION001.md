# Independent powered-gate verification001

Reprice all4radius rows with100digit Decimal; check probe count minimality by
integer powers, independent of the primary Fraction loop. Exhaustively verify
second/fourth sign moments and the derived small-ball inequality on28finite
integer-vector fixtures. Check16exact noncommuting matrix telescoping identities.
These validate the new arithmetic/confidence rule only; the universal identities
also require the mathematical derivation in the admission document. They provide
no material efficacy, action-error, actual independence or physical evidence.
Forecast<2s/<40MiB saved work, no nativecalls. Publish/download-byte-verify exact
recipe before execution. Scientific goal remains incomplete.

```python
import itertools,json,math,resource,time
from decimal import Decimal,localcontext
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');start=time.perf_counter();x=json.loads((R/'powered_inverse_gate001_result.json').read_text())
with localcontext() as ctx:
 ctx.prec=100
 M=Decimal.from_float(x['old_E_norm_upper']);K=Decimal.from_float(x['old_K_upper']);r=Decimal.from_float(x['target_radius_Ry']);base=json.loads((R/'conditioning_next_gate001_result.json').read_text());eta=Decimal.from_float(base['eta_planning_proxy']);S=Decimal(0)
 for record in x['rows']:
  k=record['power'];S+=M**(k-1);kk=S*K;proxy=S*eta;ceiling=1-proxy/r-kk*r/2
  assert Decimal.from_float(record['K_power_upper'])>=kk
  assert Decimal.from_float(record['eta_coarse_proxy_upper'])>=proxy
  assert Decimal.from_float(record['self_map_q_ceiling_using_proxy'])<=ceiling
  assert (ceiling>0)==record['coarse_proxy_radius_feasible']
 kk=(1+M+M*M)*K;eta_limit=r*(Decimal(1)/5)-kk*r*r/2
 assert Decimal.from_float(x['power3_actual_eta_upper_required'])<=eta_limit
s=x['probe_columns_for_each_of_two_fixed_powers'];assert 2*13**s*2**40<=16**s and 2*13**(s-1)*2**40>16**(s-1)
# Exhaustive exact sign moments and the small-ball inequality on finite fixtures.
checks=0;sign_vectors=0
for n in range(2,9):
 for seed in range(1,5):
  v=[((3*i+seed)%7)-3 for i in range(n)];norm2=sum(a*a for a in v);assert norm2>0
  sums=[sum(a*b for a,b in zip(v,sign)) for sign in itertools.product((-1,1),repeat=n)];count=2**n
  assert sum(a*a for a in sums)==count*norm2
  assert sum(a**4 for a in sums)==count*(3*norm2**2-2*sum(a**4 for a in v))
  successes=sum(4*a*a>=norm2 for a in sums);assert 16*successes>=3*count
  checks+=1;sign_vectors+=count
# Exact noncommuting matrix check of I-PkJ=E^k, not a material solver test.
def mm(a,b):return [[sum((u*v for u,v in zip(row,col)),F(0)) for col in zip(*b)] for row in a]
def plus(a,b,sign=1):return [[u+sign*v for u,v in zip(row,col)] for row,col in zip(a,b)]
I=[[F(i==j) for j in range(3)] for i in range(3)];algebra=0
for seed in range(1,5):
 B=[[F((i*3+j+seed)%7-3,11) for j in range(3)] for i in range(3)];J=[[F((i+j*2+seed)%5-2,13) for j in range(3)] for i in range(3)];E=plus(I,mm(B,J),-1);power=I;partial=[[F(0)]*3 for _ in range(3)]
 for k in range(1,5):
  partial=plus(partial,power);power=mm(power,E);P=mm(partial,B);assert plus(I,mm(P,J),-1)==power;algebra+=1
result=dict(scope='Independent exact/Decimal gate verification; no material actions',all_four_decimal_radius_rows_pass=True,power3_eta_threshold_pass=True,minimal_probe_count_integer_check=True,finite_sign_moment_fixtures=checks,exhaustive_sign_vectors=sign_vectors,noncommuting_power_identities=algebra,own_material_q_or_eta_measured=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
p=R/'powered_inverse_gate001_validation.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
