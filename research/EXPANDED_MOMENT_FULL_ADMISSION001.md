# One complete sparse96-direction saved-moment pass001 — prospective admission

Admit exactly ONE1000-second guarded saved-data pass after downloaded-byte verification of this exact public admission and manifest. Source393f7ae02333343cebbc0360005cada01863b35a passed [exact public CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46410192082); final local1081tests245.641s/no skips,731Python compile doraise/moment/diffPASS. Public CI1081tests193.137s/9platform skips; all3new tests actually ran and moment replayPASS. No separate typecheck. All declared source bytes were verified against that qualified commit during staging. This concrete admission activates conditional guarded ceiling41000->42000 per EXPANDED_MOMENT_FULL_VALUE001.md. No retry, further cap increase, inverse/norm/equilibrium or physical-response acceptance is admitted.

Require ALL134807input columns/528disjoint tiles,96selected rows and101376exact entry controls. Persist only the two active48-row V/Z views per column (207063552B rather than414127104B), reconstruct forbidden blocks as exact zero, stream sparse48-by48C/T tile records and ordered totals. The source-qualified basis uses48directions per side with positive independently replayed Gram bounds. The unchanged native interval protocol is respected. No SCTK kernels are evaluated. Both independent saved analyses must compare every reconstructed original column, controls, streamed tiles/totals and all source/input/guard/layout identities, then standard parent closure before adoption. Truncated/extra/altered/stale/dense-layout data reject adoption.

Scientific value: the old32-direction family's Frobenius certificate is excluded, while the largest currently Gram-certified96-direction candidate remains untested globally. Full moments make its rigorous lower-floor test possible before any expensive fit. If the enlarged family's floor is>=1, stop that family/certificate fitting; this does not prove operator-norm failure or absence of equilibrium. Otherwise explicit stored coefficients and outward evaluation plus a new residual/nonlinear neighborhood remain necessary. Do not reuse the old inverse's K bound. Partial data or a successful guard cannot establish these results.

Measured engine extrapolation506.44345766026527s; artificial528tile repeated-pilot aggregation/serialization15.937508624978364s/37093376B,120664896B temporary file removed (not new material moments). Conservative30%margin on both plus100s context/cleanup gives779.0952561708167s<1000. Projection from first tiles is not a guarantee. All342terminal receipts rehashed:40873.24261420639new and11357.646588291973historical, combined52230.889202498365s. Whole1000reservation under42000 leaves126.75738579360768s; combined nominal53230.889202498365s and conditional caps53357.64658829197s remain below57600s. Charge the ENTIRE343rdterminal receipt, including failure/cleanup, and publish before numerical acceptance. Tests/build/CI/staging/quiet/readbacks/native replay/model/planning/publication remain additional actual costs beyond guarded receipts. Goal-meter usage is not billable tokens, money or energy.

Staging measured cost:{"additional_unguarded_cost": true, "process_peak_rss_bytes": 72744960, "wall_s": 83.04146633297205}. Outer staging87.11s, same72744960B peak RSS. No numerical result is accepted at staging.

One owned heavy group/quiet watcher;120continuous normal-pressure seconds/20min quiet ceiling,3GiB group/individual/workspace,1.5GiB disk reserve,256MiB individual files/16MiB console, single-thread BLAS/OpenMP and scoped caffeinate. Observe actual launcher/guard/caffeinate/child PIDs and SAME live session through terminal. Observation timeout is not restart permission. Leave Brave/Docker/OrbStack/unrelated processes alone. No paid compute or outreach.

Current functional/mass/vertex assumptions, conditioned error transport,4K, response grids/reference/one-percent uncertainty and rights-cleared public cold start remain open. Accepted full moments alone are not a physical response; the campaign goal remains incomplete.

## Exact prospective recipes

### stage

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
import expanded_moment_full as owner
from inverse_material_run import identity,check_pins
source,run=sys.argv[1:];began=time.perf_counter();ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==source
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
audit=json.loads((R/'expanded_moment_full001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in audit['records']};paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
assert len(paths)==342 and set(map(str,paths))==set(ids)
for p in paths:assert identity(p)==ids[str(p)]
historical={row['receipt']['path'] for row in audit['records'] if row['campaign']=='historical'};before=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert before==40873.24261420639 and before+1000<=42000 and before+1000+audit['totals_s']['historical']<57600
root=R/'raw/expanded-moment-full-001';args=[R/name for name in ('inverse_moment_full001_manifest.json','inverse_moment_full001_result.json','basis_expansion_screen001_manifest.json','basis_expansion_screen001_result.json','basis_expansion_screen001_validation.json')]
m=owner.stage(*args,root,native_total_before_s=before,native_cap_s=42000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extra=[R/'EXPANDED_MOMENT_FULL001.md',R/'EXPANDED_MOMENT_FULL_VALUE001.md',R/'expanded_moment_full001_budget_audit.json',R/'expanded_moment_full001_local_checks.json',R/'expanded_moment_full001_aggregation_control.json',R/'expanded_moment_pilot001_result.json',R/'expanded_moment_pilot001_forecast.json',R/'test_expanded_moment_full.py',root/'staging-recipe.py']
for stem in ('readback','accept','account'):
 target=root/(stem+'-prospective.py');target.write_bytes(Path('/tmp/sc-dft-expanded-full001-'+stem+'.py').read_bytes());extra.append(target)
pins={item['path']:item for item in m['files']}
for p in extra:
 item=identity(p);assert item['path'] not in pins or pins[item['path']]==item;pins[item['path']]=item
m.update(files=list(pins.values()),source_commit=source,source_ci=ci,source_gate=json.loads((R/'expanded_moment_full001_local_checks.json').read_text()),historical_guarded_s=audit['totals_s']['historical'],budget_decision_commit=source,staging_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
check_pins(m);text=json.dumps(m,indent=2)+'\n';(root/'run-manifest.json').write_text(text);(R/'expanded_moment_full001_manifest.json').write_text(text)
print(json.dumps(dict(pins=len(pins),source_ci=ci,staging_cost=m['staging_cost'],command=m['command'],before_s=before,guard_s=1000),indent=2))

```

### launch

```python
import json,os,subprocess,urllib.request
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for name in ('EXPANDED_MOMENT_FULL_ADMISSION001.md','expanded_moment_full001_manifest.json'):
 with urllib.request.urlopen('https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/'+head+'/research/'+name,timeout=30) as response:assert response.read()==(R/name).read_bytes()
m=json.loads((R/'expanded_moment_full001_manifest.json').read_text());root=Path(m['cwd']);assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
print('PUBLIC_BYTES_VERIFIED '+head+' LAUNCHER_PID '+str(os.getpid()),flush=True)
subprocess.run(['/usr/bin/caffeinate','-dims','/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'moment','1000',str(root),*m['command']],check=True)

```

### account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'expanded_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/moment/receipt.json';r=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
assert watch['phase'] in ('completed','failed') and watch['pid']==pids['guard'] and len(set(pids.values()))==4 and all(type(v) is int and v>0 for v in pids.values())
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],text=True,capture_output=True);assert not processes.stdout.strip(),'Recorded owned process still exists; inspect, do not kill unrelated work'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256'] and r['continuous_deadline_s']==1000 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'expanded_moment_full001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in old['records']}
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==343 and set(map(str,paths))==set(ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records'] if row['campaign']=='historical'};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=42000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=42000,remaining_new_guarded_s=42000-after,scientific_acceptance=False)
out=R/'expanded_moment_full001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```

### readback

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from expanded_moment_full import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'expanded_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'inverse-moment-readback.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'readback-prospective.py').read_bytes()
a=json.loads((R/'expanded_moment_full001_terminal_accounting.json').read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text())
assert a['receipt']==identity(root/'results/moment/receipt.json') and a['status']=='PASS' and a['exit']==0 and a['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] and result['independent_persisted_column_checks']==134807 and result['independent_exact_entry_controls']==101376 and result['full_input_coverage']
raw=dict(result,terminal_guard_pass=False,receipt=receipt,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(root/'readback-prospective.py'),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(readback=identity(out),columns=512,controls=384,cost=raw['post_guard_readback_cost']),indent=2))

```

### accept

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from expanded_moment_full import analyze
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'expanded_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'inverse-moment-readback.json';raw=json.loads(rawpath.read_text());before=identity(rawpath);out=R/'expanded_moment_full001_result.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
ap=R/'expanded_moment_full001_terminal_accounting.json';a=json.loads(ap.read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text());assert a['status']=='PASS' and a['receipt']==identity(root/'results/moment/receipt.json') and raw['receipt']==receipt
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(root/'readback-prospective.py') and before==identity(rawpath)
check_pins(m)
r=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(root/'accept-prospective.py'),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True),terminal_accounting=identity(ap),guarded_native_total_before_s=a['new_guarded_before_s'],guarded_native_total_after_s=a['new_guarded_after_s'],guarded_native_cap_s=42000)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,pins=accepted(mp,out,'moment','inverse-moment-readback.json')
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),columns=r['independent_persisted_column_checks'],controls=r['independent_exact_entry_controls'],cost=r['post_guard_recheck_cost'],remaining_s=a['remaining_new_guarded_s'],full_input_coverage=True,material_norm_certified=False),indent=2))

```
