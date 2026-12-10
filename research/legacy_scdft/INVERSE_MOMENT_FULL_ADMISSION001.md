# One complete saved-moment pass001 — prospective admission

Admit exactly ONE600-second guarded saved-data pass after verifying this public admission and exact manifest bytes. Exact source224efe064a6561ef3070b70b5379c07cdedc2b6b passed [public CI46396679376](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46396679376). No retry, cap increase, inverse/norm/equilibrium or physical-response acceptance is admitted.

Cover ALL134807input columns in528disjoint tiles,32selected rows and33792independent exact entry controls. Persist both V/Z views, stream each tile C/T/R record and running outward totals. Two independent persisted analyses plus the standard parent closure are required before acceptance. The first views must match every reconstructed input column. Truncated/extra/altered tiles or scope/provenance mismatch reject adoption. No new SCTK kernels. Full moments enable a genuine alternative fixed inverse after the prior chosen one failed its norm witness; partial data cannot do this.

Measured pilot engine extrapolation357.199223113s; separately measured528-tile aggregation/serialization control9.05s/33456128B (repeated pilot data, not full material data). Declared30%margin plus100s context/cleanup gives576.123990047s, below600s guard. Rehashed all340terminal receipts: new40380.60447783163/cap41000, historical11357.646588291973 separate. Whole600reservation leaves19.3955221683718s. No cap increase. Whole terminal guard including failure/cleanup must be publicly charged BEFORE numerical readback. Staging, quiet waits, analyses, all tests/CI, model and publication are additional costs.

Local source gate:1066tests229.730s/no skips,721Pythoncompile with doraise, moment/diffPASS; three focused tests0.480s passed. No separate typecheck. Source must remain byte-equal to its qualified public commit. Staging cost:{"additional_unguarded_cost": true, "process_peak_rss_bytes": 74792960, "wall_s": 65.85192270902917}. No scientific result accepted at staging.

One owned group/quiet watcher only;120continuous normal-pressure seconds,20min quiet ceiling, single-thread BLAS/OpenMP,3GiB RSS/group/workspace,1.5GiB free-disk reserve and bounded files/16MiB console. Leave Brave, Docker, OrbStack and unrelated processes alone. Track actual launcher/guard/helper/child PIDs and the same live session through terminal. Observation timeout is not restart permission.

After accepted full moments, evaluate an independently justified irreducible Frobenius floor before expensive fitting; if already at least one, stop this family Frobenius certificate attempt. This does not prove spectral failure or absence of an equilibrium. Otherwise any selected K must be stored explicitly and outward evaluated with the actual Gram/moment enclosures; midpoint fit is not a bound. New-inverse eta/nonlinear neighborhood, current/functional/reference/temperature/1% uncertainty and rights-cleared public cold start remain open. The campaign goal remains incomplete.

## Exact prospective recipes

### stage

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
import inverse_moment_full as owner
from inverse_material_run import identity,check_pins
source,run=sys.argv[1:];began=time.perf_counter();ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==source
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
audit=json.loads((R/'inverse_moment_full001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in audit['records']};paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
assert len(paths)==340 and set(map(str,paths))==set(ids)
for p in paths:assert identity(p)==ids[str(p)]
historical={row['receipt']['path'] for row in audit['records'] if row['campaign']=='historical'};before=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert before==40380.60447783163 and before+600<=41000 and before+600+audit['totals_s']['historical']<57600
root=R/'raw/inverse-moment-full-001';args=[R/name for name in ('joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','projected_gram_selection001_result.json')]
m=owner.stage(*args,root,native_total_before_s=before,native_cap_s=41000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extra=[R/'INVERSE_MOMENT_FULL001.md',R/'inverse_moment_full001_budget_audit.json',R/'inverse_moment_full001_local_checks.json',R/'inverse_moment_full001_aggregation_cost.json',R/'inverse_moment_pilot001_forecast.json',R/'inverse_moment_pilot001_result.json',R/'test_inverse_moment_tile.py',R/'test_inverse_moment_full.py',root/'staging-recipe.py']
for stem in ('readback','accept','account'):
 target=root/(stem+'-prospective.py');target.write_bytes(Path('/tmp/sc-dft-inverse-moment-full001-'+stem+'.py').read_bytes());extra.append(target)
pins={item['path']:item for item in m['files']}
for p in extra:
 item=identity(p);assert item['path'] not in pins or pins[item['path']]==item;pins[item['path']]=item
m.update(files=list(pins.values()),source_commit=source,source_ci=ci,source_gate=json.loads((R/'inverse_moment_full001_local_checks.json').read_text()),historical_guarded_s=audit['totals_s']['historical'],budget_decision_commit=source,staging_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
check_pins(m);text=json.dumps(m,indent=2)+'\n';(root/'run-manifest.json').write_text(text);(R/'inverse_moment_full001_manifest.json').write_text(text)
print(json.dumps(dict(pins=len(pins),source_ci=ci,staging_cost=m['staging_cost'],command=m['command'],before_s=before,guard_s=600),indent=2))

```

### launch

```python
import json,os,subprocess,urllib.request
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for name in ('INVERSE_MOMENT_FULL_ADMISSION001.md','inverse_moment_full001_manifest.json'):
 with urllib.request.urlopen('https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/'+head+'/research/'+name,timeout=30) as response:assert response.read()==(R/name).read_bytes()
m=json.loads((R/'inverse_moment_full001_manifest.json').read_text());root=Path(m['cwd']);assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
print('PUBLIC_BYTES_VERIFIED '+head+' LAUNCHER_PID '+str(os.getpid()),flush=True)
subprocess.run(['/usr/bin/caffeinate','-dims','/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'moment','600',str(root),*m['command']],check=True)

```

### account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'inverse_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/moment/receipt.json';r=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
assert watch['phase'] in ('completed','failed') and watch['pid']==pids['guard'] and len(set(pids.values()))==4 and all(type(v) is int and v>0 for v in pids.values())
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],text=True,capture_output=True);assert not processes.stdout.strip(),'Recorded owned process still exists; inspect, do not kill unrelated work'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256'] and r['continuous_deadline_s']==600 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'inverse_moment_full001_budget_audit.json').read_text());ids={row['receipt']['path']:row['receipt'] for row in old['records']}
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==341 and set(map(str,paths))==set(ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records'] if row['campaign']=='historical'};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=41000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=41000,remaining_new_guarded_s=41000-after,scientific_acceptance=False)
out=R/'inverse_moment_full001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```

### readback

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_moment_full import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'inverse_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'inverse-moment-readback.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'readback-prospective.py').read_bytes()
a=json.loads((R/'inverse_moment_full001_terminal_accounting.json').read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text())
assert a['receipt']==identity(root/'results/moment/receipt.json') and a['status']=='PASS' and a['exit']==0 and a['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] and result['independent_persisted_column_checks']==134807 and result['independent_exact_entry_controls']==33792 and result['full_input_coverage']
raw=dict(result,terminal_guard_pass=False,receipt=receipt,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(root/'readback-prospective.py'),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(readback=identity(out),columns=134807,controls=33792,cost=raw['post_guard_readback_cost']),indent=2))

```

### accept

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_moment_full import analyze
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'inverse_moment_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'inverse-moment-readback.json';raw=json.loads(rawpath.read_text());before=identity(rawpath);out=R/'inverse_moment_full001_result.json';assert not out.exists()
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
ap=R/'inverse_moment_full001_terminal_accounting.json';a=json.loads(ap.read_text());receipt=json.loads((root/'results/moment/receipt.json').read_text());assert a['status']=='PASS' and a['receipt']==identity(root/'results/moment/receipt.json') and raw['receipt']==receipt
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(root/'readback-prospective.py') and before==identity(rawpath)
check_pins(m)
r=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(root/'accept-prospective.py'),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True),terminal_accounting=identity(ap),guarded_native_total_before_s=a['new_guarded_before_s'],guarded_native_total_after_s=a['new_guarded_after_s'],guarded_native_cap_s=41000)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,pins=accepted(mp,out,'moment','inverse-moment-readback.json')
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),columns=r['independent_persisted_column_checks'],controls=r['independent_exact_entry_controls'],cost=r['post_guard_recheck_cost'],remaining_s=a['remaining_new_guarded_s'],full_input_coverage=True,material_norm_certified=False),indent=2))

```
