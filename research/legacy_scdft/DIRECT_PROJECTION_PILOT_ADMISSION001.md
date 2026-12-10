# Direct projection material pilot admission 001

Question: does the freshly source-built direct point-basis pass reproduce the
same retained 2 K kernels/weights and independently checked partial projections,
with acceptable laptop memory, and how much runtime remains in kernel generation
versus contraction? A successful build is not evidence of material performance.
This pilot is a necessary measurement before deciding whether further direct
projection work can help establish a reliable equilibrium/response calculation.

Reserve ONE 60-second native guard at a fresh root
`research/raw/native-direct-pilot-v1-001`, exactly 64 LEFT rows, rank58,
counts66867/67940, unchanged matched2K state/startup. Owner source commit
2954092b7b976fc1a14a153f862c439d62f44190 requires successful public CI46454226968.
Every Python/Fortran/make source difference from that commit must be empty before
staging. Additional admission/report-only commits are allowed. No full sweep,
retry, cap increase, paid compute or physical-response adoption is admitted.

Budget audit `direct_projection_pilot001_budget_audit.json` rehashes347 actual
terminal receipts: new41630.51804928947s + historical11357.646588291973s. Cap42000s
leaves369.4819507105276s. Worst reservation gives41690.51804928947s new and
53048.164637581445s cumulative, below57600s conditional ceiling. Audit cost:
whole0.17s/RSS27377664B/0swaps, additional unguarded work.

Price and uncertainty: old native64LEFT v2 pilot33.830442583s/~1.09GiB is only a
planning anchor. The new pass changes contraction/storage; neither its material
memory nor speed is established. Guard60s and3GiB are hard caps. Real parent
checking measured13.87s/~38MiB; allow20–40s staging and60–180s per post-guard
readback/recheck as planning allowances, measured separately (not guarantees).
The streaming reader retains one point array and selected summands, not a full
second G or two kernel tiles; estimate below160MiB for its material readback,
subject to actual measurement. New retained outputs roughly150MiB plus executable.
Quiet wait120–1200s, tests/CI, publication, interpretation and model work are
additional costs. These costs remain worthwhile for one discriminating pilot;
they do not authorize an unlimited sequence of tooling changes or runs.

One watcher/heavy job;120continuous normal-pressure seconds,20min quiet ceiling,
3GiBgroup/workspace,1.5GiBdisk reserve,256MiBfiles,16MiBconsole, one-thread
BLAS/OpenMP and scoped caffeinate. Leave Brave/Docker/OrbStack/unrelated processes
untouched. Follow exact live handles to terminal; timeout is not restart authority.

## Stage after exact source CI

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_projection_pilot_v1 import stage
from inverse_material_run import identity,check_pins
source='2954092b7b976fc1a14a153f862c439d62f44190';run='46454226968'
ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert not subprocess.check_output(['git','diff',source,'--','research/*.py','research/*.f90','research/*.mk'],cwd=R.parent,text=True)
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
audit=json.loads((R/'direct_projection_pilot001_budget_audit.json').read_text()); totals=dict(new=0.,historical=0.)
for row in audit['records']:
 assert identity(row['receipt']['path'])==row['receipt']
 receipt=json.loads(Path(row['receipt']['path']).read_text())
 assert receipt['wall_s']==row['wall_s'] and receipt['status']==row['status']
 totals[row['campaign']]+=row['wall_s']
assert len(audit['records'])==347 and totals==audit['totals_s']
began=time.perf_counter();root=R/'raw/native-direct-pilot-v1-001'
m=stage(*(R/name for name in ('direct_projection_build001_manifest.json','direct_projection_build001_result.json','native_joint_full001_manifest.json','native_joint_full001_result.json','basis_point_full001_manifest.json','basis_point_full001_result.json','basis_point_full001_validation.json')),root,native_total_before_s=totals['new'],native_cap_s=42000)
for name in ('test_temperature_direct_projection_pilot_v1.py','test_direct_projection_pilot_controls_v1.py','DIRECT_PROJECTION_PILOT_OWNER001.md','DIRECT_PROJECTION_PILOT_ADMISSION001.md','direct_projection_pilot001_budget_audit.json'):
 item=identity(R/name);assert all(p['path']!=item['path'] for p in m['files']);m['files'].append(item)
m.update(source_commit=source,source_ci=ci,historical_guarded_s=totals['historical'],staging_preflight=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n'
(root/'run-manifest.json').write_text(payload);(R/'direct_projection_pilot001_manifest.json').write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),staging_preflight=m['staging_preflight'])))
```

Publish/download-byte-verify this admission and the public staged manifest BEFORE
launch. Exact guard argv: python3.13 macos_native_guard_v2.py material 60 ROOT
ROOT/direct-native.x -in ROOT/native.in, all absolute paths. Use the existing
scoped_guard_launch.launch helper so caffeinate owns only that guard lifetime.

## Charge the whole terminal receipt first

```python
import datetime,json,math,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'direct_projection_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
audit=json.loads((R/'direct_projection_pilot001_budget_audit.json').read_text());totals=dict(new=0.,historical=0.)
for row in audit['records']:
 assert identity(row['receipt']['path'])==row['receipt']
 raw=json.loads(Path(row['receipt']['path']).read_text());assert raw['wall_s']==row['wall_s'] and raw['status']==row['status']
 totals[row['campaign']]+=row['wall_s']
assert len(audit['records'])==347 and totals['new']==m['new_native_total_before_s'] and totals['historical']==m['historical_guarded_s']
p=root/'results/material/receipt.json';receipt=json.loads(p.read_text())
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd']
assert math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0 and receipt['status'] in ('PASS','FAIL')
after=totals['new']+receipt['wall_s']
result=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(p),watch=json.loads((root/'campaign_launch_watch.json').read_text()),status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=totals['new'],new_guarded_after_s=after,all_terminal_receipt_count=348,historical_guarded_s=totals['historical'],combined_guarded_after_s=after+totals['historical'],new_guarded_cap_s=m['admitted_native_cap_s'],remaining_new_guarded_s=m['admitted_native_cap_s']-after,scientific_acceptance=False)
(R/'direct_projection_pilot001_terminal_accounting.json').write_text(json.dumps(result,indent=2)+'\n')
(R/'direct_projection_pilot001_guard_receipt.json').write_bytes(p.read_bytes())
print(json.dumps(result,indent=2))
```

Publish/download-verify the charge, including failures/cleanup, BEFORE reading
numerical output for acceptance. Failure means stop this admission; no retry.

## Numerical readback, then separate persisted recheck

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_projection_pilot_v1 import analyze
from inverse_material_run import identity
mp=R/'direct_projection_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
a=json.loads((R/'direct_projection_pilot001_terminal_accounting.json').read_text())
assert a['receipt']==identity(root/'results/material/receipt.json') and a['status']=='PASS'
assert a['new_guarded_after_s']==m['new_native_total_before_s']+a['guard_wall_s'] and a['scientific_acceptance'] is False
began=time.perf_counter();r=analyze(mp)
assert r['terminal_guard_pass'] is False
r['post_guard_readback_cost']=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
(root/'native-direct-pilot-readback.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps(r['post_guard_readback_cost']))
```

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_projection_pilot_v1 import analyze
from compact_tile_material import accepted
from inverse_material_run import identity
from fetch_public_response_inputs import digest
mp=R/'direct_projection_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rp=R/'direct_projection_pilot001_result.json'
assert not rp.exists();a=json.loads((R/'direct_projection_pilot001_terminal_accounting.json').read_text())
assert a['receipt']==identity(root/'results/material/receipt.json') and a['status']=='PASS'
began=time.perf_counter();fresh=analyze(mp);rawpath=root/'native-direct-pilot-readback.json';raw=json.loads(rawpath.read_text())
assert all(raw.get(k)==v for k,v in fresh.items()) and raw['terminal_guard_pass'] is False
assert a['new_guarded_after_s']==m['new_native_total_before_s']+fresh['receipt']['wall_s']
assert a['new_guarded_after_s']<m['admitted_native_cap_s'] and a['scientific_acceptance'] is False
r=dict(raw,terminal_guard_pass=True,source_ci=m['source_ci'],source_commit=m['source_commit'],readback_sha256=digest(rawpath),independent_persisted_recheck=True,post_guard_recheck_cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True),guarded_native_total_before_s=m['new_native_total_before_s'],guarded_native_total_after_s=a['new_guarded_after_s'],guarded_native_cap_s=m['admitted_native_cap_s'])
rp.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,pins=accepted(mp,rp,'material','native-direct-pilot-readback.json')
print(json.dumps(dict(pins=len(pins),cost=r['post_guard_recheck_cost'],measured=r['measured'])))
```

Independent sums are independent of native contraction; persisted recheck is a
separate process replay of the same qualified checker, not a second physical
model. Report actual full guard/watcher/staging/readback/recheck costs, kernel
and direct CPU, and partial scope. No full-space conditioning, root, 4 K gap,
functional/current qualification, convergence/error allocation or public cold
start follows automatically. The scientific goal remains active.
