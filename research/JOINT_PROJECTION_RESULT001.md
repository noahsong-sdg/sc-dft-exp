# Joint saved collector: accepted result001

## Measured outcome

Exactsource32f1f58903f7f62bfb1ca4f022832e866bab81c0,
[green CI46331665335](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46331665335).
Publicadmission49531eb precededlaunch; ownershipe21c3f8 recorded the sole watcher.
Source contract JOINT_PROJECTION_BENCHMARK001.md and admission specify the case.
Actual first64LEFT inputs/all67940RIGHT outputs, matching2K/rank58 context,
emitted native weights,8ordered repeats each, strict nearest/gradual arithmetic.

| Collected summaries | 8-repeat wall seconds | CPU seconds |
|---|---:|---:|
| Frozen H/G, weighted raw and maxima |1.9196220000000004|1.9111920000000002|
| Joint H/G/QD0*A, column squares, same old summaries |2.885953|2.8821439999999994|

Observed joint/frozen wall ratio1.5033965020196682:50.34%extra collector work
for the additional rank projection and raw column information. This is not a
speedup. Timings include corresponding resets/calls, exclude setup/checks/
copies/writes; they are saved-tile contraction timings, not native full-pass
wall time. Fixed ordering and competing laptop activity were not a controlled
thermal/load experiment. No statistical confidence interval or CPU isolation
claimed. OrbStack/unrelated work was present and left alone.

Whole sole guard PASS25.593430999666452s/90, individualpeak789069824B
(~752.52MiB), sampledgroup818577408B (~780.66MiB). Different metrics are not
additive. Underforecast75s/1.5GiB and3GiB cap. Comparison to an earlier1.09GiB
kernel pilot would be different workloads, not a measured memory optimization.
No new kernel evaluations. Guard includes compile/setup/checks/output, so charge
its WHOLE25.593430999666452s, not the4.8s combined contraction timers.

## Validation and accepted scope

Independent persisted terminal recheck passed;3612merged identities verified.
All H/G/raw/maxima match frozen collector bits; new raw projection matches the
existing independent one-factor path and column squares match scalar recurrences.
Python fsum independently checks18signed original-factor dots each for H/G/p,
ALL134807visited-output column squares and both weighted raw totals. Largest
error/tolerance ratios: H.00011399410078484811, G.00018055090336318124,
p.00013111566242987683, columns.0003922388502662757. Unvisited inputs remainzero;
receipt/manifest/rootcopy/command/guard/watch/output hashes/timing/strictbuild
and arm64/non-Accelerate linkage checked. Separate prepublication SHA comparisons
of joint H/G/amax with ORIGINAL native-v2 pilot H/G/amax all match exactly,
not just the two variants in the new saved driver.

This validates the saved collector contract only. For first64LEFT columns the
opposite block is complete; RIGHT-input columns have only first64LEFT outputs.
No missing-output extrapolation, mathematical kernel/true derivative error,
full-space q0/nonlinearK, conditioned equilibrium, physical response or1%total
uncertainty is certified. StoredD0 defines a fixed preconditioner; trueD must
remain separately enclosed. ExistingoldP must not replace freshP=W0*(QD0*A).

## Resource accounting and continuation

New native35966.87766783158 ->35992.47109883124s/cap36500;507.5289011687564s
remain. Historical11357.646588s separate. Preflight7.82064541708678s/31178752B
and independent terminal validation14.760536167304963s/290832384B additional;
serialization/final accepted-parent replay/publication/quiet gate/source checks
and model use not included in those timings. Energy/model monetary cost unknown.
120continuousnormal-pressure gate passed; watchercompleted and launcher64053
exited0. Guard88411/caffeinate88722 confirmedgone. No owned study/watcher remains;
Brave/Docker/OrbStack and unrelated processes unchanged.

Source gate966tests PASS172.937s,680compile/moment/diffPASS; this result changes
no library source. git diff --check required for publication. No separatetypecheck.
Next use the new complete first64-column p/squares with frozen factors/Gram/
normalization errors to price corrected BnewA columns and nonlinearK. Exact
joint algebra also gives q0 from the same kernel pass, avoiding historicalC
formation shortcuts when using freshP. Qualify interval transport and full
producer control retention before ANY larger native admission. Existing headroom
is not a full-pass allocation; no cap increase, retry or fullsweep admitted.
Current/reference/4K/grids/public-cold-start and full scientific goal remainopen.

## Exact staging and acceptance recipes

Stage once from clean exactsource after CI success. Publication and the source
guard launcher/quiet gate precede execution; see admission/ledger for ownership.

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_joint_projection import stage
from inverse_material_run import identity,check_pins
source='32f1f58903f7f62bfb1ca4f022832e866bab81c0';run_id='46331665335'
ci=json.loads(subprocess.check_output(['gh','run','view',run_id,'--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success',ci
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R.parent,text=True).strip()==source
start=time.perf_counter();root=R/'raw/joint-projection-001'
m=stage(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json',root)
for name in ('test_cross_projection_joint_benchmark.py','test_temperature_joint_projection.py','test_cross_projection_joint.py','JOINT_PROJECTION_BENCHMARK001.md','JOINT_PROJECTION_CORE001.md','JOINT_COLUMN_ALGEBRA001.md'):
 m['files'].append(identity(R/name))
m.update(source_commit=source,source_ci=ci,new_native_total_before_s=35966.87766783158,admitted_native_cap_s=36500,
 source_gate=dict(full_tests=966,full_wall_s=172.937,focused_tests=8,focused_wall_s=3.364,python_compile_files=680,moment_replay_exit=0,separate_typecheck='not configured'),
 staging_preflight=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
 question='Measure added cost and actual-weight arithmetic of joint H/G/QD0*A and column squares on accepted saved64-row kernels before any full-pass decision',
 forecast=dict(whole_guard_wall_s_upper=75,individual_peak_rss_bytes_upper=1610612736,output_bytes_upper=536870912),
 prospective_value='Needed to price joint q0/nonlinear-K qualification without another kernel sweep; no root or physical-response claim',
 full_space_conditioning_verified=False,physical_response_verified=False)
assert m['new_native_total_before_s']+m['guard_seconds']<=m['admitted_native_cap_s'];check_pins(m)
payload=json.dumps(m,indent=2,allow_nan=False)+'\n';(root/'run-manifest.json').write_text(payload);(R/'joint_projection001_manifest.json').write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(m['files']),source_ci=ci,preflight=m['staging_preflight']),indent=2))
```

Post-terminal acceptance, never rerun over an existing public result:

```python
import json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from temperature_joint_projection import replay,readback,OUTPUTS
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from fetch_public_response_inputs import digest
start=time.perf_counter();mp=R/'joint_projection001_manifest.json';rp=R/'joint_projection001_result.json';assert not rp.exists()
m=json.loads(mp.read_text());root=Path(m['cwd']);receiptpath=root/'results/projection/receipt.json';receipt=json.loads(receiptpath.read_text())
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==m['command'] and receipt['cwd']==str(root) and receipt['guard_source_sha256']==m['guard_source_sha256']
assert receipt['continuous_deadline_s']==90 and 0<receipt['wall_s']<90
assert max(receipt[k] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))<=m['group_rss_cap_bytes']
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
replay(mp);measured=readback(m);rawpath=root/'joint-projection-readback.json';raw=json.loads(rawpath.read_text())
assert raw['terminal_guard_pass'] is False and raw['inputs_unchanged'] is True and raw['manifest_sha256']==digest(mp)
assert raw['measured']==measured and raw['native_kernels_evaluated'] is False
assert raw['full_space_norm_measured'] is False and raw['conditioned_gap_error_bounded'] is False and raw['physical_response_verified'] is False
assert measured['independent_column_squares']==134807 and all(measured['projections'][k]['independent_coefficients']==18 for k in ('h','g','p'))
assert set(raw['outputs'])==set(OUTPUTS)
for name,item in raw['outputs'].items():assert identity(root/name)==item
command=json.loads((root/'joint-build-command.json').read_text())
assert command==[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none','-J',str(root),
 *(str(R/name) for name in ('cross_projection_blocked.f90','cross_projection_summary.f90','cross_projection_joint.f90','cross_projection_joint_benchmark.f90')),'-o',str(root/'joint-projection.x')]
libraries=subprocess.check_output(['/usr/bin/otool','-L',str(root/'joint-projection.x')],text=True)
architecture=subprocess.check_output(['/usr/bin/file',str(root/'joint-projection.x')],text=True)
assert 'Accelerate' not in libraries and 'Mach-O 64-bit executable arm64' in architecture
check_pins(m)
cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,excluded_from_guarded_native_total=True)
r=dict(raw,terminal_guard_pass=True,receipt=receipt,readback_sha256=digest(rawpath),source_ci=m['source_ci'],source_gate=m['source_gate'],
 independent_persisted_recheck=True,post_guard_recheck_cost=cost,dynamic_libraries=libraries,architecture=architecture,
 guarded_native_total_before_s=m['new_native_total_before_s'],guarded_native_total_after_s=m['new_native_total_before_s']+receipt['wall_s'],guarded_native_cap_s=m['admitted_native_cap_s'])
assert r['guarded_native_total_after_s']<r['guarded_native_cap_s']
rp.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');_,_,pins=accepted(mp,rp,'projection','joint-projection-readback.json')
print(json.dumps(dict(pins=len(pins),receipt=receipt,post_guard=cost,native_total_s=r['guarded_native_total_after_s'],measured=measured)),flush=True)
```
