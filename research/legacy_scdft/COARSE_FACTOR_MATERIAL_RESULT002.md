# Conservative-factor material pilot002 — accepted saved-data result

Corrected source7c2996bf19d8034f9232c880a00405900d127394 passed publicCI46362091409
before execution; public prospective admission90551ff contains the exact planned
material recipe. Fresh raw/coarse-factor-material-002/session32166terminal0.
The failed001 attempt remains preserved. No new native kernels or full sweep.

## What was measured

Both LEFT/RIGHT chosen C/Q factor ranges and conservative CD0/QD0 formation
bounds were scanned once. These bounds were applied to the existing64LEFT input
columns, with all134807 output states. All signed/combined BA/E intervals overlap
the frozen reports. The coarse RIGHT factor maxima/errors are no smaller than
the prior cached pilot bounds; no actual RIGHT input columns were generated.

| Restricted diagnostic, only64 input coordinates | Upper bound |
|---|---:|
| Corrected-defect Frobenius norm |0.10630655467700138|
| Maximum preconditioned BA column norm |0.06125394940537898|
| Restricted nonlinear bound |1450.7476293550367|

Maximum interval widths relative to frozen scalar reports: H1.0000081676520203,
G1.0, rawP1.0000003629904628, BA0.9576560312981826, E0.9112837377299311.
Relative to the previous accelerated E proof, maximum width is1.102230275719946
(~10.2% wider); E_F upper changes from0.10630653867471297 to0.10630655467700138.
Different arithmetic transports affect the old scalar comparison, so the widths
below1 are not an isolated benefit from conservative factors. The new scan's
widening does not destroy this pilot's bound; that is the limited success.
These are not global q0/K, a root radius or a physical response certificate.

## Cost and memory scopes

| Phase | Wall seconds |
|---|---:|
| Parent/component validation |19.732602583244443|
| Chosen factor and native tile loading |0.32643941696733236|
| Complete BOTH-side factor scan |0.6613786248490214|
|64-column summary enclosure |0.14734070794656873|
|64-column BA/E proof |0.8808933747932315|
| Overlap/widening checks |0.038838916923850775|
| Final complete closure recheck |3.9687165417708457|

Internal total26.520892458967865s, Python peak64372736B (~61.39MiB).
Outer time-wrapped run26.73s (0.01s reporting precision), maxRSS68337664B
(~65.17MiB), includes startup/children under that measurement. The small fixed
factor scan and tile costs are measured; complete native generation, both input
orientations, full stream aggregation/readback and any projected norm refinement
remain outside this pilot. Do not treat this as a full-runtime forecast.

Independent persisted postcheck reconstructed all3666 input identities and the
same closure SHA0e3cebfac565a535df37c859675a5c3a61262765880393aa06122192a0c11bc2.
It rechecked128 combined signed-block sums,11328 overlap/width pairs and three
squared Frobenius/column/curvature bounds. It did not recalculate kernels.
Internal19.25106562534347s; outer19.32s/43991040B (~41.95MiB), extra.
The first checker omitted the two explicit derivative/curvature payload merges
present in the material recipe and rejected the pin count. Its unchanged recipe,
console,15.63s/43319296B cost and failed status are preserved separately. The
corrected checker includes both payloads and reproduces exactly3666 pins; the
material calculation was not repeated. No failed validation is hidden as free.
Total recorded outer work for successful analysis plus both checkers61.68s;
failed material001 wall/RSS remain unknown, not included as zero. Publication,
serialization, development tests and model work add further overhead.

Public result/execution/validation/postcheck-execution and verifier-failure JSON
retain identities, scopes, phase costs and outcomes. Existing accepted sources,
inputs and artifacts are unchanged. Numerical helpers remain exact7c2996b:
1,025localtestsPASS249.817s,704py_compile/moment/diffPASS, publicCI SUCCESS.
No redundant fullsuite is needed for result/document publication. No separate
typecheck configured. Native36004.44660149794s/cap36500 unchanged; historical
11357.646588291973s separate. No owned job/watcher/cap change or changes to
Brave/Docker/OrbStack. Full scientific objective remains incomplete.

## Next scientific decision

The conservative-factor obstacle is resolved for this pilot. Complete norms
still require complete native summaries. A complete Frobenius bound may exceed
one and fail contraction; that outcome would not establish nonexistence, nor
would finite q0/K alone qualify application-error eta or the physical current.
Saved complete summaries can support later projected norm refinement without
another kernel sweep. Before a full pass, record the expected scientific value,
whole native/proof guards and possible failure, cumulative historical+new costs,
further-proof limits and a termination plan within the original campaign policy.
Current495.5533985020593s headroom cannot reserve1500native+3000proof seconds.
A future cap change needs that prospective decision, not this pilot's success.

## Exact successful persisted-result postcheck

Requires the same accepted local inputs and completed material recipe from
COARSE_FACTOR_MATERIAL_ADMISSION002.md, plus the recorded execution wrapper.
Preserve fixed002 names; reproduction needs fresh versioned paths. Existing
microscopic input rights/cold-start ancestry are still unresolved.

```python
import hashlib,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from joint_proof_stream import report,merge,interval_executable,N_context
from block_factor_readback import vector
began=time.perf_counter();path=R/'coarse_factor_material002_result.json';rid=identity(path);r=json.loads(path.read_text());pins={}
assert r['unique_input_columns']==64 and r['complete_output_states']==134807 and r['input_side']==0
assert r['complete_both_side_factor_scan'] is True and r['new_material_kernel_calls']==0
for key in ('full_input_coverage','full_space_norm_certified','nonlinear_operator_K_certified','conditioned_equilibrium_verified','physical_response_verified'):assert r[key] is False
for stem,label,raw in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json'),('native_cross_pilot_v2_001','material','native-cross-pilot-readback.json')]:
 m,result,p=accepted(R/(stem+'_manifest.json'),R/(stem+'_result.json'),label,raw);merge(pins,p)
names=['all_rounding_N001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_derivative_input001_result.json','occupation_curvature_input001_result.json','corrected_column001_result.json','corrected_defect_column001_result.json','interval_transport_defect_pilot001_result.json','column_tile_material001_result.json']
components=[report(R/name,pins) for name in names]
assert interval_executable(R/'interval_transport_defect_pilot001_validation.json',pins)==r['executable']
for item in r['inputs']:
 assert identity(Path(item['path']))==item;merge(pins,{item['path']:item})
for component in components[4:6]:
 item=component['payload'];assert identity(Path(item['path']))==item;merge(pins,{item['path']:item})
assert len(pins)==r['checked_parent_pins']
closure=hashlib.sha256(json.dumps(pins,sort_keys=True,separators=(',',':')).encode()).hexdigest();assert closure==r['closure_sha256']
def directed(x,up):
 value=float(x)
 if (F(value)<x if up else F(value)>x):value=math.nextafter(value,math.inf if up else -math.inf)
 return value
def root_check(value,target):
 assert F(value)**2>=target
 assert F(math.nextafter(value,-math.inf))**2<target
rm_path=R/'temperature_block_resolvent001_manifest.json';N_context(components[0],json.loads(rm_path.read_text()),rm_path,R/'temperature_block_resolvent001_result.json')
proof=r['proof'];checks=0
for label in ('preconditioned','defect'):
 assert len(proof[label+'_block_squares'])==2 and len(proof[label+'_column_squares'])==64
 for j,pair in enumerate(proof[label+'_column_squares']):
  assert all(math.isfinite(x) for x in pair) and 0<=pair[0]<=pair[1]
  a,b=[block[j] for block in proof[label+'_block_squares']]
  assert pair==[directed(max(F(0),F(a[0])+F(b[0])),False),directed(F(a[1])+F(b[1]),True)]
  checks+=1
qtarget=directed(sum(F(x[1]) for x in proof['defect_column_squares']),True)
root_check(r['restricted_defect_frobenius_upper'],F(qtarget))
root_check(r['maximum_preconditioned_column_norm_upper'],max(F(x[1]) for x in proof['preconditioned_column_squares']))
ell=vector(Path(components[5]['payload']['path']),134807)[:64]
ktarget=directed(max(F(e)**2*F(pair[1]) for e,pair in zip(ell,proof['preconditioned_column_squares'])),True)
root_check(r['restricted_nonlinear_bound_from_64_inputs'],F(ktarget))
width_checks=0
for label in r['width_comparisons']:
 if label in ('h','g','p'):
  reference=components[{'h':1,'g':2,'p':3}[label]][{'h':'h_intervals_fortran_order','g':'g_intervals_fortran_order','p':'raw_projection_intervals_fortran_order'}[label]]
  new=[r['summary']['projections'][label][k][j] for j in range(64) for k in range(58)]
 elif label=='defect_previous_accelerated':new=proof['defect_column_squares'];reference=components[9]['proof']['defect_column_squares']
 else:new=proof[label+'_column_squares'];reference=components[6 if label=='preconditioned' else 7]['column_square_intervals']
 assert len(new)==len(reference)
 for a,b in zip(new,reference):assert max(a[0],b[0])<=min(a[1],b[1]);width_checks+=1
 nw=max(F(b)-F(a) for a,b in new);ow=max(F(b)-F(a) for a,b in reference)
 assert r['width_comparisons'][label]==dict(max_width_new=directed(nw,True),max_width_reference=directed(ow,True),max_width_ratio=directed(nw/ow,True) if ow else None)
assert r['process_peak_rss_bytes']<3221225472
assert all(math.isfinite(x) and x>=0 for x in r['timings'].values()) and sum(r['timings'].values())<=r['wall_s']
check_pins(dict(files=list(pins.values())));assert identity(path)==rid
root=R/'raw/coarse-factor-material-002';post=root/'postcheck-v2.py';assert not post.exists();post.write_bytes(Path(__file__).read_bytes())
execution_path=R/'coarse_factor_material002_execution.json';execution=json.loads(execution_path.read_text());assert execution['exit']==0 and execution['outer_peak_rss_bytes']<3221225472 and execution['outer_wall_s']>=r['wall_s']
assert identity(Path(execution['console']['path']))==execution['console']
validation=dict(prior_verifier_failure=identity(R/'coarse_factor_material002_postcheck_failure001.json'),execution=identity(execution_path),result=rid,postcheck_recipe=identity(post),source_ci=r['source_ci'],independently_reconstructed_pins=len(pins),closure_sha256=closure,persisted_combined_column_sums_checked=checks,overlap_pairs_and_widths_rechecked=width_checks,squared_Frobenius_column_and_curvature_upper_checks=3,independent_kernel_recalculation=False,physical_response_verified=False,wall_s=time.perf_counter()-began)
out=R/'coarse_factor_material002_validation.json';assert not out.exists();out.write_text(json.dumps(validation,indent=2)+'\n');print(json.dumps(validation,indent=2))
```
