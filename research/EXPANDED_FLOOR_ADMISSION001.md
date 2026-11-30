# Prospective complete96-direction Frobenius lower-floor audit001

Apply the same dimension-independent projector inequality used for the earlier32-direction obstruction, now to the accepted complete96-direction moments. This is an exact rational saved-data witness; do not call or modify the old32-row helper outside its declared domain, fit coefficients, rerun a producer or construct a dense matrix. The actual H>=aI>0 is independently reconstructed from the qualified48-per-side Gram; C=(Z^T AD)(Z^T AD)^T is PSD by its construction. Therefore every B=I+ZKZ^T has squared Frobenius defect at least Rlo-sum(C diagonal upper)/a, clipped at0. Exact rational endpoints and numerator/denominator make the scalar witness independently checkable.

Require accepted full134807columns/528tiles/96rows/101376controls, two independent saved checks and standard parent closure; sourceCI393f7ae/46410192082 and exact source bytes, actual transforms/Gram and input pins before/after. Sum96diagonal upper endpoints from the two actual48-by48C blocks. A separate saved scalar replay binds every diagonal/raw/a to the complete result and compares exact numerator/denominator, outward display and decision flags. Download this public admission and manifest, byte-compare the copied recipe texts before execution. No new native producer, guard allocation, retry or cap increase. Source qualifications cover the producer/enclosure helpers; this newly published scalar application is checked by its exact rational witness and independent saved replay.

If floor>=1, stop this enlarged family's Frobenius-certificate coefficient fitting. This does NOT prove operator-norm failure, absence of an equilibrium or failure of other methods. If floor<1, it merely does not exclude the family; it is not an upper bound or evidence of a valid inverse. Explicit stored coefficients/outward full-moment evaluation and a new residual/nonlinear-neighborhood proof would still be required. Physical current/functional,4K, grids/reference/one-percent uncertainty and rights-cleared cold start remain open; goal incomplete.

Guarded ledger41425.66046037292/cap42000, historical11357.646588291973 separate. This saved analysis/validation, source tests, staging, quiet waits, model and publication are additional actual costs. Record wall/RSS; one owned heavy analysis at a time, monitor pressure, leave Brave/Docker/OrbStack/unrelated processes alone.

## Exact audit recipe

```python
import datetime,json,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity
from block_frobenius_enclosure import interval,outward
import expanded_moment_full as owner
began=time.perf_counter();manifest=R/'expanded_floor001_manifest.json';audit=json.loads(manifest.read_text());assert audit['recipe']==identity(Path(__file__))
mp=R/'expanded_moment_full001_manifest.json';rp=R/'expanded_moment_full001_result.json';assert audit['inputs']==[identity(mp),identity(rp)]
m,r,pins=accepted(mp,rp,'moment','inverse-moment-readback.json');_,_,_,data=owner.context(mp)
assert r['independent_persisted_recheck'] and r['full_input_coverage'] and r['source_ci']==m['source_ci'] and r['source_commit']==m['source_commit']
assert audit['source_ci']==m['source_ci']
assert m['source_ci']['headSha']==m['source_commit'] and m['source_ci']['status']=='completed' and m['source_ci']['conclusion']=='success'
for name in owner.SOURCES:assert subprocess.check_output(['git','show',m['source_commit']+':research/'+name],cwd=R.parent)==(R/name).read_bytes()
raw=r['measured'];assert r['independent_persisted_column_checks']==134807 and r['independent_exact_entry_controls']==101376 and raw['projected_rows']==96 and raw['block_width']==48 and raw['stored_column_layout']==owner.LAYOUT
blocks=raw['projected_square_blocks'];assert len(blocks)==2 and all(len(b)==48 and all(len(row)==48 for row in b) for b in blocks)
trace_upper=F(0);diagonal_upper=[]
for block in blocks:
 rows=[[interval(pair) for pair in row] for row in block]
 for i,row in enumerate(rows):
  assert row[i][1]>=0;trace_upper+=row[i][1];diagonal_upper.append(block[i][i][1])
  for j in range(i):assert max(row[j][0],rows[j][i][0])<=min(row[j][1],rows[j][i][1])
a=F(data['basis_gram_lower']);assert a>0 and m['basis_gram_lower']==data['basis_gram_lower']
raw_square=interval(raw['raw_square']);assert raw_square[0]>=0
floor=max(F(0),raw_square[0]-trace_upper/a)
for item in m['files']:assert pins[item['path']]==item
for path,pin in pins.items():assert identity(path)==pin
assert audit['inputs']==[identity(mp),identity(rp)] and audit['recipe']==identity(Path(__file__))
result=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(manifest),inputs=audit['inputs'],source_commit=m['source_commit'],source_ci=m['source_ci'],complete_input_columns=134807,selected_rows=96,projected_square_diagonal_upper=diagonal_upper,raw_square=raw['raw_square'],actual_basis_gram_lower=data['basis_gram_lower'],trace_projected_square_upper=outward(trace_upper,True),squared_frobenius_lower=outward(floor,False),exact_lower_rational=dict(numerator=str(floor.numerator),denominator=str(floor.denominator)),family_frobenius_certificate_excluded=floor>=1,operator_norm_failure_proved=False,equilibrium_nonexistence_proved=False,physical_response_verified=False,proof='For P=Z(H^-1)Z^T and every K, ||I-(I+ZKZ^T)(I-L)||F^2 >= ||(I-P)L||F^2 = R-tr(H^-1 C) >= Rlo-tr(C)upper/a, where actual H>=aI>0 and C=(Z^T L)(Z^T L)^T is PSD. Exact rational witness, not a coefficient fit.',cost=dict(wall_s=time.perf_counter()-began,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out=R/'expanded_floor001_result.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

```

## Independent exact scalar validation

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
began=time.perf_counter();mp=R/'expanded_floor001_manifest.json';m=json.loads(mp.read_text());assert m['validation_recipe']==identity(Path(__file__))
p=R/'expanded_floor001_result.json';r=json.loads(p.read_text());assert r['manifest']==identity(mp) and r['inputs']==m['inputs']
for pin in m['inputs']:assert identity(pin['path'])==pin
full=json.loads((R/'expanded_moment_full001_result.json').read_text());fm=json.loads((R/'expanded_moment_full001_manifest.json').read_text())
assert full['terminal_guard_pass'] and full['independent_persisted_recheck'] and full['full_input_coverage'] and full['independent_persisted_column_checks']==134807 and full['independent_exact_entry_controls']==101376
assert r['source_ci']==full['source_ci']==fm['source_ci']==m['source_ci'] and r['source_commit']==full['source_commit']==fm['source_commit']
raw=full['measured'];diagonal=[b[i][i][1] for b in raw['projected_square_blocks'] for i in range(48)]
assert len(diagonal)==96 and r['selected_rows']==96 and r['complete_input_columns']==134807 and r['projected_square_diagonal_upper']==diagonal and r['raw_square']==raw['raw_square'] and r['actual_basis_gram_lower']==fm['basis_gram_lower']>0
trace=sum(map(F,diagonal),F(0));lower=max(F(0),F(raw['raw_square'][0])-trace/F(fm['basis_gram_lower']))
witness=F(int(r['exact_lower_rational']['numerator']),int(r['exact_lower_rational']['denominator']))
assert witness==lower and F(r['squared_frobenius_lower'])<=lower and F(r['trace_projected_square_upper'])>=trace
assert r['family_frobenius_certificate_excluded']==(lower>=1) and all(r[k] is False for k in ('operator_norm_failure_proved','equilibrium_nonexistence_proved','physical_response_verified'))
record=dict(result=identity(p),independent_exact_rational_replay=True,saved_diagonals_bound_to_complete_result=True,family_frobenius_certificate_excluded=lower>=1,cost=dict(wall_s=time.perf_counter()-began,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out=R/'expanded_floor001_validation.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```
