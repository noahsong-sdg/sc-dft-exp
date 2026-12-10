# Fixed-support anisotropic2K response: result001

## Verified result

A temperature-bound2K rank58 gap that passes the complete native residual
criteria now contracts against the unchanged native response moment cache,
without interpolation or modifying the gap. Accepted ancestry is recertified;
conditioned solution error and physical current interpretation remain open.
This is a fixed-support numerical diagnostic, not a material penetration depth.

| Code-unit quantity | Grid1 | Grid2 |
|---|---:|---:|
| Raw second-moment response plus native single-state branch |0.008147144891834011|0.008145565267962675|
| Averaged second-moment response plus native single-state branch |0.008147144891834171|0.008145565267960491|
| Averaged mean-velocity-squared closure plus single-state branch |-9.373746961749175e-08|-9.349226096356117e-08|
| Averaging bound / combined raw response |2.457796200790529e-10|2.1408850611864152e-10|
| Retained resolved states |54579|55652|
| Separate native single-state states |12288|12288|

Signed grid difference divided by their mean0.00019390560021550945
(0.019390560021550945%). Two correlated estimates from one fixed cache are not
an independent continuum bound. No averaging or extrapolation accepted. The
reported averaging bound is a triangle bound on computed coefficients, with
measured replay errors and64eps allowance, NOT a formal interval certificate
for transcendental evaluation or total response error.

The negative mean-velocity closure differs qualitatively from the positive
second-moment result. Replacing a velocity second moment by the square of its
cell mean is therefore unsuitable for reproducing this fixed-cache diagnostic.
The existing second-moment/curvature contraction preserves the native geometry,
signed quadrature and branch structure; no fitted mass/normalization introduced.
This does not bound physical vertices/geometric/interband terms or the native
small-Q selector caveat documented for this historical diagnostic cache.

## Root cause, mapping and independent checks

Old readers required an8.05K-era reduced-result format. Passing2K through it
would lose the temperature/operator context. New reader93ff59a takes the
compact state and its own beta78943.75620101669, matching all134807active
xi/dk exactly to the native assignment. Independent full2K residual/candidate/
oracle replay also compares539228gap/xi/dk/Z entries with the compact state.
No gap interpolation or8.05K Z/operator certificate is imported.

The adapter is the smallest change: old readers/pinned sources stay unchanged;
v3 preserves cache controls, all moment-orbit replay, closed retained support,
resolved-state labels/weights, finite arithmetic and separate single-state branch.
Its focused regression and file/cache tests cover stale persisted state,
changed temperature metadata/energy/weight, padding and receipt/input rejection.
Full945localtests PASS169.567s;667compile/moment/diffPASS; no separate typecheck.
Exact-source CI46326431439 SUCCESS, offline/native fixtures plus moment replay.

First read-only preflight stopped on an evolved derived-series report, before
launch. Gitbb3cf52 original bytes match the recorded hash;6f96589 extended it
to rank38. Original recovered report is archived immutably in the fresh root.
Every runtime cache hash and original receipt matched unchanged. No acceptance
of a changed runtime payload, rewriting historical hashes or hidden fallback.

Admission45deaf3 was public before guard launch; ownership1a3c1bb was public
while waiting.3670merged identities verified at staging, prelaunch and terminal
acceptance; manifest=rootcopy, exactcommand/cwd/guard/source, completedwatcher,
JSON finite/schema/count/beta checks PASS. All native constant-gap controls
replayed; max discrepancy3.5214886562329184e-16 code units. Resolved counts,
separate branch, averaging bounds and emitted hashes all verified.
Machine resultcompact_response_2k001_result.json distinguishes the ORIGINAL
cache terminal_receipt from this replay's replay_receipt. Original raw stdout
and receipt remain immutable inraw/compact-response-2k-001/results/response/.

## Actual cost and ledger

GuardPASS0.9128098329529166s, individual peak169951232B (~162.078MiB).
Sampledgroup2555904B misses the short child's peak and is NOT its simultaneous
maximum; do not add overlapping RSS figures. Forecast<20s/<256MiB met.
No new native kernel evaluations; whole replay guard conservatively charged.
Successful secondpreflight13.626842957921326s/86786048B (~82.77MiB) additional;
postguard validation3.3434329996816814s/31326208B (~29.88MiB) additional.
Initial failedpreflight, staging/hashing, source/tests,120normal wait, result
serialization/publication are additional and not completely timed. No total
energy/whole-response cost, equivalent-workload speedup or memory-saving claim.

Native35965.964857998624 ->35966.87766783158s/cap36500;
headroom533.122332168422s. Historical11357.646588s separate;
combined47324.52425583158s. Launcher87584 exited0, guard55949/caffeinate55950
gone, watchercompleted. No owned study/watcher remains. Brave/Docker/OrbStack
and unrelated processes untouched. No budget increase or retry.

## Remaining scientific requirements

No accepted stiffness in physical units or normalized temperature curve yet.
Conditioned equilibrium/true derivative/kernel error, current functional and
mass/vertex/interband assumptions, response/electronic/energy-grid convergence,
4K state and matched isotropic/reference comparison remain required. Raw-input
rights/basis ancestry still prevent claiming public cold-start reproduction.
Do not interpret the small two-grid spread or tiny averaging bound as the1%
whole-response uncertainty. The actual scientific goal remains incomplete.

Next use this actual response scale to prioritize observable-error transport
and4K/grid cost-value decisions rather than more residual-only benchmarks.
No further material allocation is admitted by this result.

## Exact workflow recipes

Run from repository root with Python3.13 without -O. Recorded roots/outputs must
be fresh; sourceCI gate and prospective publication precede the guard. Local raw
parents required; public cold-start limitations above apply. Below are the exact
read-only preflight (with explicit archived derived-report recovery), staging
and terminal acceptance scripts. Guard command is specified by the manifest;
it uses macos_native_guard_v2.py response60 on the staged root, under scoped
caffeinate -i. Never restart the recorded completed root.

### Preflight

```python
import hashlib,json,resource,subprocess,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from temperature_inverse_inputs import load
from inverse_material_run import check_pins,identity
from block_factor_readback import vector
start=time.perf_counter()
data=load(R/'temperature_occupation_validation002_manifest.json',R/'temperature_occupation_validation002_result.json')
pm,pr,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
def merge(other):
 for key,value in other.items():
  if key in pins and pins[key]!=value:raise ValueError('Conflicting response parent identities')
  pins[key]=value
merge(data['pins']);assert data['counts'][:2]==pm['counts'] and data['rank']==pm['rank'] and data['beta']==pm['beta']
assert Path(pm['statepath']).with_name('compact-state.meta').read_text().splitlines()[3]==data['operator_sha256']
left,right=pm['counts'];n=left+right;maximum=data['counts'][2]
s=vector(Path(pm['statepath']),5*n)
for field,offset in (('gap',0),('xi',n),('dk',2*n),('z',3*n)):
 expected=list(data[field][:left])+list(data[field][maximum:maximum+right])
 assert expected==list(s[offset:offset+n]),field
cachemp=R/'response_moment_cache_manifest.json';cm=json.loads(cachemp.read_text());merge(check_pins(cm))
cache_result=R/'response_moment_cache_result.json';cr=json.loads(cache_result.read_text())
series=R/'anisotropic_candidate_response_series.json'
original_series=subprocess.check_output(['git','show','bb3cf52:research/anisotropic_candidate_response_series.json'],cwd=R.parent)
assert hashlib.sha256(original_series).hexdigest()==cr['sha256'][str(series)]
assert subprocess.check_output(['git','show','6f96589:research/anisotropic_candidate_response_series.json'],cwd=R.parent)==series.read_bytes()
for key,digest in cr['sha256'].items():
 if key==str(series):continue  # Derived report versioned later; never a runtime cache input.
 item=identity(Path(key));assert item['sha256']==digest;pins[key]=item
archive=Path('/tmp/sc-dft-original-cache-response-series001.json');assert not archive.exists();archive.write_bytes(original_series)
item=identity(archive);pins[str(archive)]=item
root=R/'raw/response-moment-cache-001';receipt=root/'results/moment/receipt.json'
assert json.loads(receipt.read_text())==cr['terminal_receipt']
assert cr['terminal_receipt']['status']=='PASS' and cr['terminal_receipt']['exit']==0
for p in (cachemp,cache_result,receipt,root/'results/moment/console.log',Path(pm['statepath']).with_name('compact-state.meta'),R/'raw/fresh-gap-init-001/native-init.meta',R/'raw/fresh-gap-init-001/native-init.bin'):
 item=identity(p)
 if str(p) in pins:assert pins[str(p)]==item
 pins[str(p)]=item
for p in R.glob('*.py'):
 item=identity(p)
 if str(p) in pins:assert pins[str(p)]==item
 pins[str(p)]=item
for p in (Path(sys.executable),R/'COMPACT_RESPONSE_REPLAY001.md'):
 item=identity(p);pins[str(p)]=item
check_pins(dict(files=list(pins.values())))
r=dict(files=list(pins.values()),statepath=pm['statepath'],cache=str(root),prepare=str(R/'raw/fresh-gap-init-001'),cache_manifest=str(cachemp),
       historical_derived_report=dict(original_git_commit='bb3cf52',later_git_commit='6f96589',original_sha256=hashlib.sha256(original_series).hexdigest(),archive=identity(archive),runtime_input=False),
       counts=pm['counts'],rank=pm['rank'],beta=data['beta'],temperature_kelvin=2,
       matched_gap_xi_dk_z_values=4*n,full_residual_verified=data['residual_readback']['full_native_residual_verified'],
       preflight_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
Path('/tmp/sc-dft-compact-response-preflight001.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:v for k,v in r.items() if k!='files'},indent=2));print('pins',len(pins))
```

### Staging

```python
import json,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity,check_pins
source='93ff59a92f8ee3475557e92dfc13c549f7308e1e'
ci=json.loads(subprocess.check_output(['gh','run','view','46326431439','--json','headSha,status,conclusion,url'],cwd=R.parent,text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R.parent,text=True).strip()==source
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R.parent,text=True)
p=json.loads(Path('/tmp/sc-dft-compact-response-preflight001.json').read_text());check_pins(p)
root=R/'raw/compact-response-2k-001';assert not root.exists();root.mkdir()
archive=Path(p['historical_derived_report']['archive']['path']);saved=root/'original-cache-response-series.json';saved.write_bytes(archive.read_bytes())
p['files']=[item for item in p['files'] if item['path']!=str(archive)]+[identity(saved)]
p['historical_derived_report']['archive']=identity(saved)
command=[sys.executable,str(R/'anisotropic_moment_analysis_v3.py'),p['cache'],p['statepath'],p['prepare'],p['cache_manifest'],'--receipt-label','moment']
p.update(cwd=str(root),command=command,source_commit=source,source_ci=ci,
 guard_seconds=60,group_rss_cap_bytes=3221225472,launch_normal_seconds=120,
 guard_source_sha256=identity(R/'macos_native_guard_v2.py')['sha256'],
 new_native_total_before_s=35965.964857998624,admitted_native_cap_s=36500,
 source_gate=dict(full_tests=945,full_wall_s=169.567,python_compile_files=667,moment_replay_exit=0,separate_typecheck='not configured'),
 question='Fixed-support anisotropic2K response and grid/mean-moment/averaging sensitivity; not physical penetration depth',
 forecast=dict(wall_seconds_upper=20,process_peak_rss_bytes_upper=268435456),
 full_space_conditioning_verified=False,physical_response_verified=False)
assert p['new_native_total_before_s']+p['guard_seconds']<=p['admitted_native_cap_s'];check_pins(p)
payload=json.dumps(p,indent=2,allow_nan=False)+'\n';(root/'run-manifest.json').write_text(payload);(R/'compact_response_2k001_manifest.json').write_text(payload)
print(json.dumps(dict(root=str(root),pins=len(p['files']),source_ci=ci,preflight=p['preflight_cost']),indent=2))
```

### Acceptance

```python
import json,math,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
start=time.perf_counter();mp=R/'compact_response_2k001_manifest.json';rp=R/'compact_response_2k001_result.json';assert not rp.exists()
m=json.loads(mp.read_text());root=Path(m['cwd']);assert mp.read_bytes()==(root/'run-manifest.json').read_bytes()
receiptpath=root/'results/response/receipt.json';receipt=json.loads(receiptpath.read_text())
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==m['command'] and receipt['cwd']==str(root)
assert receipt['guard_source_sha256']==m['guard_source_sha256'] and receipt['continuous_deadline_s']==60
assert 0<receipt['wall_s']<60
assert receipt['max_individual_descendant_rss_bytes']<=m['group_rss_cap_bytes'] and receipt['sampled_peak_group_rss_bytes']<=m['group_rss_cap_bytes']
watch=root/'campaign_launch_watch.json';assert json.loads(watch.read_text())['phase']=='completed'
pins=check_pins(m);console=root/'results/response/console.log'
def reject(value):raise ValueError('Nonfinite JSON constant: '+value)
r=json.loads(console.read_text(),parse_constant=reject)
assert r['beta']==m['beta'] and r['compact_state_readback']['matched_active_states']==sum(m['counts'])
assert r['compact_state_readback']['counts']==[*m['counts'],max(m['counts'])] and r['compact_state_readback']['rank']==m['rank']
assert r['compact_state_readback']['accepted_provenance_required'] is True
assert r['conditioned_gap_error_bounded'] is False and r['physical_response_verified'] is False and r['gap_modified'] is False
assert r['bound_is_formal_interval_certificate'] is False
assert len(r['grids'])==2 and r['omitted_native_states']==[12288,12288]
assert [row['retained_resolved_states'] for row in r['grids']]==[54579,55652]
assert r['cached_constant_control_max_absolute_error']<=1e-12
cache_receipt=json.loads((Path(m['cache'])/'results/moment/receipt.json').read_text());assert r['terminal_receipt']==cache_receipt
for path,sha in r['sha256'].items():assert digest(Path(path))==sha
for row in r['grids']:
 assert all(v is None or not isinstance(v,float) or math.isfinite(v) for v in row.values())
 assert abs(row['averaging_difference'])<=row['averaging_absolute_bound']
 assert row['combined_raw_second']==row['raw_second']+row['unchanged_single_state_branch_response']
a,b=[row['combined_raw_second'] for row in r['grids']]
spread=(a-b)/((a+b)/2)
total=m['new_native_total_before_s']+receipt['wall_s'];assert total<m['admitted_native_cap_s']
r.update(replay_terminal_guard_pass=True,replay_receipt=receipt,replay_source_ci=m['source_ci'],replay_source_gate=m['source_gate'],
 independent_persisted_recheck=True,checked_input_identities=len(pins),manifest_sha256=digest(mp),
 replay_stdout=identity(console),replay_receipt_identity=identity(receiptpath),replay_watch_identity=identity(watch),
 signed_grid_difference_over_mean=spread,guarded_native_total_before_s=m['new_native_total_before_s'],guarded_native_total_after_s=total,
 guarded_native_cap_s=m['admitted_native_cap_s'],new_native_kernel_calls=0,
 post_guard_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
 post_guard_cost_scope='Includes input and emitted-hash verification; ends before result serialization/publication')
rp.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
assert json.loads(rp.read_text())==r
print(json.dumps(dict(receipt=receipt,grids=r['grids'],gridspread=spread,constant_error=r['cached_constant_control_max_absolute_error'],total=total,post_guard=r['post_guard_cost'],pins=len(pins)),indent=2))
```

