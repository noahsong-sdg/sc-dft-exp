# Paired workspace and locality material pilot admission 001

Reserve ONE 60-second guarded 64 LEFT-row run at fresh root
research/raw/native-direct-reuse-pilot-v1-002. This compares the accepted old
material pilot against the freshly built paired scratch/locality candidates.
Keep the same 2 K state, rank58, counts66867/67940, startup, kernel arithmetic,
reference libraries, input basis and retained outputs. The qualified owner
requires bitwise equality of ALL7818806 G entries, retained kernels/weights,
independent summaries and selected independent contractions. A build alone
does not establish material correctness, memory or speed.

Source0b8d9a2ae03288db48b31f6ae899387a8cabc250/public CI46461440391 SUCCESS:
1130 tests/10 platform skips/all9 newowner tests ran/moment PASS. Sources must
match exactly; report/admission-only commits allowed. The accepted candidate
build binds19 fresh objects/902 bitwise cache checks/arm64/noAccelerate and
independent3230 bindings. No rebuild, full sweep, retry, cap increase, paid
compute or physical response adoption is authorized by this admission.

Rehashed349 terminal receipts: new41673.80427799793/42000s, historical
11357.646588291973s. Remaining326.1957220020704s; worst60s reservation gives
41733.80427799793s new and53091.4508662899s cumulative, below57600s conditional
ceiling. Audit whole0.11s/RSS27361280B/zero swaps is extra unguarded cost.

Planning anchor: accepted oldpilot guard30.885444209s, peak1035796480B,
kernelCPU0.454156s/direct+summaryCPU0.203630s. Those phase CPU times exclude
much startup work; whole guard minus phaseCPU is NOT a measured startup timer.
One paired sample supports only an observed comparison, not statistically
established speedup or general scaling. Report all timings including any
regression; preserve exact native reduction order and reject any G mismatch.
The proposed improvements remove demonstrated automatic-allocation sites and
repeated point-array traversals; static facts do not establish runtime savings.

Staging allowance20–60s; each readback/recheck60–180s. Last actual independent
readbacks were23.66/27.35s and about201MiB RSS, exceeding the old160MiB planning
estimate. Plan up to256MiB here, still measure actual; 3GiB hard guard cap.
Fresh retained outputs about150MiB plus executable; no extra whole G copy in
reader. Tests/CI/staging/quiet/publication/interpretation remain additional
costs. The pilot is worthwhile only as this discriminating controlled check;
no further optimization round automatically follows.

One watcher/heavy job,120 continuous normal-pressure seconds/20min quiet ceiling,
3GiB group/workspace,1.5GiB free disk,256MiB per file,16MiB console, one-thread
BLAS/OpenMP and scoped caffeinate. Leave Brave/Docker/OrbStack and unrelated
processes untouched. Follow exact handles to terminal; timeout is not permission
to restart. Publish admission and root-identical manifest, download-byte-verify
before launch. Charge and publish/download-byte-verify WHOLE terminal receipt
including failure/cleanup before numerical acceptance. Failure stops admission.
No conditioned equilibrium radius, operator norm, current functional, 4 K gap,
physical stiffness/penetration depth or1% numerical accuracy is implied.

## Stage after exact source CI

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_reuse_pilot_v1 import stage,merge
from inverse_material_run import identity,check_pins
source='0b8d9a2ae03288db48b31f6ae899387a8cabc250';run='46461440391'
ci=json.loads(subprocess.check_output(['gh','run','view',run,'--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert not subprocess.check_output(['git','diff',source,'--','research/*.py','research/*.f90','research/*.mk'],cwd=R.parent,text=True)
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
audit=json.loads((R/'direct_reuse_pilot001_budget_audit.json').read_text()); totals=dict(new=0.,historical=0.)
for row in audit['records']:
 assert identity(row['receipt']['path'])==row['receipt']
 receipt=json.loads(Path(row['receipt']['path']).read_text())
 assert receipt['wall_s']==row['wall_s'] and receipt['status']==row['status']
 totals[row['campaign']]+=row['wall_s']
assert len(audit['records'])==349 and totals==audit['totals_s']
began=time.perf_counter();root=R/'raw/native-direct-reuse-pilot-v1-002'
m=stage(*(R/name for name in ('direct_reuse_build001_manifest.json','direct_reuse_build001_result.json','native_joint_full001_manifest.json','native_joint_full001_result.json','basis_point_full001_manifest.json','basis_point_full001_result.json','basis_point_full001_validation.json')),root,native_total_before_s=totals['new'],native_cap_s=42000)
pins={p['path']:p for p in m['files']}
for name in ('test_temperature_direct_reuse_pilot_v1.py','test_direct_projection_pilot_controls_v1.py','DIRECT_REUSE_OWNERS001.md','DIRECT_REUSE_PILOT_ADMISSION001.md','direct_reuse_pilot001_budget_audit.json'):
 item=identity(R/name);merge(pins,{item['path']:item})
m['files']=list(pins.values())
m.update(source_commit=source,source_ci=ci,historical_guarded_s=totals['historical'],staging_preflight=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n'
(root/'run-manifest.json').write_text(payload);(R/'direct_reuse_pilot001_manifest.json').write_text(payload)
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
mp=R/'direct_reuse_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
audit=json.loads((R/'direct_reuse_pilot001_budget_audit.json').read_text());totals=dict(new=0.,historical=0.)
for row in audit['records']:
 assert identity(row['receipt']['path'])==row['receipt']
 raw=json.loads(Path(row['receipt']['path']).read_text());assert raw['wall_s']==row['wall_s'] and raw['status']==row['status']
 totals[row['campaign']]+=row['wall_s']
assert len(audit['records'])==349 and totals['new']==m['new_native_total_before_s'] and totals['historical']==m['historical_guarded_s']
p=root/'results/material/receipt.json';receipt=json.loads(p.read_text())
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd']
assert math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0 and receipt['status'] in ('PASS','FAIL')
after=totals['new']+receipt['wall_s']
result=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(p),watch=json.loads((root/'campaign_launch_watch.json').read_text()),status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=totals['new'],new_guarded_after_s=after,all_terminal_receipt_count=350,historical_guarded_s=totals['historical'],combined_guarded_after_s=after+totals['historical'],new_guarded_cap_s=m['admitted_native_cap_s'],remaining_new_guarded_s=m['admitted_native_cap_s']-after,scientific_acceptance=False)
(R/'direct_reuse_pilot001_terminal_accounting.json').write_text(json.dumps(result,indent=2)+'\n')
(R/'direct_reuse_pilot001_guard_receipt.json').write_bytes(p.read_bytes())
print(json.dumps(result,indent=2))
```

Publish/download-verify the charge, including failures/cleanup, BEFORE reading
numerical output for acceptance. Failure means stop this admission; no retry.

## Numerical readback, then separate persisted recheck

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_reuse_pilot_v1 import analyze
from inverse_material_run import identity
mp=R/'direct_reuse_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
a=json.loads((R/'direct_reuse_pilot001_terminal_accounting.json').read_text())
assert a['receipt']==identity(root/'results/material/receipt.json') and a['status']=='PASS'
assert a['new_guarded_after_s']==m['new_native_total_before_s']+a['guard_wall_s'] and a['scientific_acceptance'] is False
began=time.perf_counter();r=analyze(mp)
assert r['terminal_guard_pass'] is False
assert r['measured']['all_paired_projection_entries_bitwise_equal']==7818806
r['post_guard_readback_cost']=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
(root/'native-direct-pilot-readback.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps(r['post_guard_readback_cost']))
```

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_reuse_pilot_v1 import analyze
from compact_tile_material import accepted
from inverse_material_run import identity
from fetch_public_response_inputs import digest
mp=R/'direct_reuse_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rp=R/'direct_reuse_pilot001_result.json'
assert not rp.exists();a=json.loads((R/'direct_reuse_pilot001_terminal_accounting.json').read_text())
assert a['receipt']==identity(root/'results/material/receipt.json') and a['status']=='PASS'
began=time.perf_counter();fresh=analyze(mp);rawpath=root/'native-direct-pilot-readback.json';raw=json.loads(rawpath.read_text())
assert all(raw.get(k)==v for k,v in fresh.items()) and raw['terminal_guard_pass'] is False
assert fresh['measured']['all_paired_projection_entries_bitwise_equal']==7818806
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

## Preflight correction before any native launch

First staging session25095 exited1 after24.64s,44498944B peak RSS/zero swaps.
The recipe required extra evidence files to be absent; the accepted baseline
already pins test_direct_projection_pilot_controls_v1.py and the candidate
build pins DIRECT_REUSE_OWNERS001.md. This is a recipe collision, not a changed
input or native failure. Use the qualified owner merge function, which permits
identical inherited identities and rejects conflicting identities. A local
regression check exercised both cases. Preserve the unlaunched partial root
native-direct-reuse-pilot-v1-001; no watch or native outputs exist there. The
corrected recipe uses fresh root native-direct-reuse-pilot-v1-002, with unchanged
60s reservation, sources, inputs and readbacks. No guarded time was consumed.
