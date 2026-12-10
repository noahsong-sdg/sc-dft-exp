# Complete native001 terminal accounting and independent readback recipes

The single owned native guard is live. These are prospective saved-output
recipes only: syntax compilation has passed, none has executed. No pinned
source/input changes accompany this document. Public numerical source7c2996b,
CI46362091409SUCCESS, 1025localtests/704py_compile/moment qualified the owner;
these wrappers call it without changing arithmetic or acceptance thresholds.

Follow exact session89640/guard80452/caffeinate80764/native88172 to terminal.
Never restart on observation timeout. After terminal state: run account FIRST,
charge PASS or FAIL fully, and publish accounting/state before saved readback.
No readback/acceptance from a failing receipt. Use `/usr/bin/time -l` for each
recipe, preserving outer console and exit even if a saved checker fails.
Do not execute heavy postchecks while the native child is active.

The readback performs the qualified native parent's complete coverage/control
checks and writes a raw unaccepted record. The separate acceptance recipe
reconstructs context and reruns the same qualified readback on the saved outputs,
requires every core field to match, then validates the standard accepted-parent
interface. This repeat checks persistence/reproducibility; it is not independent
kernel generation or a second experiment. Retained kernel coefficient/square
controls are independent of the native summary accumulation, still diagnostic
rather than outward certificates. Both saved analyses cost extra and must be
reported. Outer logs include startup/final accepted-parent checking beyond the
internal cost scopes. Preserve fixed001 outputs; failures require diagnosis and
new versioned evidence, no silent overwrite or native retry.

No norm/root/current/physical acceptance follows from these recipes. A separately
admitted complete proof requires an accepted full parent, fresh manifest, exact
source CI, reconciled receipt ledger and the3000s whole-guard reservation under
41000. Scientific goal remains incomplete. Brave/Docker/OrbStack and unrelated
work stay untouched.

## account

Recipe SHA256: 3f4011f24940172a99b95e773db3ae045b6d708bcb88db7bdfa1ccbc7b6f89b8

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'native_joint_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/material/receipt.json';receipt=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text())
assert watch['pid']==80452 and watch['phase'] in ('completed','failed')
processes=subprocess.run(['ps','-p','80452,80764,88172','-o','pid=,args='],text=True,capture_output=True)
assert not processes.stdout.strip(),'Owned guard/caffeinate/native PID still exists; inspect exact command before accounting'
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==1500 and receipt['status'] in ('PASS','FAIL') and math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0
old=json.loads((R/'native_joint_full001_budget_audit.json').read_text());old_ids={row['receipt']['path']:row['receipt'] for group in old['records'].values() for row in group}
for name,item in old_ids.items():assert identity(Path(name))==item
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==335 and set(map(str,paths))==set(old_ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records']['historical']};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+receipt['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=41000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['historical_s'],combined_guarded_after_s=old['historical_s']+after,new_guarded_cap_s=41000,remaining_new_guarded_s=41000-after,conditional_proof_reservation_s=3000,proof_reservation_fits=after+3000<=41000,scientific_acceptance=False)
out=R/'native_joint_full001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
```

## readback

Recipe SHA256: 48a71010ee5bf23a5a6b77e11ab35a2e4be1d683d66b563c01c6720ea4cb77fb

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_native_joint_full import analyze
from inverse_material_run import identity
began=time.perf_counter();mp=R/'native_joint_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);out=root/'native-joint-full-readback.json';assert not out.exists()
accounting=json.loads((R/'native_joint_full001_terminal_accounting.json').read_text());receipt=root/'results/material/receipt.json'
assert accounting['receipt']==identity(receipt) and accounting['status']=='PASS' and accounting['exit']==0 and accounting['error'] is None
result=analyze(mp);assert result['terminal_guard_pass'] is True
recipe=root/'readback-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
raw=dict(result,terminal_guard_pass=False,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(recipe),post_guard_readback_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
out.write_text(json.dumps(raw,indent=2,allow_nan=False)+'\n');print(json.dumps(dict(readback=identity(out),measured=raw['measured'],cost=raw['post_guard_readback_cost']),indent=2))
```

## accept

Recipe SHA256: b6d6df9e6732686f361d511fd483c16cbd2a9ea8888af4c55483adb8d676fc2b

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_native_joint_full import analyze
from compact_tile_material import accepted
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'native_joint_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rawpath=root/'native-joint-full-readback.json';raw_id=identity(rawpath);raw=json.loads(rawpath.read_text());out=R/'native_joint_full001_result.json';assert not out.exists()
accountpath=R/'native_joint_full001_terminal_accounting.json';accounting=json.loads(accountpath.read_text());assert accounting['status']=='PASS' and accounting['receipt']==identity(root/'results/material/receipt.json')
rechecked=analyze(mp)
for key,value in rechecked.items():assert raw[key]==(False if key=='terminal_guard_pass' else value)
assert raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit'] and raw['readback_recipe']==identity(Path(raw['readback_recipe']['path']))
assert identity(rawpath)==raw_id
recipe=root/'acceptance-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
check_pins(m)
result=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rawpath),source_gate=m['source_gate'],independent_persisted_recheck=True,post_guard_recheck_recipe=identity(recipe),post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True),terminal_accounting=identity(accountpath),guarded_native_total_before_s=accounting['new_guarded_before_s'],guarded_native_total_after_s=accounting['new_guarded_after_s'],guarded_native_cap_s=41000)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
_,_,pins=accepted(mp,out,'material','native-joint-full-readback.json')
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),cost=result['post_guard_recheck_cost'],new_guarded_total_s=accounting['new_guarded_after_s'],new_guarded_remaining_s=accounting['remaining_new_guarded_s'],measured=result['measured'],full_space_norm_certified=False,physical_response_verified=False),indent=2))
```
