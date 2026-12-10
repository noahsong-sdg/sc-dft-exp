# Sparse96-direction moment pilot001 — prospective admission

Admit exactly ONE180-second guarded saved-data pilot using source9646c9c242b8e1333f3c9d91d201eb7930f40683, qualified by [public CI46406763269](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46406763269). CI ran1078tests186.539s,9platform skips, all8new tests actually ran, moment replayPASS. Final local1078tests234.750s/no skips,729Python compilation/moment/diffPASS; no separate typecheck configured. Source bytes were checked against the exact qualified commit during staging.

Cover only first256columns per side,512total,96selected rows and384exact controls. The two-sided structure permits only48-by58projection calls and sparse48-by48moment blocks, within the unchanged native64row/inner,256column protocol. Store both96-row views and only nonzero C/T blocks. This pilot measures the correctness and cost of a larger certified basis after the old32-direction family was rigorously excluded for its Frobenius criterion. It cannot provide complete moments, fit a global inverse, prove a norm/equilibrium or qualify a physical response. No SCTK kernels are evaluated. No full pass, retry or cap increase is admitted.

Rehashed all341terminal receipts:40794.46045278991new guarded seconds/cap41000, historical11357.646588291973 separate; combined52152.10704108188. The180s nominal reservation leaves25.5395472100936s new guarded headroom. Charge the ENTIRE terminal342ndreceipt, including failure/cleanup, and publish it BEFORE numerical readback. Two independent persisted analyses plus standard parent closure are required for pilot acceptance. Any full-pass allocation requires a separate measured value and budget decision within campaign ceilings. Tests, CI, staging, readbacks, quiet waiting, planning/model and publication are additional costs beyond guarded time.

One owned group and quiet watcher only;120continuous normal-pressure seconds/20min quiet ceiling,3GiB group/individual/workspace,1.5GiB disk reserve, bounded files/16MiB console, single-thread BLAS/OpenMP and scoped caffeinate. Track actual launcher/guard/caffeinate/child PIDs and the SAME session to terminal. Observation timeout is not termination or permission to restart. Leave Brave, Docker, OrbStack and unrelated processes alone. Public admission/manifest must be downloaded and byte-equal before launching. No result accepted at staging.

Staging measured cost:{"additional_unguarded_cost": true, "process_peak_rss_bytes": 93011968, "wall_s": 75.40094274980947}. Outer staging79.11s, same93011968B peak RSS. Additional unguarded saved analysis.

Scientific gates remain open: any new inverse requires actual full moments/Gram, explicit stored coefficients and outward evaluation, then its own residual/nonlinear neighborhood; current functional/mass/vertex assumptions, temperature/grid/reference/one-percent uncertainty and rights-cleared public cold start remain unresolved. Campaign goal incomplete.

## Exact prospective recipes

### stage

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
import expanded_moment_pilot as owner
from inverse_material_run import identity,check_pins
source,run=sys.argv[1:];began=time.perf_counter();ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==source
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
audit=json.loads((R/'expanded_moment_pilot001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in audit['records']};paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
assert len(paths)==341 and set(map(str,paths))==set(ids)
for p in paths:assert identity(p)==ids[str(p)]
historical={row['receipt']['path'] for row in audit['records'] if row['campaign']=='historical'};before=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert before==40794.46045278991 and before+180<=41000 and before+180+audit['totals_s']['historical']<57600
root=R/'raw/expanded-moment-pilot-001';args=[R/name for name in ('inverse_moment_full001_manifest.json','inverse_moment_full001_result.json','basis_expansion_screen001_manifest.json','basis_expansion_screen001_result.json','basis_expansion_screen001_validation.json')]
m=owner.stage(*args,root,native_total_before_s=before,native_cap_s=41000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extra=[R/'EXPANDED_MOMENT_PILOT001.md',R/'expanded_moment_pilot001_budget_audit.json',R/'expanded_moment_pilot001_local_checks.json',R/'test_expanded_moment_tile.py',R/'test_expanded_moment_pilot.py',R/'test_expanded_moment_basis.py',root/'staging-recipe.py']
for stem in ('readback','accept','account'):
 target=root/(stem+'-prospective.py');target.write_bytes(Path('/tmp/sc-dft-expanded-moment001-'+stem+'.py').read_bytes());extra.append(target)
pins={item['path']:item for item in m['files']}
for p in extra:
 item=identity(p);assert item['path'] not in pins or pins[item['path']]==item;pins[item['path']]=item
m.update(files=list(pins.values()),source_commit=source,source_ci=ci,source_gate=json.loads((R/'expanded_moment_pilot001_local_checks.json').read_text()),historical_guarded_s=audit['totals_s']['historical'],budget_decision_commit=source,staging_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
check_pins(m);text=json.dumps(m,indent=2)+'\n';(root/'run-manifest.json').write_text(text);(R/'expanded_moment_pilot001_manifest.json').write_text(text)
print(json.dumps(dict(pins=len(pins),source_ci=ci,staging_cost=m['staging_cost'],command=m['command'],before_s=before,guard_s=180),indent=2))

```

### launch

```python
import json,os,subprocess,urllib.request
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for name in ('EXPANDED_MOMENT_ADMISSION001.md','expanded_moment_pilot001_manifest.json'):
 with urllib.request.urlopen('https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/'+head+'/research/'+name,timeout=30) as response:assert response.read()==(R/name).read_bytes()
m=json.loads((R/'expanded_moment_pilot001_manifest.json').read_text());root=Path(m['cwd']);assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
print('PUBLIC_BYTES_VERIFIED '+head+' LAUNCHER_PID '+str(os.getpid()),flush=True)
subprocess.run(['/usr/bin/caffeinate','-dims','/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'moment','180',str(root),*m['command']],check=True)

```

### account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'expanded_moment_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/moment/receipt.json';r=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
assert watch['phase'] in ('completed','failed') and watch['pid']==pids['guard'] and len(set(pids.values()))==4 and all(type(v) is int and v>0 for v in pids.values())
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],text=True,capture_output=True);assert not processes.stdout.strip(),'Recorded owned process still exists; inspect, do not kill unrelated work'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256'] and r['continuous_deadline_s']==180 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'expanded_moment_pilot001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in old['records']}
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==342 and set(map(str,paths))==set(ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records'] if row['campaign']=='historical'};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=41000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=41000,remaining_new_guarded_s=41000-after,scientific_acceptance=False)
out=R/'expanded_moment_pilot001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```

### readback

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from expanded_moment_pilot import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'expanded_moment_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'inverse-moment-readback.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'readback-prospective.py').read_bytes()
a=json.loads((R/'expanded_moment_pilot001_terminal_accounting.json').read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text())
assert a['receipt']==identity(root/'results/moment/receipt.json') and a['status']=='PASS' and a['exit']==0 and a['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] and result['independent_persisted_column_checks']==512 and result['independent_exact_entry_controls']==384 and not result['full_input_coverage']
raw=dict(result,terminal_guard_pass=False,receipt=receipt,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(root/'readback-prospective.py'),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(readback=identity(out),columns=512,controls=384,cost=raw['post_guard_readback_cost']),indent=2))

```

### accept

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from expanded_moment_pilot import analyze
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'expanded_moment_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'inverse-moment-readback.json';raw=json.loads(rawpath.read_text());before=identity(rawpath);out=R/'expanded_moment_pilot001_result.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
ap=R/'expanded_moment_pilot001_terminal_accounting.json';a=json.loads(ap.read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text());assert a['status']=='PASS' and a['receipt']==identity(root/'results/moment/receipt.json') and raw['receipt']==receipt
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(root/'readback-prospective.py') and before==identity(rawpath)
check_pins(m)
r=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(root/'accept-prospective.py'),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True),terminal_accounting=identity(ap),guarded_native_total_before_s=a['new_guarded_before_s'],guarded_native_total_after_s=a['new_guarded_after_s'],guarded_native_cap_s=41000)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,pins=accepted(mp,out,'moment','inverse-moment-readback.json')
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),columns=r['independent_persisted_column_checks'],controls=r['independent_exact_entry_controls'],cost=r['post_guard_recheck_cost'],remaining_s=a['remaining_new_guarded_s'],full_input_coverage=False,material_norm_certified=False),indent=2))

```
