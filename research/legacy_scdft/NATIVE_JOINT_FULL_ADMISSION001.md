# Complete2K native summaries001 — staged prospective launch admission

Budget/value decision320f833 was public before staging; staged session14835 is
terminal0. Fresh raw/native-joint-full-001 and native_joint_full001_manifest.json
are byte-identical to the root manifest,3675 pinned identities. Owner/readback/
guard bytes match successful7c2996b CI46362091409; accepted fresh v4 build retains
its original source/build CI. The accepted source closure and numerical outputs
are unchanged; no pending metadata-publication CI is used as numerical evidence.

One complete v4 sweep ONLY: counts66867LEFT/67940RIGHT/rank58/2K, immutable matched
state/C/U/Q/weights and parent executable. Generate complete H/G/rawP, unweighted
squares/maxima and retained kernel controls. Driver stopat=66867, no resume or
reuse of partial output as completed data. No inverse/norm/physical adoption.

Existing new total36004.44660149794s; prospective cap41000 per publicdecision;
reserve1500s native, conditional3000s proof later. Historical11357.646588291973s
separate, all receipt totals audited. Entire terminal native guard is charged
before readback or proof admission, including failure/cleanup. No automatic
retry, extension, second kernel sweep or proof launch from failed/partial data.
Staging outer65.10s/70287360B (~67.03MiB), internalpreflight59.795273333s,
additional to guarded ledger. Exact recipe and staging output identities in
native_joint_full001_staging.json. Staging is not runtime qualification.

## Launch and ownership

Publish this admission AND manifest before launch; verify exact public bytes and
no prior watcher/receipt at the root. Invoke the existing guard, one owned quiet
watcher/command, scoped caffeinate, one-thread BLAS/OpenMP. Guard observes120
continuous normal-pressure seconds before launch;20minute quiet-wait ceiling.
Normal-pressure launch/final checks and pressure monitoring,3GiB RSS/workspace,
1.5GiB free disk,16MiB log and bounded files stay unchanged. Brave/Docker/OrbStack
and unrelated running work remain untouched. Track the exact session and
watcher/guard PID. A poll timeout is not permission to restart.

```sh
/usr/bin/caffeinate -dims /opt/homebrew/opt/python@3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/macos_native_guard_v2.py material 1500 /Users/noahs/Developer/sc-dft-exp/research/raw/native-joint-full-001 /Users/noahs/Developer/sc-dft-exp/research/raw/native-joint-full-001/cross-native.x -in /Users/noahs/Developer/sc-dft-exp/research/raw/native-joint-full-001/native.in
```

Stop at the continuous deadline or owned resource/pressure boundary. Preserve
partial data/receipt and do not restart. Follow progress/retained control evidence
without altering the running input context. No source or pinned-file edits during
execution. The guard owns cleanup of its child group; only the scoped caffeinate
belongs to this task. Waiting and watcher verification costs remain additional.

## Terminal accounting and acceptance

First archive and charge the terminal receipt (even FAIL) against41000; retain
console/watch/guard identities. A PASS is only an execution result. Use qualified
temperature_native_joint_full.analyze for complete parent/context/control/console/
coverage/finite-output checks, full weights, frozen64LEFT references, retained
LEFT planes and3 completeRIGHTkernel controls. Independent coefficient/square
checks are diagnostics from saved kernels, not outward norm certificates.

Persist native-joint-full-readback.json with terminal_guard_pass=false; separately
verify the persisted readback and output identities, rerun the qualified owner
analysis against saved outputs for independent persisted recheck, and publish
native_joint_full001_result.json with terminal_guard_pass=true, sourceCI,
readbackSHA, receipt and independent_persisted_recheck=true ONLY if both match.
All saved analyses are timed additional overhead and no new kernels. Failure
keeps full scientific acceptance false and does not trigger a sweep retry.

Only that accepted complete parent can stage a separate fresh proof. Before any
proof: reconcile actual receipt ledger, retain the3000s whole-guard reservation,
verify exact proof-source CI and publish its new manifest/admission. Complete
Frobenius may be too loose for contraction; eta/physical-current/functional/
reference/other temperatures/grids/1%/rights-cleared cold start remain open.
Full scientific goal is not achieved by completing this experiment.

## Exact executed staging recipe

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
import temperature_native_joint_full as owner
import joint_proof_stream as proof
from inverse_material_run import check_pins,identity
source='7c2996bf19d8034f9232c880a00405900d127394';ci=json.loads(subprocess.check_output(['gh','run','view','46362091409','--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in set(owner.SOURCES+proof.SOURCES):assert subprocess.check_output(['git','show',source+':research/'+name])==(R/name).read_bytes()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main']).decode().split()[0]==subprocess.check_output(['git','rev-parse','320f833']).decode().strip()
audit=json.loads((R/'native_joint_full001_budget_audit.json').read_text());paths=sorted((R/'raw').glob('*/results/*/receipt.json'))
assert len(paths)==334 and math.fsum(json.loads(p.read_text())['wall_s'] for p in paths)==audit['combined_s']
for group in audit['records'].values():
 for row in group:assert identity(Path(row['receipt']['path']))==row['receipt']
began=time.perf_counter();root=R/'raw/native-joint-full-001'
m=owner.stage(R/'cross_projection_build_v4_001_manifest.json',R/'cross_projection_build_v4_001_result.json',R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json',R/'joint_projection001_manifest.json',R/'joint_projection001_result.json',root,native_total_before_s=36004.44660149794,native_cap_s=41000)
(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes())
extras=[R/'NATIVE_JOINT_FULL_VALUE_DECISION001.md',R/'native_joint_full001_budget_audit.json',R/'coarse_factor_material002_result.json',R/'coarse_factor_material002_validation.json',root/'staging-recipe.py']
m['files'].extend(identity(p) for p in extras)
m.update(source_commit=source,source_ci=ci,source_gate=dict(full_tests=1025,full_wall_s=249.817,python_compile_files=704,moment_replay_exit=0,separate_typecheck='not configured'),budget_decision_commit='320f833',historical_guarded_s=11357.646588291973,conditional_proof_reservation_s=3000,staging_preflight=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True))
check_pins(m);payload=json.dumps(m,indent=2,allow_nan=False)+'\n';(root/'run-manifest.json').write_text(payload)
public=R/'native_joint_full001_manifest.json';assert not public.exists();public.write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),source_ci=ci,staging_preflight=m['staging_preflight'],new_native_before_s=m['new_native_total_before_s'],cap_s=m['admitted_native_cap_s']),indent=2))
```
