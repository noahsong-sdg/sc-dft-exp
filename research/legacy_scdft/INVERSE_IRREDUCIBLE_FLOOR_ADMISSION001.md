# Prospective saved-data inverse-family information gate001

Exact source815af9c4ae2bcb35d2a71004dbf07f94623edde3 passed [public CI46402074973](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46402074973). Admit one transparent SAVED-data analysis of the already accepted complete moment result and its actual selected Gram. No kernels, producer rerun, new inverse adoption, guard allocation/cap increase or physical claim. Verify this public recipe/manifest and exact accepted result bytes before execution. The script must remain byte-for-byte as recorded; write a fresh output, never overwrite a failed/partial result silently.

Scientific question: can any B=I+ZKZᵀ in the declared32-direction family support a Frobenius defect below one? The independently derived lower bound R_lower-trace(C)_upper/a_lower uses H>=aI>0, C>=0 and orthogonal complement projection. An exact lower at least one excludes only this family Frobenius certificate; it does not exclude an operator norm below one, an equilibrium or another basis/inverse. A smaller lower is inconclusive and requires fixed-K fit/evaluation. Four focused controls include an explicit norm0.75 counterexample to the broader interpretation.

Bind the standard accepted full parent and both passed replays, all134807columns/33792controls, exact selected transforms and independently reconstructed actual Gram lower. Recheck all manifest inputs before/after. Separately persist exact numerator/denominator for R_lower-sum(C_ii_upper)/a_lower and the threshold witness. Recheck that result separately before public adoption. Source qualification:1070tests232.598s/no skips,723Pythoncompile doraise, moment/diffPASS; no separate typecheck. Source/test files must match exact public qualified commit.

This is a small-matrix postprocessing audit, like the recorded saved-data readbacks. It is additional UNGUARDED analysis cost, not zero compute or new kernel work. Context/provenance is expected to dominate (prior staging65.85s/about71MiB), while scalar arithmetic is tiny. Record actual wall/peak RSS including failed attempts. Single owned analysis, no concurrent heavy task; leave Brave, Docker, OrbStack and unrelated processes alone. Guarded ledger remains40794.46045278991/cap41000; no reserve is added. Planning/tests/CI/model/publication also cost resources. No equilibrium/current/temperature/one-percent/public-cold-start gate is closed by this audit.

## Exact recipe

```python
import json,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
import inverse_moment_full as owner
from inverse_irreducible_floor import lower_floor
from block_frobenius_enclosure import outward
began=time.perf_counter();head,run=sys.argv[1:]
ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],text=True));assert ci['headSha']==head and ci['status']=='completed' and ci['conclusion']=='success'
for name in ('inverse_irreducible_floor.py','test_inverse_irreducible_floor.py'):
 assert subprocess.check_output(['git','show',head+':research/'+name],cwd=P)==(R/name).read_bytes()
recipe=identity(Path(__file__).resolve());source_pins=[identity(R/name) for name in ('inverse_irreducible_floor.py','test_inverse_irreducible_floor.py','INVERSE_IRREDUCIBLE_FLOOR001.md')]
mp=R/'inverse_moment_full001_manifest.json';rp=R/'inverse_moment_full001_result.json';manifest_pin,result_pin=identity(mp),identity(rp)
m,r,pins=accepted(mp,rp,'moment','inverse-moment-readback.json');_,_,root,data=owner.context(mp)
assert r['independent_persisted_recheck'] and r['source_ci']==m['source_ci'] and r['source_commit']==m['source_commit'] and m['source_ci']['headSha']==m['source_commit'] and m['source_ci']['conclusion']=='success'
assert r['full_input_coverage'] and r['independent_persisted_column_checks']==sum(data['counts'])==134807 and r['independent_exact_entry_controls']==33792
assert r['measured']['ranges']==[list(x) for x in owner.ranges(data)] and r['measured']['projected_rows']==32 and not r['material_norm_certified']
assert all(data[key]==m[key] for key in ('transforms','basis_gram_lower','basis_gram_upper'))
measured=r['measured'];a=data['basis_gram_lower'];answer=lower_floor(measured['raw_square'],measured['projected_square'],a)
# Separate exact scalar witness, persisted as integers rather than a decimal threshold.
raw_lower=F.from_float(measured['raw_square'][0]);diagonal_upper=[F.from_float(measured['projected_square'][i][i][1]) for i in range(32)]
trace_upper=sum(diagonal_upper,F(0));exact=max(F(0),raw_lower-trace_upper/F.from_float(a))
assert F(answer['squared_frobenius_lower'])<=exact and answer['family_frobenius_certificate_excluded']==(exact.numerator>=exact.denominator)
assert answer['operator_norm_failure_proved'] is False and answer['physical_response_verified'] is False
check_pins(m)
assert identity(mp)==manifest_pin and identity(rp)==result_pin and identity(Path(__file__).resolve())==recipe
assert all(identity(pin['path'])==pin for pin in source_pins)
record=dict(manifest=manifest_pin,accepted_result=result_pin,source_pins=source_pins,recipe=recipe,source_commit=head,source_ci=ci,parent_source_commit=m['source_commit'],accepted_parent_pins=len(pins),full_columns=134807,selected_rows=32,gram_lower=a,gram_lower_hex=a.hex(),raw_square=measured['raw_square'],trace_projected_square_upper=outward(trace_upper,True),trace_upper_exact=dict(numerator=str(trace_upper.numerator),denominator=str(trace_upper.denominator)),floor_exact=dict(numerator=str(exact.numerator),denominator=str(exact.denominator)),independent_exact_scalar_witness=True,inputs_unchanged=True,decision=answer,material_inverse_adopted=False,equilibrium_certified=False,physical_response_verified=False,native_kernels_evaluated=0,guarded_native_total_s=40794.46045278991,guarded_native_cap_s=41000,cost=dict(wall_s=time.perf_counter()-began,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out=R/'inverse_irreducible_floor001_result.json';assert not out.exists();out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n');print(json.dumps(record,indent=2))

```

Execute with the exact qualified source/CI arguments:

```sh
/usr/bin/time -l /opt/homebrew/opt/python@3.13/bin/python3.13 /tmp/sc-dft-floor001-analyze.py 815af9c4ae2bcb35d2a71004dbf07f94623edde3 46402074973
```
