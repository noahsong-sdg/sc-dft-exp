# Projected pilot001 — live ownership and prospective post-run recipes

Public admission1e8dbcd7adcaa98d7c6e063e2283038b0c8e2a5e/manifest bytes verified before launch. Exact live session44196, launcher31400, guard31718, scoped caffeinate31719. Guard watcher observed waiting at normal pressure1. One run only; no restart on observation timeout. Source/input pins frozen. Child PID recorded when observed.

After terminal, verify owned processes gone, charge full receipt and publish accounting FIRST. Then execute saved readback and separate recheck in sequence. These recipes are prospective, not yet executed; record actual timing/RSS separately. Numerical source tests already qualified; no code changed here. Neither successful pilot nor selected covariance certifies complete norm or physical response.

## Terminal accounting

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'joint_projected_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/pilot/receipt.json';receipt=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text())
assert watch['pid']==31718 and watch['phase'] in ('completed','failed')
processes=subprocess.run(['ps','-p','31400,31718,31719','-o','pid=,args='],text=True,capture_output=True)
assert not processes.stdout.strip(),'Owned guard/caffeinate/native PID still exists; inspect exact command before accounting'
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==180 and receipt['status'] in ('PASS','FAIL') and math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0
old=json.loads((R/'joint_projected_pilot001_budget_audit.json').read_text());old_ids={row['receipt']['path']:row['receipt'] for group in old['records'].values() for row in group}
for name,item in old_ids.items():assert identity(Path(name))==item
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==337 and set(map(str,paths))==set(old_ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records']['historical']};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+receipt['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=41000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=41000,remaining_new_guarded_s=41000-after,scientific_acceptance=False)
out=R/'joint_projected_pilot001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```

## Saved readback

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from joint_projected_pilot import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'joint_projected_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'joint-projected-pilot-readback.json';assert not out.exists()
accounting=json.loads((R/'joint_projected_pilot001_terminal_accounting.json').read_text());receipt=root/'results/pilot/receipt.json'
assert accounting['receipt']==identity(receipt) and accounting['status']=='PASS' and accounting['exit']==0 and accounting['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] is True
recipe=root/'readback-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
raw=dict(result,terminal_guard_pass=False,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(recipe),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n');summary={key:result['measured'][key] for key in ('selected_input_columns','projected_rows','exact_entry_controls','prepare_s','engine_wall_s','timing')}
summary['projected_spectral_square_upper']=result['measured']['projected_norms']['projected_spectral_square_upper']
summary['projected_frobenius_square_lower']=result['measured']['projected_norms']['projected_frobenius_square_lower']
print(json.dumps(dict(readback=identity(out),summary=summary,cost=raw['post_guard_readback_cost']),indent=2))

```

## Separate persisted recheck

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from joint_projected_pilot import analyze
from compact_tile_material import accepted
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'joint_projected_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'joint-projected-pilot-readback.json';raw_id=identity(rawpath);raw=json.loads(rawpath.read_text());out=R/'joint_projected_pilot001_result.json';assert not out.exists()
accountpath=R/'joint_projected_pilot001_terminal_accounting.json';accounting=json.loads(accountpath.read_text());assert accounting['status']=='PASS' and accounting['receipt']==identity(root/'results/pilot/receipt.json')
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(Path(raw['readback_recipe']['path']))
assert identity(rawpath)==raw_id
recipe=root/'acceptance-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
check_pins(m)
result=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(recipe),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True),terminal_accounting=identity(accountpath),guarded_native_total_before_s=accounting['new_guarded_before_s'],guarded_native_total_after_s=accounting['new_guarded_after_s'],guarded_native_cap_s=41000)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
_,_,pins=accepted(mp,out,'pilot','joint-projected-pilot-readback.json')
summary={key:result['measured'][key] for key in ('selected_input_columns','projected_rows','exact_entry_controls','prepare_s','engine_wall_s','timing')}
summary['projected_spectral_square_upper']=result['measured']['projected_norms']['projected_spectral_square_upper']
summary['projected_frobenius_square_lower']=result['measured']['projected_norms']['projected_frobenius_square_lower']
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),summary=summary,cost=result['post_guard_recheck_cost'],new_guarded_total_s=accounting['new_guarded_after_s'],remaining_s=accounting['remaining_new_guarded_s'],full_space_norm_certified=False,physical_response_verified=False),indent=2))

```
