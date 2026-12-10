# Fresh direct projection build admission 001

Question: can the source-qualified direct input/pass link against the same
matched2K public-QE/reference-library inputs and pass902cache controls, using
19fresh custom compiles? This prerequisite does not evaluate a material response.

One fresh root: research/raw/native-direct-build-v1-001; phase direct-v1. Exact
source commit and successful public CI must be verified before staging and are
stored in the public/root byte-identical manifest. Owner:
temperature_direct_projection_build_v1.py. Direct arithmetic/input source0ea97d0
already passed CI46445792346; the new build-owner source requires its own gate.
Expected exact source/object/console/link closure, reference static BLAS/LAPACK,
arm64, no historical custom objects/Accelerate/unsafe arithmetic,902cache checks.

Budget audit direct_projection_build001_budget_audit.json rehashes346terminal
receipts including failures: new41616.82373191463s + historical11357.646588291973s.
Existing new cap42000s leaves383.1762680853717s. Reserve ONE60s build; worst new
41676.82373191463s and combined53034.4703202066s, below57600s conditional ceiling.
No cap increase or automatic retry. Previous matched v4build11.9755s/~127MiB is
only a forecast anchor, not a runtime guarantee. This build adds a different
reader/pass but the same19-source closure;60s is the hard limit.

One watcher/heavy job;120continuous normal-pressure seconds,20min quiet ceiling,
3GiBgroup/workspace limits,1.5GiBdisk reserve,256MiBfiles,16MiBconsole, one-thread
BLAS/OpenMP and scoped caffeinate. Leave Brave/Docker/OrbStack/unrelated processes
untouched. Quiet wait, staging, postchecks, tests/CI and model work are extra
costs. No paid compute or new physical kernel run. Build result remains raw and
unaccepted until the WHOLEterminalreceipt is charged/published, then persisted
checks pass. No norm/root/response acceptance follows a successful build.

## Staging recipe (after exact source CI)

Invoke with exact source SHA and run ID. No guard/watcher is started by staging.

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_projection_build_v1 import stage
from inverse_material_run import check_pins,identity
source,run_id=sys.argv[1:]
ci=json.loads(subprocess.check_output(['gh','run','view',run_id,'--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R.parent,text=True).strip()==source
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
began=time.perf_counter();root=R/'raw/native-direct-build-v1-001'
m=stage(R/'temperature_inverse001_manifest.json',R/'temperature_inverse001_result.json',root)
for name in ('test_temperature_direct_projection_build_v1.py','DIRECT_PROJECTION_BUILD_OWNER001.md','DIRECT_PROJECTION_BUILD_ADMISSION001.md','direct_projection_build001_budget_audit.json'):
 item=identity(R/name)
 assert all(p['path']!=item['path'] for p in m['files'])
 m['files'].append(item)
cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
m.update(source_commit=source,source_ci=ci,staging_preflight=cost,new_native_total_before_s=41616.82373191463,admitted_native_cap_s=42000,historical_guarded_s=11357.646588291973)
assert m['new_native_total_before_s']+60<m['admitted_native_cap_s']
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n'
(root/'run-manifest.json').write_text(payload);(R/'direct_projection_build001_manifest.json').write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),staging_preflight=cost)))
```

Publish and download-byte-verify this admission and the staged public manifest
BEFORE one scoped guard launch. The launch command uses the frozen guard:
`python3.13 research/macos_native_guard_v2.py build 60 ROOT python3.13 research/temperature_direct_projection_build_v1.py`
with absolute paths and the exact staged interpreter. Record live launcher/
guard/scoped-caffeinate ownership and follow those handles to terminal; a polling
timeout never authorizes restart. No pinned source/input edits during execution.

## Terminal accounting recipe (before numerical acceptance)

```python
import datetime,json,math,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
mp=R/'direct_projection_build001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd'])
audit=json.loads((R/'direct_projection_build001_budget_audit.json').read_text());totals=dict(new=0.,historical=0.)
for row in audit['records']:
 assert identity(row['receipt']['path'])==row['receipt']
 raw=json.loads(Path(row['receipt']['path']).read_text())
 assert raw['wall_s']==row['wall_s'] and raw['status']==row['status']
 totals[row['campaign']]+=row['wall_s']
assert len(audit['records'])==346 and totals['new']==m['new_native_total_before_s']
assert totals['historical']==m['historical_guarded_s']
p=root/'results/build/receipt.json';receipt=json.loads(p.read_text())
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd']
assert math.isfinite(receipt['wall_s']) and receipt['wall_s']>=0
assert receipt['status'] in ('PASS','FAIL')
after=totals['new']+receipt['wall_s']
result=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(mp),receipt=identity(p),watch=json.loads((root/'campaign_launch_watch.json').read_text()),status=receipt['status'],exit=receipt['exit'],error=receipt['error'],guard_wall_s=receipt['wall_s'],new_guarded_before_s=totals['new'],new_guarded_after_s=after,all_terminal_receipt_count=347,historical_guarded_s=totals['historical'],combined_guarded_after_s=after+totals['historical'],new_guarded_cap_s=m['admitted_native_cap_s'],remaining_new_guarded_s=m['admitted_native_cap_s']-after,scientific_acceptance=False)
(R/'direct_projection_build001_terminal_accounting.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
```

Publish that charge first, including failure/cleanup time. Only a terminal PASS
allows the separate independent persisted build check below. A failed build is
not rerun without a new evidence-based decision and fresh directory.

## Independent persisted acceptance recipe

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_direct_projection_build_v1 import parent,plan_check,sources,MAKEFILES
from inverse_material_run import identity,check_pins,require
from fetch_public_response_inputs import digest
from compact_tile_material import accepted
began=time.perf_counter();mp=R/'direct_projection_build001_manifest.json';rp=R/'direct_projection_build001_result.json'
assert not rp.exists();m=json.loads(mp.read_text());root=Path(m['cwd'])
account=json.loads((R/'direct_projection_build001_terminal_accounting.json').read_text())
receipt=json.loads((root/'results/build/receipt.json').read_text())
assert account['receipt']==identity(root/'results/build/receipt.json') and account['scientific_acceptance'] is False
assert account['new_guarded_after_s']==m['new_native_total_before_s']+receipt['wall_s']
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==60 and 0<receipt['wall_s']<60
assert max(receipt[k] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))<=m['group_rss_cap_bytes']
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
assert mp.read_bytes()==(root/'run-manifest.json').read_bytes()
pins=check_pins(m);qe,closure=parent(m['inverse_manifest'],m['inverse_result'])
assert str(qe)==m['qe_root'] and all(pins.get(k)==v for k,v in closure.items())
require(pins,(R/'temperature_direct_projection_build_v1.py',*(R/name for name in MAKEFILES),*sources('direct-v1').values(),qe/'make.inc'))
rawpath=root/'native-direct-build-result.json';raw=json.loads(rawpath.read_text())
assert raw['terminal_guard_pass'] is False and raw['inputs_unchanged'] and raw['manifest_sha256']==digest(mp) and raw['phase']=='direct-v1'
assert raw['fresh_compile_count']==19 and raw['build_plan_matches_console'] and raw['cache_checks']==902 and raw['cache_all_bitwise_equal']
assert raw['historical_custom_objects_used'] is False and raw['material_runtime_qualified'] is False and raw['full_space_conditioning_verified'] is False
assert plan_check((root/'build-plan.txt').read_text(),pins,'direct-v1',qe)==19
assert {p.name for p in root.glob('*.o')}==set(sources('direct-v1'))
for name,item in raw['outputs'].items():assert identity(root/name)==item
exe=root/'temperature-direct-projection.x';architecture=subprocess.check_output(['/usr/bin/file',str(exe)],text=True);libraries=subprocess.check_output(['/usr/bin/otool','-L',str(exe)],text=True)
assert 'Mach-O 64-bit executable arm64' in architecture and 'Accelerate' not in libraries
console=(root/'results/build/console.log').read_text()
assert console.startswith((root/'build-plan.txt').read_text())
assert json.loads(console.splitlines()[-1])==raw
check_pins(m);cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
r=dict(raw,terminal_guard_pass=True,receipt=receipt,readback_sha256=digest(rawpath),source_ci=m['source_ci'],independent_persisted_recheck=True,post_guard_recheck_cost=cost,architecture=architecture,dynamic_libraries=libraries,guarded_native_total_before_s=m['new_native_total_before_s'],guarded_native_total_after_s=account['new_guarded_after_s'],guarded_native_cap_s=m['admitted_native_cap_s'])
assert r['guarded_native_total_after_s']<r['guarded_native_cap_s']
rp.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,allpins=accepted(mp,rp,'build','native-direct-build-result.json')
print(json.dumps(dict(pins=len(allpins),receipt=receipt,post_guard=cost,native_total_s=r['guarded_native_total_after_s'],fresh_compile_count=19,cache_checks=902,architecture=architecture,libraries=libraries),indent=2))
```

A successful build enables a separately owned/qualified material pilot, not an
automatic full sweep. Existing remaining383s cannot fit the unchanged991s pass.
Actual conditioning/root,4K, error allocation, functional/current/reference and
public rights-cleared cold start remain open. The full scientific goal is active.
