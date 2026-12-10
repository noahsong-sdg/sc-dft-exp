# Joint projected pilot001 — prospective admission

Exact numerical source c00737dfb2838f40bd701c6d65dfb164f6fe4bea passed public CI46375400696:1037 tests in262.402s and moment replay. Local full1036 tests plus final6 focused controls,708 Python compilation, moment/diff passed; separate typecheck not configured. No source edits since qualification.

Fresh staging finished successfully:71.92s outer,67.44495670776814s internal,73842688B peak RSS (~70.42MiB). The3758 pinned identities bind Python, source, strict interval executable and accepted parents. Public/root manifests match. Staging is additional overhead outside guarded ledger.

ONE180s pilot, first256 saved inputs per side,32 projected rows,512 columns and64 independent exact entry controls. Zero new kernel calls. Preserve full cross-output covariance for selected columns. This is a partial coverage/time/memory/interval-width experiment; it cannot certify the complete operator norm or physical response.

Ledger rechecked against336 terminal receipts: new38824.70178312296s/cap41000, historical11357.646588291973s. Worst new39004.70178312296s leaves1995.2982168770395s; combined50362.34837141493s remains below16h. Entire actual terminal guard is charged FIRST, including failure. No automatic retry, extension, full pass or cap increase.

Publish and verify exact public admission/manifest bytes before launch. One owned guard/watcher,120 continuous normal-pressure seconds,20minute quiet ceiling,3GiB group/individual/workspace limit,1.5GiB disk reserve,16MiB console and bounded files. Single-thread BLAS/OpenMP and scoped caffeinate. Leave Brave/Docker/OrbStack and unrelated processes untouched. Follow the exact live session until terminal; timeout never permits restart. No pinned/source edits during execution.

```sh
/usr/bin/caffeinate -dims /opt/homebrew/opt/python@3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/macos_native_guard_v2.py pilot 180 /Users/noahs/Developer/sc-dft-exp/research/raw/joint-projected-pilot-001 /opt/homebrew/Cellar/python@3.13/3.13.12_1/Frameworks/Python.framework/Versions/3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/joint_projected_pilot.py /Users/noahs/Developer/sc-dft-exp/research/raw/joint-projected-pilot-001/run-manifest.json
```

After terminal charge, qualified analyze must check receipt/watch/context/console, all512 saved column records, recompute selected covariance and64 exact controls. Save raw readback with terminal_guard_pass=false, then separately rerun and compare persisted fields/identities before public acceptance. Record both extra analysis costs. Neither analysis makes new kernel calls. Kernel construction, eta/root, physical current/functional, other temperatures,1% uncertainty and public cold start remain open.

## Exact executed staging recipe

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
import joint_projected_pilot as owner
from inverse_material_run import identity,check_pins
began=time.perf_counter();source='c00737dfb2838f40bd701c6d65dfb164f6fe4bea'
ci=json.loads(subprocess.check_output(['gh','run','view','46375400696','--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name])==(R/name).read_bytes()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]==source
name='JOINT_PROJECTED_PILOT_VALUE_DECISION001.md'
assert subprocess.check_output(['gh','api',f'repos/noahsong-sdg/sc-dft-exp/contents/research/{name}?ref={source}','-H','Accept: application/vnd.github.raw+json'])==(R/name).read_bytes()
audit=json.loads((R/'joint_projected_pilot001_budget_audit.json').read_text());paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
recorded={row['receipt']['path']:row for group in audit['records'].values() for row in group}
assert len(paths)==audit['all_terminal_receipt_count']==336 and set(map(str,paths))==set(recorded)
for path,row in recorded.items():
 assert identity(Path(path))==row['receipt']
 receipt=json.loads(Path(path).read_text());assert receipt['wall_s']==row['wall_s'] and receipt['status']==row['status']
new=math.fsum(row['wall_s'] for row in audit['records']['new_campaign']);historical=math.fsum(row['wall_s'] for row in audit['records']['historical'])
assert new==38824.70178312296 and historical==11357.646588291973 and new+180<=41000 and new+historical+180<=57600
root=R/'raw/joint-projected-pilot-001'
m=owner.stage(R/'joint_proof_stream001_manifest.json',R/'joint_proof_stream001_result.json',R/'projected_gram_selection001_result.json',root,native_total_before_s=new,native_cap_s=41000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extras=[R/name,R/'joint_projected_pilot001_budget_audit.json',R/'joint_projected_pilot001_local_checks.json',R/'joint_projected_tile001_source_qualification.json',root/'staging-recipe.py']
pins={x['path']:x for x in m['files']};owner.proof.merge(pins,{str(p):identity(p) for p in extras});m['files']=list(pins.values())
m.update(source_commit=source,source_ci=ci,source_gate=dict(full_tests=1036,full_wall_s=230.285,final_focused_tests=6,final_focused_wall_s=.800,rank_two_test_added_after_full_gate=True,python_compile_files=708,moment_replay_exit=0,separate_typecheck='not configured'),budget_value_decision_commit=source,historical_guarded_s=historical,staging_preflight=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n';(root/'run-manifest.json').write_text(payload)
public=R/'joint_projected_pilot001_manifest.json';assert not public.exists();public.write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),source_ci=ci,staging_preflight=m['staging_preflight'],command=m['command'],before_s=new,cap_s=41000,guard_s=180),indent=2))

```
