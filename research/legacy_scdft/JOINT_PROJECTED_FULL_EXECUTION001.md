# Complete projected pass001 — live ownership and prospective accounting

Exact public7c9be60cb21f1e45449a8a9eeadd837c581cc7a4 admission/manifest bytes verified before launch. Sole session1949; launcher30206, guard30525, scoped caffeinate30526. Watcher observed live waiting at normal pressure1. Require120continuous normal seconds before native child. Follow exact session/PIDs to terminal; no duplicate/retry/extension on observation timeout. Numerical sources/pins frozen. Prospective saved numerical readbacks are in admission; none executed. Charge entire terminal guard first. No new kernels/globalnorm/physical adoption yet.

## Prospective terminal accounting

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'joint_projected_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);receipt_path=root/'results/projected/receipt.json';receipt=json.loads(receipt_path.read_text());watch=json.loads((root/'campaign_launch_watch.json').read_text())
assert watch['pid']==30525 and watch['phase'] in ('completed','failed')
processes=subprocess.run(['ps','-p','30206,30525,30526,34918','-o','pid=,args='],text=True,capture_output=True)
assert not processes.stdout.strip(),'Owned guard/caffeinate/native PID still exists; inspect exact command before accounting'
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==1950 and receipt['status'] in ('PASS','FAIL') and math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0
old=json.loads((R/'joint_projected_full001_budget_audit.json').read_text());old_ids={row['receipt']['path']:row['receipt'] for group in old['records'].values() for row in group}
for name,item in old_ids.items():assert identity(Path(name))==item
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==339 and set(map(str,paths))==set(old_ids)|{str(receipt_path)}
historical={row['receipt']['path'] for row in old['records']['historical']};after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+receipt['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=41000
record=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(receipt_path),watch_snapshot=watch,status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=len(paths),historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=41000,remaining_new_guarded_s=41000-after,scientific_acceptance=False)
out=R/'joint_projected_full001_terminal_accounting.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

```

Quiet gate passed; actual native child34918 observed live under guard30525, beginning context verification. No projected tile completion yet at this observation. Accounting now checks that child too.
