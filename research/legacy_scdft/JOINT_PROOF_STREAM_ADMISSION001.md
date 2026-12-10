# Complete stored-kernel column proof001 — prospective admission

Accepted native parent6305a62 supplies all134807 columns at2K (66867 LEFT,
67940 RIGHT,rank58). This run reuses saved summaries and makes zero new kernel
calls. Compute signed two-block BA/E interval bounds in tiles≤256, then complete
Frobenius q0 and nonlinear K bounds. A finite bound may be too loose to establish
contraction. Kernel-construction error, qualified eta, equilibrium root, physical
current/functional, other temperatures, continuum accuracy and public cold start
remain open. This run does not adopt a physical response.

Numerical sources match successful7c2996b CI46362091409:1025 tests passed,
704 Python files compiled, moment replay passed; separate typecheck not configured.
3739 identities pin exact inputs, Python, strict interval executable and sources.
Public/root manifests are identical. Staging session21959 exited0:69.95s outer,
64.64918775018305s internal,64208896B peak RSS (~61.23MiB); additional overhead,
not guarded ledger time. Exact executed recipe follows below.

New guarded total36995.898738414515s/cap41000 under decision320f833;
3000s reserved, remaining after nominal maximum1004.101261585485s.
Historical11357.646588291973s separately; combined worst51353.54532670649s
remains under16h. Entire terminal guard is charged FIRST even on failure.
No automatic retry, extension, extra sweep or extra proof run.

Publish admission and manifest, verify public bytes and fresh root before launch.
One owned watcher,120 continuous normal-pressure seconds,20minute quiet ceiling;
3GiB group/individual RSS/workspace,1.5GiB disk reserve,16MiB console, one-thread
BLAS/OpenMP, scoped caffeinate. Leave Brave/Docker/OrbStack and unrelated work alone.
Follow the exact session/PID until terminal; timeout is not restart permission.
No pinned/source edits during execution. Preserve partial data on failure.

```sh
/usr/bin/caffeinate -dims /opt/homebrew/opt/python@3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/macos_native_guard_v2.py proof 3000 /Users/noahs/Developer/sc-dft-exp/research/raw/joint-proof-stream-001 /opt/homebrew/Cellar/python@3.13/3.13.12_1/Frameworks/Python.framework/Versions/3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/joint_proof_stream.py /Users/noahs/Developer/sc-dft-exp/research/raw/joint-proof-stream-001/run-manifest.json
```

After terminal accounting, qualified joint_proof_stream.analyze must validate
context/receipt/watch/console, all ordered tiles, all134807 persisted column
bounds and exact aggregate equality. Archive its raw saved readback with
terminal_guard_pass=false; independently rerun the saved analysis and compare
core fields/output identities before public terminal_guard_pass=true and sourceCI.
No new kernels in either analysis; report their extra time/RSS. Persisted aggregate
consistency is not independent recalculation of every kernel or physical proof.

## Exact executed staging recipe

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
import joint_proof_stream as owner
from inverse_material_run import identity,check_pins
source='7c2996bf19d8034f9232c880a00405900d127394';ci=json.loads(subprocess.check_output(['gh','run','view','46362091409','--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in owner.SOURCES:assert subprocess.check_output(['git','show',source+':research/'+name])==(R/name).read_bytes()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main']).decode().split()[0]==subprocess.check_output(['git','rev-parse','6305a62']).decode().strip()
account=json.loads((R/'native_joint_full001_terminal_accounting.json').read_text());old=json.loads((R/'native_joint_full001_budget_audit.json').read_text());historical={x['receipt']['path'] for x in old['records']['historical']}
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==335
before=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert before==account['new_guarded_after_s']==36995.898738414515 and before+3000<=41000
parents=[R/name for name in ('native_joint_full001_manifest.json','native_joint_full001_result.json','temperature_block_resolvent001_manifest.json','temperature_block_resolvent001_result.json','original_u_gram002_manifest.json','original_u_gram002_result.json','all_rounding_N001_result.json','occupation_derivative_input001_result.json','occupation_curvature_input001_result.json','interval_transport_defect_pilot001_validation.json')]
began=time.perf_counter();root=R/'raw/joint-proof-stream-001';m=owner.stage(*parents,root,native_total_before_s=before,native_cap_s=41000)
recipe=root/'staging-recipe.py';recipe.write_bytes(Path(__file__).read_bytes())
extra=[R/'NATIVE_JOINT_FULL_VALUE_DECISION001.md',R/'native_joint_full001_terminal_accounting.json',R/'native_joint_full001_validation.json',R/'coarse_factor_material002_result.json',R/'coarse_factor_material002_validation.json',recipe]
owner.merge({item['path']:item for item in m['files']},{str(p):identity(p) for p in extra})
existing={item['path'] for item in m['files']};m['files'].extend(identity(p) for p in extra if str(p) not in existing)
m.update(source_commit=source,source_ci=ci,source_gate=dict(full_tests=1025,full_wall_s=249.817,python_compile_files=704,moment_replay_exit=0,separate_typecheck='not configured'),budget_decision_commit='320f833',accepted_native_publication_commit='6305a62',historical_guarded_s=11357.646588291973,staging_preflight=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n';(root/'run-manifest.json').write_text(payload)
out=R/'joint_proof_stream001_manifest.json';assert not out.exists();out.write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),source_ci=ci,staging_preflight=m['staging_preflight'],command=m['command'],before_s=before,cap_s=41000,proof_seconds=3000),indent=2))

```
