# Prospective exact small-Gram positivity audit

Full direct Gram producer/replay passed all134807states/61132first and61132last
source-entry controls/10knownexactnorms/3810pins. Gershgorin lower remains
-0.191663/-0.288771, upper2.22753/2.44945. These finite bounds do not prove
rank loss. Refine ONLY the saved58x58spectral test, no new native pass.

Use existing source-qualified symmetric_spectral_enclosure.positive_definite
(exact fraction-free Sylvester), unchanged from b7298cd CI46429703286SUCCESS.
Intersect transpose intervals, exact midpoint M and maximum row-radius r.
For fixed candidate a=1/2,1/4,1/8,1/16, a successful exact SPD test of
M-(r+a)I proves lambda_min(G)>a, since symmetric interval perturbation norm<=r.
Stop at first success; failures never prove rank loss. Gershgorin upper retained.
Independent exact rational LDL of the accepted shifted midpoint must then
confirm every positive pivot before final basis adoption. No inverse fitted.

Forecast<60s/<64MiB small-matrix saved arithmetic; no kernel/guard/cap increase.
Record actual cost; public recipe/manifest/parent bytes verified before use.
Native346receipts41616.82373191463/cap42000 unchanged. No production changes.
Brave/Docker/OrbStack untouched. Goal not achieved by Gram positivity.

```python
from pathlib import Path
from fractions import Fraction as F
import json,sys,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity,check_pins
from symmetric_spectral_enclosure import positive_definite
from block_frobenius_enclosure import outward
start=time.perf_counter();mp=R/'direct_gram001_spectral_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__)
parent=json.loads((R/'direct_gram001_result.json').read_text());assert parent['persisted_full_covariance_replay_matches'] and parent['independent_last_state_exact_entry_controls']==61132
rows=[]
for block in parent['raw']['blocks']:
 pairs=[[(F(lo),F(hi)) for lo,hi in row] for row in block['gram_intervals']];n=len(pairs);assert n==58
 for i in range(n):
  for j in range(i):
   lo=max(pairs[i][j][0],pairs[j][i][0]);hi=min(pairs[i][j][1],pairs[j][i][1]);assert lo<=hi;pairs[i][j]=pairs[j][i]=(lo,hi)
 mid=[[(lo+hi)/2 for lo,hi in row] for row in pairs];rad=max(sum(((hi-lo)/2 for lo,hi in row),F(0)) for row in pairs);tests=[];accepted=None
 for a in (F(1,2),F(1,4),F(1,8),F(1,16)):
  shifted=[[x-((rad+a) if i==j else F(0)) for j,x in enumerate(row)] for i,row in enumerate(mid)];ok=positive_definite(shifted);tests.append(dict(proposed_lower=float(a),shifted_midpoint_strictly_positive=ok))
  if ok:accepted=a;break
 rows.append(dict(side=block['side'],gram_lower_certified=float(accepted) if accepted is not None else None,gram_upper=block['gram_eigenvalue_upper'],condition_upper=outward(F(block['gram_eigenvalue_upper'])/accepted,True) if accepted is not None else None,midpoint_perturbation_radius_upper=outward(rad,True),tests=tests,positive_lower_bound=accepted is not None))
assert check_pins(m)==pins and m['recipe']==identity(__file__)
out=dict(manifest=identity(mp),parent=identity(R/'direct_gram001_result.json'),blocks=rows,proof='Exact M-(radius+a)I SPD by fraction-free Sylvester => lambda_min(G)>a for every symmetric G in intervals, since ||G-M||2<=max absolute row-radius sum. Failed tests are inconclusive for the proposed bound.',full_basis_gram_positive=all(b['positive_lower_bound'] for b in rows),conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_gram001_spectral.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
