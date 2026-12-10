# Prospective2K finer-velocity replay001

The original2K response uses second-order32-grid velocities. Existing finer64
fourth-order velocities on EXACT original32 support are available; their old
8.05K percentages are not2K evidence. Preflight rechecked3670original2K inputs,
2548native refinement inputs,35scientific cache inputs, strict native assignment
and134807actual2K states/ownbeta. First preflight assertion mistakenly compared
two active counts to a three-field padded shape; fixed only the temporary recipe
to check counts+[max(counts)]. Failed preflight cost additional/not fully timed;
no material output/guard then. Successful preflight6.7841s/128565248B.

Freeze actual2K gap/state. Replay existing source-qualified v3 reader against
finer-velocity cache, no new native kernels. Previous same reader0.913s/162MiB
and rank51 finer replay1.028s/174MiB justify<3s/<256MiB forecast/hard20s.
20s is within574.3395396270789sremaining; no cap increase/retry. One owner,120s
continuous normal pressure/20min ceiling, existing3GiB guards/file/disk/logcaps,
single-thread/scoped caffeinate-i. Brave/Docker/OrbStack untouched.

Sourcefdf992e CI46420431136SUCCESS1084tests192.002s/9platform skips/all3new ran;
local1084tests242.042s/no skips/733compile/moment/diffPASS. Runtime sources
match exactCI commit; no source edits. Manifest full closure includes all343
prior receipts. Download-byte verify public admission/manifest before launch.
Account entire terminal guard receipt (even failure) and verify owned processes
gone BEFORE reading numerical stdout. Publish accounting before acceptance.
Saved full rerun must match guarded JSON; all context/source/input/output checks
and before/after pins; refined omitted-support bound separately recomputed.
No derivative continuum bound, physical response,4K, conditioning or experimental
accuracy is supplied. Whole workflow tests/CI/preflight/staging/quiet/readback/
model/publication cost additional to guarded receipt. No uncertainty goal relaxed.

Exact recipes from repo root, Python3.13, no -O. Fresh root only; never restart.

### launch

```python
import json,os,subprocess,time,urllib.request
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');P=R.parent
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for n in ('VELOCITY_2K_ADMISSION001.md','velocity_2k001_manifest.json'):
 assert urllib.request.urlopen(f'https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/{head}/research/{n}',timeout=30).read()==(R/n).read_bytes()
m=json.loads((R/'velocity_2k001_manifest.json').read_text());root=Path(m['cwd'])
assert Path(__file__).read_bytes()==(root/'launch-prospective.py').read_bytes()
assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
p=subprocess.Popen(['/usr/bin/caffeinate','-i','/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'response','20',str(root),*m['command']])
pids=dict(launcher=os.getpid(),caffeinate=p.pid);print('PUBLIC_BYTES_VERIFIED '+head+' '+json.dumps(pids),flush=True)
while p.poll() is None:
 try:w=json.loads((root/'campaign_launch_watch.json').read_text())
 except (FileNotFoundError,json.JSONDecodeError):w={}
 if 'pid' in w:pids['guard']=w['pid']
 if w.get('phase')=='running' and 'child' not in pids:
  rows=subprocess.check_output(['/bin/ps','-axo','pid=,ppid=,command='],text=True)
  for row in rows.splitlines():
   fields=row.split(None,2)
   if len(fields)==3 and int(fields[1])==pids['guard'] and 'anisotropic_moment_analysis_v3.py' in fields[2]:
    pids['child']=int(fields[0]);print('OBSERVED_CHILD '+json.dumps(pids),flush=True)
 (root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
 time.sleep(.03 if w.get('phase')=='running' or w.get('normal_seconds',0)>=105 else 1)
(root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
if p.returncode:raise RuntimeError('Guard/caffeinate exit '+str(p.returncode))
```

### account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
m=json.loads((R/'velocity_2k001_manifest.json').read_text());root=Path(m['cwd']);rp=root/'results/response/receipt.json'
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
r=json.loads(rp.read_text());w=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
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
out=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(R/'velocity_2k001_manifest.json'),receipt=identity(rp),watch=w,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=344,historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=42000,remaining_new_guarded_s=42000-after,scientific_acceptance=False)
p=R/'velocity_2k001_terminal_accounting.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```

### accept

```python
import json,math,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from anisotropic_moment_analysis_v3 import analyze
from cell_moment_cache import read_pair
from omitted_moment_support import omitted_summary
start=time.perf_counter();mp=R/'velocity_2k001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
pins=check_pins(m);account=json.loads((R/'velocity_2k001_terminal_accounting.json').read_text())
receipt=json.loads((root/'results/response/receipt.json').read_text());assert account['receipt']==identity(root/'results/response/receipt.json')
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None and account['scientific_acceptance'] is False
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['continuous_deadline_s']==20 and receipt['guard_source_sha256']==m['guard_source_sha256']
assert 0<receipt['wall_s']<20 and all(0<=receipt[k]<=m['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
rawpath=root/'results/response/console.log';raw=json.loads(rawpath.read_text());checked=analyze(m['cache'],m['statepath'],m['prepare'],m['cache_manifest'])
assert checked==raw
old=json.loads((R/'compact_response_2k001_result.json').read_text());assert checked['beta']==old['beta']==m['beta']
assert checked['compact_state_readback']==old['compact_state_readback'] and checked['assignment']['mapping_compatible']
assert checked['dimensions']==old['dimensions'] and checked['omitted_native_states']==old['omitted_native_states']==[12288,12288]
assert checked['cached_constant_control_max_absolute_error']<1e-12
comparison=[]
dims,p,moments,avg=read_pair(Path(m['cache']))
for side,(new,base) in enumerate(zip(checked['grids'],old['grids'])):
 assert new['retained_resolved_states']==base['retained_resolved_states'] and new['combined_raw_second']>0
 support=omitted_summary(dims,moments,avg,side,m['beta'],p[1],p[0]);assert support['single_cell_band_pairs']==0
 comparison.append(dict(grid=side+1,baseline_response=base['combined_raw_second'],refined_response=new['combined_raw_second'],relative_change=new['combined_raw_second']/base['combined_raw_second']-1,omitted_support=support))
a,b=[g['combined_raw_second'] for g in checked['grids']];spread=(a-b)/((a+b)/2)
assert check_pins(m)==pins
out=dict(result=checked,comparison=comparison,signed_grid_difference_over_mean=spread,
 independent_persisted_full_replay_matches=True,manifest=identity(mp),raw_json=identity(rawpath),receipt=receipt,watch=identity(root/'campaign_launch_watch.json'),checked_input_identities=len(pins),new_native_kernel_calls=0,
 derivative_convergence_bounded=False,conditioned_gap_error_bounded=False,physical_response_verified=False,
 cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
rp=R/'velocity_2k001_result.json';assert not rp.exists();rp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');assert json.loads(rp.read_text())==out
print(json.dumps(dict(comparison=comparison,spread=spread,cost=out['cost'],pins=len(pins)),indent=2))
```
