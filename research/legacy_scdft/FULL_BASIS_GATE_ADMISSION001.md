# Full116 basis missing-energy gate001

Prospective saved analysis: qualify an invertible fixed binary64 upper-triangular
change of basis Q from the actual58-direction Gram on each side. A floating
Cholesky/inverse supplies only candidate entries; exact outward interval Gram
contraction and Gershgorin provide the proof. No exact whitening assumption.
The first48 columns involve only the accepted48-direction prefix. Transform its
complete covariance intervals to bound the known96-direction projected energy.
Derive the missing20-direction energy threshold needed to exclude a full116
family Frobenius certificate. This narrows the next data requirement, not a
coefficient fit, an actual tail evaluation or a norm/root/physical result.

Forecast<90s/<96MiB extra saved analysis; no native calls/guard/build/cap increase.
One process, small matrices and streaming parent hashes; unrelated apps left
untouched. Publish/download-byte-verify exact recipe before execution. Do not
silently recover from nonpositive pivots or a failed interval Gram proof.
Store microscopic transforms locally; publish pins, bounds and cost only.

```python
import json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from projected_gram_enclosure import projected_gram
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'full_basis_gate001_result.json';root=R/'raw/full-basis-gate-001';assert not out.exists() and not root.exists()
m,r,pins=accepted(R/'expanded_moment_full001_manifest.json',R/'expanded_moment_full001_result.json','moment','inverse-moment-readback.json')
assert r['independent_persisted_recheck'] and r['full_input_coverage'] and r['independent_persisted_column_checks']==134807
assert r['measured']['projected_rows']==96 and m['rank']==58 and m['counts']==[66867,67940]
hpath=R/'direct_gram001_result.json';h=json.loads(hpath.read_text());p=json.loads((R/'basis_point_full001_result.json').read_text());assert p['parent']==identity(hpath) and h['persisted_full_covariance_replay_matches']
screen=json.loads(Path(m['screen_result']).read_text());S=[next(c['transform_rows'] for c in b['candidates'] if c['width']==58) for b in screen['blocks']]
assert all([[row[j] for j in range(48)] for row in s]==old for s,old in zip(S,m['transforms']))
assert len(h['raw']['blocks'])==2 and [b['states'] for b in h['raw']['blocks']]==m['counts']
# Numerical candidate only; exact outward Gram computation below qualifies it.
def whitener(H):
 n=len(H);L=[[0.]*n for _ in range(n)]
 for i in range(n):
  for j in range(i+1):
   value=(H[i][j][0]+H[i][j][1])/2-math.fsum(L[i][k]*L[j][k] for k in range(j))
   if i==j:assert value>0;L[i][j]=math.sqrt(value)
   else:L[i][j]=value/L[j][j]
 Q=[[0.]*n for _ in range(n)]
 for j in range(n):
  for i in range(n-1,-1,-1):Q[i][j]=((1. if i==j else 0.)-math.fsum(L[k][i]*Q[k][j] for k in range(i+1,n)))/L[i][i]
 assert all(Q[i][i]>0 and math.isfinite(Q[i][i]) for i in range(n)) and all(Q[i][j]==0 for i in range(n) for j in range(i))
 return Q
blocks=[];payload=[];prefix_upper=F(0);gram_lower=F(1)
for side in range(2):
 H=h['raw']['blocks'][side]['gram_intervals'];Q=whitener(H);bounded=projected_gram(H,Q);assert bounded['positive_lower_bound']
 a=F(bounded['gram_eigenvalue_lower']);gram_lower=min(gram_lower,a)
 C=r['measured']['projected_square_blocks'][side];assert len(C)==48 and all(len(row)==48 for row in C)
 prefix=projected_gram(C,[row[:48] for row in Q[:48]])
 trace=sum((F(prefix['gram_intervals'][i][i][1]) for i in range(48)),F(0));prefix_upper+=trace
 blocks.append(dict(side=side+1,full_basis_directions=58,transformed_Gram_lower=bounded['gram_eigenvalue_lower'],transformed_Gram_upper=bounded['gram_eigenvalue_upper'],prefix48_projected_energy_upper=outward(trace,True),remaining_directions=10))
 payload.append(dict(side=side+1,exact_binary64_upper_triangular_Q=Q,qualified_Gram_intervals=bounded['gram_intervals']))
raw=r['measured']['raw_square'];assert raw[0]>1
headroom=gram_lower*(F(raw[0])-1)-prefix_upper
check_pins(m)
inputs=[R/'expanded_moment_full001_manifest.json',R/'expanded_moment_full001_result.json',hpath,R/'basis_point_full001_result.json',Path(m['screen_result']),R/'FULL_BASIS_GATE_ADMISSION001.md',R/'projected_gram_enclosure.py']
root.mkdir();path=root/'basis-transforms.json';path.write_text(json.dumps(payload,allow_nan=False)+'\n')
result=dict(scope='Full116 basis Gram qualification and missing20-direction energy threshold only',inputs=[identity(p) for p in inputs],transform_payload=identity(path),blocks=blocks,complete_raw_L_square_interval=raw,common_transformed_Gram_lower=outward(gram_lower,False),prefix96_projected_energy_upper=outward(prefix_upper,True),strict_tail20_energy_upper_threshold_for_Frobenius_exclusion=outward(headroom,False),threshold_exact=dict(numerator=str(headroom.numerator),denominator=str(headroom.denominator)),proof='Every K: ||I-(I+ZKZ^T)(I-L)||F^2 >= Rlo-(prefix_energy_upper+tail_energy_upper)/a. Q is fixed invertible binary64; Gram(ZQ)>=aI>0. A tail upper below a*(Rlo-1)-prefix_upper excludes this family Frobenius certificate, not operator norm or roots.',tail_energy_not_computed=True,family_frobenius_certificate_excluded=False,material_inverse_selected=False,operator_norm_failure_proved=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
