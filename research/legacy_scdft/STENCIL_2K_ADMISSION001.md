# Prospective actual2K32fourth stencil replay001

Question: separate velocity stencil order from mesh spacing in the measured
+8.476%2K sensitivity. Reuse existing32fourth cache, actual2K rank58state/beta,
original32support, no new kernels/bands. Preflight strict assignment passes;
raw/averaged energy/DOS/curvature and assignment energies/weights/curvature/
band/cell indices bitwise identical to original, only velocity fields differ.
The64fourth2K diagnostic already accepted independently. No use of8.05K
percentages, inferred gap or fitted normalization.

One20s guard fits573.426248668693sheadroom under42000cap; forecast<3s/<256MiB
from prior0.913s/163MiB runs.120continuous normal-pressure seconds/20minwatch,
oneowner/3GiB/file/disk/log limits unchanged. Helper starts guarddirectly plus
separate caffeinate-i-w-knownPID; native child identified by parent and new
session/PGID=PID, not argument substrings. Root cause,13line fix and3regressions
including realMac fork/exec roles are source-qualified by exactCI/local gate
inmanifest beforelaunch. No native input/source changes or retries/cap increases.

Publish/download-byte verify this admission/manifest and copied recipes before
launch. Charge and publish whole345threceipt before numerical stdout/acceptance,
reconciling all344previous receipts. Independent complete saved v3 rerun equals
guardJSON, exactstate/beta/geometry/support and nativeconstantcontrols. Report
32fourthvs32second and64fourthvs32fourth, pairedspread, refined support bound.
Do not infer1%continuumaccuracy from two spacings or favor a finer number as
truth. Conditioning/current/4K/reference/coldstart goals remainopen. All
tests/build/CI/preflight/staging/quiet/readback/model/publication costs extra.
Brave/Docker/OrbStack and unrelated processes remain untouched.

Exact Python3.13 recipes from repo root; no -O, fresh root, no restart:

### launch

```python
import json,os,subprocess,time,urllib.request,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');P=R.parent;sys.path.insert(0,str(R))
from scoped_guard_launch import launch
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for n in ('STENCIL_2K_ADMISSION001.md','stencil_2k001_manifest.json'):
 assert urllib.request.urlopen(f'https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/{head}/research/{n}',timeout=30).read()==(R/n).read_bytes()
m=json.loads((R/'stencil_2k001_manifest.json').read_text());root=Path(m['cwd'])
assert Path(__file__).read_bytes()==(root/'launch-prospective.py').read_bytes()
assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
guard,idle=launch(['/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'response','20',str(root),*m['command']],root)
pids=dict(launcher=os.getpid(),guard=guard.pid,caffeinate=idle.pid)
print('PUBLIC_BYTES_VERIFIED '+head+' '+json.dumps(pids),flush=True)
while guard.poll() is None:
 try:w=json.loads((root/'campaign_launch_watch.json').read_text())
 except (FileNotFoundError,json.JSONDecodeError):w={}
 if 'pid' in w:assert w['pid']==guard.pid
 if w.get('phase')=='running' and 'child' not in pids:
  rows=subprocess.check_output(['/bin/ps','-axo','pid=,ppid=,pgid='],text=True)
  for row in rows.splitlines():
   pid,parent,group=map(int,row.split())
   if parent==guard.pid and group==pid:
    pids['child']=pid;print('OBSERVED_CHILD '+json.dumps(pids),flush=True)
 (root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
 time.sleep(.03 if w.get('phase')=='running' or w.get('normal_seconds',0)>=105 else 1)
idle.wait(timeout=5)
(root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
if guard.returncode:raise RuntimeError('Guard exit '+str(guard.returncode))
if idle.returncode:raise RuntimeError('Scoped caffeinate exit '+str(idle.returncode))
```

### account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
m=json.loads((R/'stencil_2k001_manifest.json').read_text());root=Path(m['cwd']);rp=root/'results/response/receipt.json'
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
r=json.loads(rp.read_text());w=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
assert w['phase'] in ('completed','failed') and w['pid']==pids['guard']
assert {'launcher','caffeinate','guard'}<=set(pids) and len(set(pids.values()))==len(pids)
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],capture_output=True,text=True)
assert not processes.stdout.strip(),'Owned process remains; inspect without restarting'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256']
assert r['continuous_deadline_s']==20 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'expanded_moment_full001_budget_audit.json').read_text());ids={e['receipt']['path']:e['receipt'] for e in old['records']}
last=json.loads((R/'expanded_moment_full001_terminal_accounting.json').read_text());ids[last['receipt']['path']]=last['receipt'];
previous=json.loads((R/'velocity_2k001_terminal_accounting.json').read_text());ids[previous['receipt']['path']]=previous['receipt'];assert len(ids)==344
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==345 and set(map(str,paths))==set(ids)|{str(rp)}
historical={e['receipt']['path'] for e in old['records'] if e['campaign']=='historical'}
after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=42000
out=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(R/'stencil_2k001_manifest.json'),receipt=identity(rp),watch=w,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=345,historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=42000,remaining_new_guarded_s=42000-after,scientific_acceptance=False)
p=R/'stencil_2k001_terminal_accounting.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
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
start=time.perf_counter();mp=R/'stencil_2k001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
pins=check_pins(m);account=json.loads((R/'stencil_2k001_terminal_accounting.json').read_text())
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
fine=json.loads((R/'velocity_2k001_result.json').read_text())
comparison=[]
dims,p,moments,avg=read_pair(Path(m['cache']))
for side,(new,base) in enumerate(zip(checked['grids'],old['grids'])):
 assert new['retained_resolved_states']==base['retained_resolved_states'] and new['combined_raw_second']>0
 support=omitted_summary(dims,moments,avg,side,m['beta'],p[1],p[0]);assert support['single_cell_band_pairs']==0
 comparison.append(dict(grid=side+1,baseline_response=base['combined_raw_second'],refined_response=new['combined_raw_second'],relative_change=new['combined_raw_second']/base['combined_raw_second']-1,refined64_response=fine['comparison'][side]['refined_response'],relative_64_vs_32_fourth=fine['comparison'][side]['refined_response']/new['combined_raw_second']-1,omitted_support=support))
a,b=[g['combined_raw_second'] for g in checked['grids']];spread=(a-b)/((a+b)/2)
assert check_pins(m)==pins
out=dict(result=checked,comparison=comparison,signed_grid_difference_over_mean=spread,
 independent_persisted_full_replay_matches=True,manifest=identity(mp),raw_json=identity(rawpath),receipt=receipt,watch=identity(root/'campaign_launch_watch.json'),checked_input_identities=len(pins),new_native_kernel_calls=0,
 derivative_convergence_bounded=False,conditioned_gap_error_bounded=False,physical_response_verified=False,
 cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
rp=R/'stencil_2k001_result.json';assert not rp.exists();rp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');assert json.loads(rp.read_text())==out
print(json.dumps(dict(comparison=comparison,spread=spread,cost=out['cost'],pins=len(pins)),indent=2))
```
