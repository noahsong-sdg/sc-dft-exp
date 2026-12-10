# Prospective independent Gram positivity validation

Fraction-free Sylvester audit passed lower1/8 and1/16 for the two58Gram blocks.
Before adoption, reconstruct the same EXACT shifted midpoint and independently
perform rational Schur/LDL elimination, with all58pivots strictlypositive on
each side. No Bareiss helper used. Verify exact radius/condition inequalities,
all parent/result/recipe bytes before/after. This validates spectral witnesses
on the accepted full replay matrices, not another rawU formation/nativepass.
Forecast<60s/<64MiB, record actualcost; no newkernels/guard/cap/source edits.
Publicbyteverify this recipe/manifest/parent before execution.

```python
from pathlib import Path
from fractions import Fraction as F
import json,sys,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R));from inverse_material_run import identity
start=time.perf_counter();mp=R/'direct_gram001_spectral_validation_manifest.json';m=json.loads(mp.read_text());assert m['recipe']==identity(__file__)
for p in m['files']:assert identity(p['path'])==p
p=R/'direct_gram001_spectral.json';r=json.loads(p.read_text());parent=json.loads((R/'direct_gram001_result.json').read_text());checks=[]
for spectral,block in zip(r['blocks'],parent['raw']['blocks']):
 pairs=[[(F(lo),F(hi)) for lo,hi in row] for row in block['gram_intervals']];n=len(pairs);assert n==58
 for i in range(n):
  for j in range(i):
   lo=max(pairs[i][j][0],pairs[j][i][0]);hi=min(pairs[i][j][1],pairs[j][i][1]);assert lo<=hi;pairs[i][j]=pairs[j][i]=(lo,hi)
 radius=max(sum(((hi-lo)/2 for lo,hi in row),F(0)) for row in pairs);a=F(spectral['gram_lower_certified']);assert a>0 and spectral['positive_lower_bound']
 mat=[[(lo+hi)/2-((radius+a) if i==j else F(0)) for j,(lo,hi) in enumerate(row)] for i,row in enumerate(pairs)];pivots=[]
 # Independent exact rational Schur/LDL elimination; no Bareiss helper.
 for k in range(n):
  pivot=mat[k][k];assert pivot>0;pivots.append(pivot)
  for i in range(k+1,n):
   for j in range(i,n):mat[i][j]=mat[j][i]=mat[i][j]-mat[i][k]*mat[j][k]/pivot
 assert F(spectral['midpoint_perturbation_radius_upper'])>=radius
 assert F(spectral['condition_upper'])*a>=F(block['gram_eigenvalue_upper'])
 checks.append(dict(side=spectral['side'],strictly_positive_exact_rational_pivots=len(pivots),gram_lower_certified=float(a),minimum_pivot_numerator=str(min(pivots).numerator),minimum_pivot_denominator=str(min(pivots).denominator)))
for pin in m['files']:assert identity(pin['path'])==pin
assert m['recipe']==identity(__file__)
out=dict(spectral=identity(p),parent=identity(R/'direct_gram001_result.json'),independent_exact_rational_LDL=True,blocks=checks,full_basis_gram_positive=True,conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_gram001_spectral_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(checks=[dict(side=c['side'],pivots=c['strictly_positive_exact_rational_pivots'],gram_lower=c['gram_lower_certified']) for c in checks],cost=out['cost'])))
```
