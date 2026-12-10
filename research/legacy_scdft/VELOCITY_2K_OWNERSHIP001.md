# Qualified runtime ownership for2K replay001

The original launch recipe labelled the Popen PID as caffeinate, but macOS
execs the command in that PID34428 and forks a separate assertion child34429.
Actual ps observation binds launcher34084 -> guard34428 -> caffeinate34429.
The guard watch independently names34428. The numerical command, source,
4702runtime pins, guard/wait policy and inputs remain unchanged. Original
labelled observation/recipe are preserved, not edited during the run.

Original accounting recipe's uniqueness assertion would reject these aliased
labels. Do NOT bypass or falsify it. Use the following concrete account recipe
which binds the actual observed process roles to velocity_2k001_owner_observation.json
and preserves original labels separately. Add observed numerical child if the
launcher captures it; check every actual owned PID is gone and reconcile all
344terminal receipts before numerical readback. This corrects experiment
bookkeeping only; existing production source/tests are unchanged. A future
launcher must identify caffeinate's actual fork/exec roles rather than reuse
the old labelling assumption. No restart, retry, source/input change or cap increase.

Publish/download-byte verify this account recipe and owner observation BEFORE
account execution. Exact concrete substitute; never execute old account recipe.
The qualified snapshot was taken during the live120normal-second wait, not
inferred from a stale lock.

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
m=json.loads((R/'velocity_2k001_manifest.json').read_text());root=Path(m['cwd']);rp=root/'results/response/receipt.json'
assert Path(__file__).read_bytes()==(root/'account-qualified-prospective.py').read_bytes()
r=json.loads(rp.read_text());w=json.loads((root/'campaign_launch_watch.json').read_text())
original=json.loads((root/'observed-processes.json').read_text())
qualified=json.loads((root/'qualified-owner-observation.json').read_text())
assert (root/'qualified-owner-observation.json').read_bytes()==(R/'velocity_2k001_owner_observation.json').read_bytes()
pids=qualified['actual_owned_processes'].copy()
assert pids==dict(launcher=34084,guard=34428,caffeinate=34429)
assert original['launcher']==pids['launcher'] and original['guard']==original['caffeinate']==pids['guard']
assert qualified['observed_ps_rows']['34428']['ppid']==34084 and qualified['observed_ps_rows']['34429']['ppid']==34428
if 'child' in original:pids['child']=original['child']
assert w['phase'] in ('completed','failed') and w['pid']==pids['guard']
assert {'launcher','caffeinate','guard'}<=set(pids) and len(set(pids.values()))==len(pids)
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],capture_output=True,text=True)
assert not processes.stdout.strip(),'Owned process remains; inspect without restarting'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256']
assert r['continuous_deadline_s']==20 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'expanded_moment_full001_budget_audit.json').read_text());ids={e['receipt']['path']:e['receipt'] for e in old['records']}
last=json.loads((R/'expanded_moment_full001_terminal_accounting.json').read_text());ids[last['receipt']['path']]=last['receipt'];assert len(ids)==343
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==344 and set(map(str,paths))==set(ids)|{str(rp)}
historical={e['receipt']['path'] for e in old['records'] if e['campaign']=='historical'}
after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=42000
out=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(R/'velocity_2k001_manifest.json'),receipt=identity(rp),watch=w,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=344,historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=42000,remaining_new_guarded_s=42000-after,scientific_acceptance=False,qualified_owner_observation=identity(R/'velocity_2k001_owner_observation.json'),original_labelled_observation=identity(root/'observed-processes.json'))
p=R/'velocity_2k001_terminal_accounting.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
