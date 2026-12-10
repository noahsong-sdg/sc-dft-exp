# Fresh joint native build v4 admission001

Question: does the exact source-qualified joint/control-preserving v4driver
compile from the matched2K public-source/reference-library closure and pass
902cachechecks, without historical custom objects? This is a prerequisite for
complete-column conditioning data, not a norm/root/physical-response study.

One fresh build in research/raw/native-cross-build-v4-001, phase cross-v4.
Exact sources:8bb29f4acdf37aa4eaeaed347ed38509f2de4b89, CI46337970638 must be
completedSUCCESS before staging. Local997tests207.645s/690compile/moment/diffPASS.
Staged manifest publishes all source/tool/library/input identities and sourceCI.
Expected19fresh source compiles, exact makeplan/console/object/link closure,
reference BLAS/LAPACK, no Accelerate/fastmath/FMA/legacy objects,902cachechecks.
Runtime material/conditioning/physical qualification remain false.

Prospective ceiling: existing36500s, audited new native35992.47109883139s;
headroom507.5289011686109s. Reserve the whole60s guard; worst new total
36052.47109883139s. Prior v2build14.373353249859065s/131792896B individual peak
is a planning observation, not a guaranteed v4time/peak.3GiBgroup cap, bounded
fresh root/files/console/disk reserve,120continuous normal-pressure seconds,
single-thread environment and scoped caffeinate. No automatic retry. Any failed
terminal guard charged in full. Quiet wait/staging/persisted analyses/model/tests
additional and not represented as native CPU or energy. No cap increase.

Publish admission/manifest before launching. Record the exact live guard/watcher
ownership after launch; follow that handle to terminal state, not restart on a
poll timeout. After terminalPASS independently check receipt/watch, every output
identity, source/parent closure, exact plan/console/19objects/902checks, arm64 and
no Accelerate. Recheck pinned files before publishing an accepted result. Full
material owner/readback and prospective full-sweep cost/value remain next.
Brave/Docker/OrbStack/unrelated processes remain untouched. Full scientific goal
incomplete, including full q0/K/eta, functional/current/reference/4K/grids/1% and
rights-cleared cold-start reproduction.

Staging complete:3184pins;7.005286625120789s/31408128B preflight (final pin
serialization/publication additional). SourceCI verified completedSUCCESS at
staging. Root manifest and public manifest byte-identical; command ['/opt/homebrew/opt/python@3.13/bin/python3.13', '/Users/noahs/Developer/sc-dft-exp/research/temperature_cross_projection_build_v4.py'].
No guard/watcher started yet. Exact recipes below. Actual local fullgate is997tests207.645s as stated above.

## Staging recipe

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_cross_projection_build_v4 import stage
from inverse_material_run import check_pins,identity
source,run_id,full_wall=sys.argv[1:]
ci=json.loads(subprocess.check_output(['gh','run','view',run_id,'--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R.parent,text=True).strip()==source
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
began=time.perf_counter();root=R/'raw/native-cross-build-v4-001'
m=stage(R/'temperature_inverse001_manifest.json',R/'temperature_inverse001_result.json',root)
for name in ('test_temperature_cross_projection_build_v4.py','test_cross_projection_native_pass_v4.py','NATIVE_JOINT_PRODUCER_V4.md','native_joint_prebuild_receipt_audit001.json'):
 m['files'].append(identity(R/name))
cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
m.update(source_commit=source,source_ci=ci,staging_preflight=cost,new_native_total_before_s=35992.47109883139,admitted_native_cap_s=36500,source_gate=dict(full_tests=997,full_wall_s=float(full_wall),focused_tests=6,focused_wall_s=.092,python_compile_files=690,moment_replay_exit=0,separate_typecheck='not configured'))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n'
(root/'run-manifest.json').write_text(payload);(R/'cross_projection_build_v4_001_manifest.json').write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),staging_preflight=cost)))
```

Invocation: source8bb29f4acdf37aa4eaeaed347ed38509f2de4b89, run46337970638,
full_wall207.645. The independent post-guard recipe is reviewable before launch:

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_cross_projection_build_v4 import parent,plan_check,sources,MAKEFILES
from inverse_material_run import identity,check_pins,require
from fetch_public_response_inputs import digest
from compact_tile_material import accepted
began=time.perf_counter();mp=R/'cross_projection_build_v4_001_manifest.json';rp=R/'cross_projection_build_v4_001_result.json'
assert not rp.exists();m=json.loads(mp.read_text());root=Path(m['cwd']);receipt=json.loads((root/'results/build/receipt.json').read_text())
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==60 and 0<receipt['wall_s']<60
assert max(receipt[k] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))<=m['group_rss_cap_bytes']
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
assert mp.read_bytes()==(root/'run-manifest.json').read_bytes()
pins=check_pins(m);qe,closure=parent(m['inverse_manifest'],m['inverse_result'])
assert str(qe)==m['qe_root'] and all(pins.get(k)==v for k,v in closure.items())
require(pins,(R/'temperature_cross_projection_build_v4.py',*(R/name for name in MAKEFILES),*sources('cross-v4').values(),qe/'make.inc'))
rawpath=root/'native-cross-build-result.json';raw=json.loads(rawpath.read_text())
assert raw['terminal_guard_pass'] is False and raw['inputs_unchanged'] and raw['manifest_sha256']==digest(mp) and raw['phase']=='cross-v4'
assert raw['fresh_compile_count']==19 and raw['build_plan_matches_console'] and raw['cache_checks']==902 and raw['cache_all_bitwise_equal']
assert raw['historical_custom_objects_used'] is False and raw['material_runtime_qualified'] is False and raw['full_space_conditioning_verified'] is False
assert plan_check((root/'build-plan.txt').read_text(),pins,'cross-v4',qe)==19
assert {p.name for p in root.glob('*.o')}==set(sources('cross-v4'))
for name,item in raw['outputs'].items():assert identity(root/name)==item
exe=root/'temperature-cross-projection.x';architecture=subprocess.check_output(['/usr/bin/file',str(exe)],text=True);libraries=subprocess.check_output(['/usr/bin/otool','-L',str(exe)],text=True)
assert 'Mach-O 64-bit executable arm64' in architecture and 'Accelerate' not in libraries
console=(root/'results/build/console.log').read_text()
assert console.startswith((root/'build-plan.txt').read_text())
assert json.loads(console.splitlines()[-1])==raw
check_pins(m);cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True)
r=dict(raw,terminal_guard_pass=True,receipt=receipt,readback_sha256=digest(rawpath),source_ci=m['source_ci'],source_gate=m['source_gate'],
 independent_persisted_recheck=True,post_guard_recheck_cost=cost,architecture=architecture,dynamic_libraries=libraries,
 guarded_native_total_before_s=m['new_native_total_before_s'],guarded_native_total_after_s=m['new_native_total_before_s']+receipt['wall_s'],guarded_native_cap_s=m['admitted_native_cap_s'])
assert r['guarded_native_total_after_s']<r['guarded_native_cap_s']
rp.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,allpins=accepted(mp,rp,'build','native-cross-build-result.json')
print(json.dumps(dict(pins=len(allpins),receipt=receipt,post_guard=cost,native_total_s=r['guarded_native_total_after_s'],fresh_compile_count=19,cache_checks=902,architecture=architecture,libraries=libraries),indent=2))
```
