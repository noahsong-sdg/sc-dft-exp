# Actual energy-aware2K gap-sensitivity result001

## Result: a usable conditional solver target

Retaining exact native energies tightens the global-in-gap sensitivity bound
by53125–55273times (about4.7decimal orders), without changing the moment data,
gap, target functional or permitted gap perturbations. This is a bound
improvement, NOT a measured runtime speedup, physical improvement or actual
reduction in solver compute. It removes the earlier artificially stringent
sufficient gap-radius target before further solver allocation.

| Diagnostic | Grid1 | Grid2 |
|---|---:|---:|
| Previous global L upper |37349883.62937227|38856697.9534462|
| Energy-aware L upper |703.0538105328429|702.9913044044857|
| Ratio of bound upper sizes |53125.21327644164|55273.36925790609|
| Sufficient radius for gap contribution <=1%of observed response, Ry |1.1588223788530935e-07|1.158700714635852e-07|
| Sufficient radius for <=0.25%, Ry |2.8970559471327338e-08|2.89675178658963e-08|

These fractions are diagnostic gap-error contributions relative to an observed
response scale, not adopted whole-result budgets. The downward-rounded radii
satisfy Lupper*radius<=fraction*observed_center in EXACT rational arithmetic.
They are sufficient, not necessary. No actual solution-error radius or response-
evaluation error allowance is supplied. A future certified2-norm radius also
bounds infinity norm and could be compared conservatively; do not compare a
stationary residual directly with these radii or assume an inverse norm.

## Why this is valid and why it was chosen

The old global bound assigns worst-case derivatives to states at all energies.
The new proof retains fixed x=abs(xi), E>=x and bounds thermal sensitivity by
min((2/5)beta²,4beta²*2^-min(floor(beta*x),1075)). Curvature sensitivity is bounded
by min(beta,8/(5x)) for x>0, beta otherwise. These hold for EVERY real gap,
including sign changes; no local-gap approximation/radius or numerical fit.
Exact rational floor/min/constants and outward endpoints avoid libm exp/sqrt
error assumptions. Tail bounds remain positive even for huge x. No state is
discarded. Signed moment weights enter absolute products.

Streaming resolves54579/55652states and retains12288native single states per
grid, matching the accepted replay. Single-state moments use exact stored dxq²
and d2xq before dividing by Q; exact V*Q² normalization remains consistent with
the target. Per-derivative outward binary64 bounds keep subsequent exact sums
dyadic and memory bounded. No second full list of moment terms, arbitrary
precision optimizer or new kernel pass is needed. Mathematical proof in
ENERGY_MOMENT_GAP_TRANSPORT001.md; all old accepted sources/results unchanged.

The target remains the exact stored-moment functional with fixed xi, quadrature,
moments, geometry and temperature. It is not a bound on changed grids/bands,
weights, response evaluation rounding, SCDFT current vertices/interband terms,
continuum discretization or physical penetration depth. Nothing here establishes
a1%whole-response certificate, actual gap conditioning or physical accuracy.

## Verified evidence and costs

Sourcec1c5899206b8a94bac91627865bdfbeb409a3e75 published before application.
Four focused tests PASS0.022s:240independent80-digit finite perturbations,
exact floor-boundary/sign/positive-tail checks, streamed exact sum/normalization
containment and invalid/nonfinite/overflow. Full952tests PASS169.758s including
native build fixtures;671Pythoncompile/moment/diffPASS. No separate typecheck.
Source CI46328245820 was in progress at analysis/publication preparation; no
claim of green until verified. Previous global source CI46327681445 and global
material-result CI46327794230 verified SUCCESS.

All3670replay identities and output hashes/receipt/watcher/source/context checked
before/after. Prior global report input/source identities match and its bytes
unchanged after the new scan. Exact rational sufficient-radius inequalities
independently checked for both grids/both fractions. Machine result
energy_gap_material001_result.json includes input/source identities and explicit
unresolved conditioning/evaluation/physical flags.

Actual saved-data analysis10.47977504087612s/118882304B (~113.375MiB).
Serialization, source/tests, final checks/publication additional; no complete
whole-result cost/energy or equivalent-workload memory-saving claim. Zero new
native kernels; native35966.87766783158s/cap36500/headroom533.1223321684229s
unchanged. No study/watcher launched or Brave/Docker/OrbStack/unrelated changes.

## Consequence for the full scientific objective

Use the measured~2.90e-8Ry sufficient radius for an illustrative0.25%gap
contribution to evaluate the return from full-space conditioning/error transport.
Any actual allocation must still register its own numerical budget, whole-path
forecast and resource admission. Complete operator coverage, true derivative/
kernel errors and nonlinear radius transport remain required; small visited-
block bounds cannot supply them. Do not automatically launch a full sweep or
raise the native cap.4K, response grids/current functional, matched isotropic
reference and rights-cleared cold start remain separate gates. Goal incomplete.

## Exact saved-data recipe

Python3.13 from repository root without -O. Output must not exist. Locally
retained accepted inputs required; full public cold-start remains open.

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from anisotropic_moment_analysis import read_pair,native_arrays,read_assignment,digest
from energy_moment_gap_transport import lipschitz_upper
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'energy_gap_material001_result.json';assert not out.exists()
mp=R/'compact_response_2k001_manifest.json';rp=R/'compact_response_2k001_result.json'
m=json.loads(mp.read_text());accepted=json.loads(rp.read_text());pins=check_pins(m)
assert accepted['replay_terminal_guard_pass'] and accepted['independent_persisted_recheck']
assert accepted['manifest_sha256']==digest(mp)
root=Path(m['cwd']);assert mp.read_bytes()==(root/'run-manifest.json').read_bytes()
receipt=json.loads((root/'results/response/receipt.json').read_text());assert receipt==accepted['replay_receipt']
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
for path,sha in accepted['sha256'].items():assert digest(Path(path))==sha
for item in (accepted['replay_stdout'],accepted['replay_receipt_identity'],accepted['replay_watch_identity']):assert identity(Path(item['path']))==item
cache=Path(m['cache']);counts,state=native_arrays(Path(m['prepare']));dims,physical,raw,averaged=read_pair(cache)
_,_,assigned,_,_=read_assignment(cache)
assert dims==accepted['dimensions'] and physical[:2]==[accepted['qnorm'],accepted['volume']]
nx,first,last,cells,_=dims;bands=last-first+1
assert counts[:3]==[*m['counts'],max(m['counts'])]

global_path=R/'moment_gap_material001_result.json';global_report=json.loads(global_path.read_text());global_identity=identity(global_path)
for item in global_report['inputs']+global_report['source']:assert identity(Path(item['path']))==item
assert global_report['beta']==m['beta']
reports=[]
for side,size in enumerate(counts[:2]):
 groups={}
 for i in range(side*counts[2],side*counts[2]+size):groups.setdefault((state['kindx'][i],state['bindx'][i]),[]).append(i)
 visited=dict(resolved=0,singles=0)
 def terms():
  for (cell,band),indices in groups.items():
   offset=nx*((band-first)+bands*(cell-1+cells*side)) if first<=band<=last else None
   labels=[ix for ix in range(nx) if averaged['dos'][offset+ix]>1e-12] if offset is not None else []
   if len(labels)<2:
    assert len(indices)==1;i=indices[0];visited['singles']+=1
    yield assigned['xi'][i],assigned['dk'][i],F(assigned['dxq'][i])**2,assigned['d2xq'][i]
   else:
    by_energy={state['xi'][i]:i for i in indices}
    assert len(by_energy)==len(indices) and set(by_energy)=={raw['xi0'][ix] for ix in labels}
    for ix in labels:
     slot=offset+ix;visited['resolved']+=1
     yield raw['xi0'][ix],raw['dx0'][ix],raw['second'][slot],raw['curvature'][slot]
 upper=lipschitz_upper(terms(),m['beta'],physical[1],physical[0]);assert upper>0
 assert visited['resolved']==accepted['grids'][side]['retained_resolved_states'] and visited['singles']==accepted['omitted_native_states'][side]
 old=global_report['grids'][side]['global_gap_lipschitz_upper'];assert upper<=old
 center=accepted['grids'][side]['combined_raw_second']
 radii={str(fraction):outward(F(center)*fraction/F(upper),False) for fraction in (F(1,100),F(1,400))}
 reports.append(dict(grid=side+1,resolved_states=visited['resolved'],single_states=visited['singles'],
  energy_gap_lipschitz_upper=upper,previous_global_upper=old,bound_upper_size_ratio=old/upper,
  observed_response_scale=center,sufficient_gap_radius_lower_Ry_by_fraction=radii))
check_pins(m)
assert identity(global_path)==global_identity
r=dict(scope='Energy-dependent global-in-gap sensitivity of exact stored-moment functional; no supplied gap radius/evaluation/physical error',
 temperature_kelvin=2,beta=m['beta'],grids=reports,
 proposed_accuracy_fractions='1/100 and1/400 of OBSERVED response scale, gap-error alone; not adopted whole-result budgets',
 checked_input_identities=len(pins),conditioned_gap_error_bounded=False,response_evaluation_error_enclosed=False,physical_response_verified=False,
 source=[identity(R/name) for name in ('energy_moment_gap_transport.py','anisotropic_moment_analysis.py','block_frobenius_enclosure.py')],
 inputs=[identity(p) for p in (mp,rp,global_path)],wall_s=time.perf_counter()-start,
 process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');print(json.dumps(r,indent=2))
```
