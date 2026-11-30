# Complete saved projected pass001 — prospective admission

Exact complete-driver sourcebd427e7f18f06097c39e607ede91606faa43749c passed public
CI46380941733:1050tests258.260s and moment replay. Local1050tests217.304s/
outer217.51s/194117632B; sixfocused0.695s,713Pythoncompile doraise/moment/diff PASS.
Separate typecheck not configured. All18 numerical source bytes rechecked against
that exact public commit. Accepted proof, projected pilot, exact spectral pilot
and selected Gram basis independently replayed. No frozen source/result changed.

Fresh staging21400 terminal0:83.32s outer/79.81204004213214s internal,
66207744B outer peak (~63.14MiB),62914560B internal peak.3792pinned identities;
public/root manifests identical. Staging is additional unguarded cost, not zero.
Exact executed staging and prospective saved-analysis recipes follow below.

Conditional one-run value decisionbd427e7: selected spectral upper0.2787429153
is below trace lower0.3968340070; complete134807input coverage is now the missing
norm discriminant. BOTH output projections, full32x32 covariance INCLUDINGcross
terms,528orderedtiles<=256inputs,69,021,184B saved binary column records expected.
Zero new kernels. A complete bound may still be too loose to prove contraction.
Do not adopt kernel-construction error, equilibrium root or physical response.

338terminal receipts freshly rehashed/reconciled: new38905.829676414374s/cap41000,
historical11357.646588291973s separate. ReserveONE1950s; worstnew40855.829676414374s,
remaining144.1703235856257s, combined52213.47626470635s<57600. No capincrease.
Max-tile linear forecast1387.3058760166168s;1.30variation factor+100s fixed allowance
=1903.497638821602s. These are forecasts from two tiles, not deadline guarantees.
Charge ENTIRE actual terminal guard FIRST, including failure/cleanup/zero-kernel
arithmetic. Audit own cost untimed extra; staging/analyses/tests/CI/wait/model/
publication all extra. No automatic retry, extension, changed basis or extra pass.

Verify exact public admission/manifest bytes before launch. ONE owned guard/
watcher,120continuous normal-pressure seconds,20minute quiet ceiling,1950s runtime,
3GiB group/individual/workspace,1.5GiB disk reserve,16MiB console/bounded files,
single-thread BLAS/OpenMP, scoped caffeinate. Leave Brave/Docker/OrbStack and
unrelated workloads alone. Follow exact live session/PIDs to terminal; observation
timeout never permits restart. Freeze all pinned inputs/source during execution.

```sh
/usr/bin/caffeinate -dims /opt/homebrew/opt/python@3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/macos_native_guard_v2.py projected 1950 /Users/noahs/Developer/sc-dft-exp/research/raw/joint-projected-full-001 /opt/homebrew/Cellar/python@3.13/3.13.12_1/Frameworks/Python.framework/Versions/3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/joint_projected_full.py /Users/noahs/Developer/sc-dft-exp/research/raw/joint-projected-full-001/run-manifest.json
```

After terminal charge, qualified analyze checks receipt/watch/context/console,
all134807saved column records in ordered<=256-input tiles, all full covariance
entries and16896independent exact first-column controls. Recompute sharp spectral
and complete projected error formula using complete Frobenius and original Gram
bounds. Persist raw false-terminal readback, separately rerun saved analysis and
compare core fields/identities before public true-terminal result and standard
accepted-parent validation. Report each extra time/RSS; no new kernels in analysis.
A stored-kernel bound below1 would still leave kernel construction, qualified eta/
nonlinear radius, physical current/functional,4K/8.05K/reference,1% uncertainty and
rights-cleared public cold start open. Actual scientific goal remains incomplete.

## Executed staging

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
import joint_projected_full as owner
from inverse_material_run import identity,check_pins
source,run=sys.argv[1:];start=time.perf_counter();ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==source
old=json.loads((R/'joint_projected_full001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for rows in old['records'].values() for row in rows};paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
assert len(paths)==338 and set(map(str,paths))==set(ids)
for path in paths:assert identity(path)==ids[str(path)]
historical={row['receipt']['path'] for row in old['records']['historical']};before=math.fsum(json.loads(path.read_text())['wall_s'] for path in paths if str(path) not in historical)
assert before==old['totals_s']['new_campaign']==38905.829676414374 and before+1950<=41000 and before+1950+old['totals_s']['historical']<57600
root=R/'raw/joint-projected-full-001';args=[R/name for name in ('joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','projected_gram_selection001_result.json','joint_projected_pilot001_manifest.json','joint_projected_pilot001_result.json','projected_spectral_pilot001_manifest.json','projected_spectral_pilot001_result.json')]
m=owner.stage(*args,root,native_total_before_s=before,native_cap_s=41000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extra=[R/'JOINT_PROJECTED_FULL_VALUE_DECISION001.md',R/'JOINT_PROJECTED_FULL001.md',R/'joint_projected_full001_budget_audit.json',R/'joint_projected_full001_local_checks.json',R/'test_joint_projected_full.py',root/'staging-recipe.py']
pins={item['path']:item for item in m['files']}
for p in extra:
 item=identity(p);assert item['path'] not in pins or pins[item['path']]==item;pins[item['path']]=item
m.update(files=list(pins.values()),source_commit=source,source_ci=ci,source_gate=json.loads((R/'joint_projected_full001_local_checks.json').read_text()),historical_guarded_s=old['totals_s']['historical'],budget_decision_commit=source,staging_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
m['source_gate']['public_source_ci']=ci;check_pins(m);text=json.dumps(m,indent=2)+'\n';(root/'run-manifest.json').write_text(text);(R/'joint_projected_full001_manifest.json').write_text(text)
print(json.dumps(dict(pins=len(pins),source_ci=ci,staging_cost=m['staging_cost'],command=m['command'],before_s=before,guard_s=1950),indent=2))

```

## Prospective saved readback

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from joint_projected_full import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'joint_projected_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'joint-projected-full-readback.json';assert not out.exists()
accounting=json.loads((R/'joint_projected_full001_terminal_accounting.json').read_text());receipt=root/'results/projected/receipt.json'
assert accounting['receipt']==identity(receipt) and accounting['status']=='PASS' and accounting['exit']==0 and accounting['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] is True
recipe=root/'readback-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
raw=dict(result,terminal_guard_pass=False,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(recipe),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n');summary={key:result['measured'][key] for key in ('completed_input_columns','projected_rows','exact_entry_controls','prepare_s','engine_wall_s','full_input_coverage','stored_kernel_operator_bound','spectral')}
print(json.dumps(dict(readback=identity(out),summary=summary,cost=raw['post_guard_readback_cost']),indent=2))

```

## Prospective independent persisted recheck

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from joint_projected_full import analyze
from compact_tile_material import accepted
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'joint_projected_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'joint-projected-full-readback.json';raw_id=identity(rawpath);raw=json.loads(rawpath.read_text());out=R/'joint_projected_full001_result.json';assert not out.exists()
accountpath=R/'joint_projected_full001_terminal_accounting.json';accounting=json.loads(accountpath.read_text());assert accounting['status']=='PASS' and accounting['receipt']==identity(root/'results/projected/receipt.json')
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(Path(raw['readback_recipe']['path']))
assert identity(rawpath)==raw_id
recipe=root/'acceptance-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
check_pins(m)
result=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(recipe),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True),terminal_accounting=identity(accountpath),guarded_native_total_before_s=accounting['new_guarded_before_s'],guarded_native_total_after_s=accounting['new_guarded_after_s'],guarded_native_cap_s=41000)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
_,_,pins=accepted(mp,out,'projected','joint-projected-full-readback.json')
summary={key:result['measured'][key] for key in ('completed_input_columns','projected_rows','exact_entry_controls','prepare_s','engine_wall_s','full_input_coverage','stored_kernel_operator_bound','spectral')}
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),summary=summary,cost=result['post_guard_recheck_cost'],new_guarded_total_s=accounting['new_guarded_after_s'],remaining_s=accounting['remaining_new_guarded_s'],full_space_norm_certified=False,physical_response_verified=False),indent=2))

```
