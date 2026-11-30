# Corrected independent full-basis gate replay002

Replay001 exited1 before producing a validation result: it compared the primary
unrounded exact congruence Gershgorin lower with Gershgorin computed from an
entrywise rounded matrix. Outward serialization can lower the latter slightly.
This is a validation assertion error, not evidence of an invalid primary bound.
Preserve replay001 and its failure. Its whole cost .61s/28901376B/zero swaps.

Replay002 retains every previous pin, triangular, rounded-row and exact selected
entry/trace check, and independently reconstructs all unrounded Gram intervals
using exact center/radius matrix products. Its unrounded row lower must support
the primary bound. No tolerance, fallback or weakened scientific criterion.
This is the appropriate correction because it checks the actual proof object;
rounding a proof bound down ad hoc would obscure the mismatch. No production
source/API changed. Forecast<30s/<64MiB additional saved analysis. Publish and
download-byte-verify this exact replacement recipe before executing. Acceptance
still requires replay success; all original scope limits remain.

```python
import json,math,hashlib,time,resource
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');start=time.perf_counter()
def ident(path):
 path=Path(path);h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return dict(path=str(path),bytes=path.stat().st_size,sha256=h.hexdigest())
x=json.loads((R/'full_basis_gate001_result.json').read_text())
for item in x['inputs']:assert ident(item['path'])==item
assert ident(x['transform_payload']['path'])==x['transform_payload']
payload=json.loads(Path(x['transform_payload']['path']).read_text());h=json.loads((R/'direct_gram001_result.json').read_text());moment=json.loads((R/'expanded_moment_full001_result.json').read_text())
trace_total=F(0);global_lower=F(1);exact_global_lower=F(1);controls=0
for side,block in enumerate(payload):
 Q=[[F(z) for z in row] for row in block['exact_binary64_upper_triangular_Q']];H=block['qualified_Gram_intervals'];original=h['raw']['blocks'][side]['gram_intervals']
 assert len(Q)==58 and all(len(row)==58 for row in Q)
 assert all(Q[i][i]>0 for i in range(58)) and all(Q[i][j]==0 for i in range(58) for j in range(i))
 lows=[]
 for i,row in enumerate(H):
  radius=sum((max(abs(F(pair[0])),abs(F(pair[1]))) for j,pair in enumerate(row) if j!=i),F(0));lows.append(F(row[i][0])-radius)
 global_lower=min(global_lower,min(lows))
 # Replay unrounded congruence with an independent exact center/radius form.
 C0=[];E0=[]
 for i in range(58):
  cc=[];ee=[]
  for j in range(58):
   lo=max(F(original[i][j][0]),F(original[j][i][0]));hi=min(F(original[i][j][1]),F(original[j][i][1]));assert lo<=hi
   cc.append((lo+hi)/2);ee.append((hi-lo)/2)
  C0.append(cc);E0.append(ee)
 def mm(A,B):return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
 qt=list(map(list,zip(*Q)));aq=[[abs(z) for z in row] for row in Q]
 center=mm(qt,mm(C0,Q));radius_matrix=mm(list(map(list,zip(*aq))),mm(E0,aq))
 lower=min(center[i][i]-radius_matrix[i][i]-sum((abs(center[i][j])+radius_matrix[i][j] for j in range(58) if j!=i),F(0)) for i in range(58))
 exact_global_lower=min(exact_global_lower,lower)
 # Direct exact outer-product interval contraction, without Gram helper.
 def symmetric_pair(matrix,i,j):return max(F(matrix[i][j][0]),F(matrix[j][i][0])),min(F(matrix[i][j][1]),F(matrix[j][i][1]))
 for i,j in [(0,0),(47,47),(48,48),(57,57),(0,57),(48,57)]:
  lo=hi=F(0)
  for k in range(58):
   for l in range(58):
    a,b=symmetric_pair(original,k,l);coefficient=Q[k][i]*Q[l][j];z=(a*coefficient,b*coefficient);lo+=min(z);hi+=max(z)
  assert F(H[i][j][0])<=lo<=hi<=F(H[i][j][1]);controls+=1
 C=moment['measured']['projected_square_blocks'][side];trace_upper=F(0)
 for k in range(48):
  for l in range(48):
   coefficient=sum((Q[k][j]*Q[l][j] for j in range(48)),F(0));a,b=symmetric_pair(C,k,l);trace_upper+=max(a*coefficient,b*coefficient)
 assert trace_upper<=F(x['blocks'][side]['prefix48_projected_energy_upper']);trace_total+=trace_upper
assert F(x['common_transformed_Gram_lower'])<=exact_global_lower and global_lower>0
w=x['threshold_exact'];witness=F(int(w['numerator']),int(w['denominator']));independent_threshold=F(x['common_transformed_Gram_lower'])*(F(x['complete_raw_L_square_interval'][0])-1)-trace_total
assert witness<=independent_threshold and F(x['strict_tail20_energy_upper_threshold_for_Frobenius_exclusion'])<=witness
result=dict(parent=ident(R/'full_basis_gate001_result.json'),all_input_identities_match=True,all116_triangular_diagonals_positive=True,all116_rounded_Gram_Gershgorin_rows_replayed=True,all116_unrounded_exact_center_radius_rows_replayed=True,rounded_matrix_bound_not_substituted=True,selected_exact_original_Gram_congruence_controls=controls,prefix96_covariance_trace_independently_upper_bounded=True,exact_threshold_witness_conservative=True,Gram_helper_not_called=True,tail_energy_not_computed=True,family_frobenius_certificate_excluded=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'full_basis_gate001_validation.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
