# Actual2K fixed-moment global gap-sensitivity result001

## Finding and decision

The exact-summary global coefficient is valid for its fixed stored-moment
functional but is too pessimistic to guide another solver allocation.

| Diagnostic | Grid1 | Grid2 |
|---|---:|---:|
| Outward L, code-response / Ry gap infinity error |37349883.62937227|38856697.9534462|
| Sufficient radius for gap contribution <=1%of observed response, Ry |2.181303956038842e-12|2.096309181423957e-12|
| Sufficient radius for <=0.25%, Ry |5.453259890097105e-13|5.240772953559892e-13|

The fractions are illustrative gap-contribution targets relative to an OBSERVED
binary64 response scale, not adopted whole-result error budgets or accepted
physical response intervals. The sufficient radii are rounded DOWN using exact
Fraction(center)*fraction/Fraction(Lupper), so the quoted Lupper times each
radius does not exceed that target. No response-evaluation allowance or actual
conditioned gap radius is supplied. The1%campaign goal includes additional
error sources; these radii do not allocate its full uncertainty budget.

Do not infer that a real solver necessarily needs this gap accuracy, or that
its measured residual must be smaller: this is sufficient, not necessary,
and residual and solution error are different objects. Nor does an unhelpful
global bound establish that the scientific response problem is infeasible.

The traced cause of pessimism is analytic: global maxima for derivativesT/H
are assigned to EVERY retained state independent of xi/gap. Actual thermal
sensitivity suppresses high-energy states. The broad native energy support
and signed absolute sums therefore accumulate a deliberately loose bound.
Before spending more kernels to chase this sufficient radius, refine energy-
dependent sensitivity while retaining rigorous signed-weight and finite-ball
coverage. Do not silently weaken the1%goal or replace real response by its
mean-velocity closure. No new native allocation admitted by this result.

## Evidence, execution and cost

Sourcea19a3d911b17ef3fea1fd07ead074a1171dcba27 was public before saved-data
application. Focused3tests PASS0.022s (240independent80-digit finite perturbations,
exact outward/subnormal/scaling and invalid domains). Full948tests PASS170.255s,
669Pythoncompile/moment/diffPASS, including native fixtures. No separate
typecheck. Source CI46327681445 in progress at analysis/publication preparation;
no claim of green until verified. Prior2K replay result CI46327222216 SUCCESS.

All3670accepted replay pins, exact manifest/rootcopy, completedwatcher/receipt,
original emitted payload hashes and source cache values independently checked.
Exactly54579/55652resolved and12288/12288single-state terms included.
Raw signed second/curvature contributions are accumulated as exact Fractions
BEFORE abs/sum/normalization rounding. Single branch uses dk*dxq² and dk*d2xq,
so V*Q² normalization is shared exactly. No square root of a signed moment,
interpolation, positivity assumption or fitted material scale.

Actual saved-data analysis8.838888291735202s/116490240B (~111.09MiB); source/
tests, JSON serialization, final checks/publication additional. Zero new native
kernel calls;35966.87766783158s/cap36500/headroom533.1223321684229s unchanged.
This analysis does not claim less memory than an equivalent predecessor,
whole-response setup/energy cost or physical error certification.
No study/watcher launched. Brave/Docker/OrbStack/unrelated processes untouched.

Machine resultmoment_gap_material001_result.json includes exact rational
summary numerators/denominators, L endpoints, sufficient radii, source/input
identities and explicit unresolved conditioning/evaluation/physical flags.
Current functional/state/grid/4K/reference/cold-start gates remain open.
Goal remains incomplete.

## Exact saved-data recipe

Python3.13 from repository root, without -O. Output must not already exist.
Locally retained accepted inputs required; full public cold-start remains open.

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from anisotropic_moment_analysis import read_pair,native_arrays,read_assignment,digest
from moment_response_gap_transport import lipschitz_upper
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'moment_gap_material001_result.json';assert not out.exists()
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
reports=[]
for side,size in enumerate(counts[:2]):
 groups={}
 for i in range(side*counts[2],side*counts[2]+size):groups.setdefault((state['kindx'][i],state['bindx'][i]),[]).append(i)
 second=curvature=F(0);resolved=singles=0
 for (cell,band),indices in groups.items():
  offset=nx*((band-first)+bands*(cell-1+cells*side)) if first<=band<=last else None
  labels=[ix for ix in range(nx) if averaged['dos'][offset+ix]>1e-12] if offset is not None else []
  if len(labels)<2:
   assert len(indices)==1;i=indices[0];singles+=1
   second+=abs(F(assigned['dk'][i]))*F(assigned['dxq'][i])**2
   curvature+=abs(F(assigned['dk'][i])*F(assigned['d2xq'][i]))
  else:
   by_energy={state['xi'][i]:i for i in indices}
   assert len(by_energy)==len(indices) and set(by_energy)=={raw['xi0'][ix] for ix in labels}
   for ix in labels:
    slot=offset+ix;resolved+=1
    second+=abs(F(raw['dx0'][ix])*F(raw['second'][slot]))
    curvature+=abs(F(raw['dx0'][ix])*F(raw['curvature'][slot]))
 assert resolved==accepted['grids'][side]['retained_resolved_states'] and singles==accepted['omitted_native_states'][side]
 upper=lipschitz_upper(second,curvature,m['beta'],physical[1],physical[0]);assert upper>0
 center=accepted['grids'][side]['combined_raw_second']
 radii={str(fraction):outward(F(center)*fraction/F(upper),False) for fraction in (F(1,100),F(1,400))}
 reports.append(dict(grid=side+1,resolved_states=resolved,single_states=singles,
  exact_second_absolute_sum=[str(second.numerator),str(second.denominator)],
  exact_curvature_absolute_sum=[str(curvature.numerator),str(curvature.denominator)],
  global_gap_lipschitz_upper=upper,observed_response_scale=center,
  sufficient_gap_radius_lower_Ry_by_fraction=radii))
check_pins(m)
r=dict(scope='Conditional finite-ball gap sensitivity of exact stored-moment functional; no supplied gap radius/evaluation/physical error',
 temperature_kelvin=2,beta=m['beta'],grids=reports,
 proposed_accuracy_fractions='1/100 and1/400 of OBSERVED response scale, gap-error contribution alone; not adopted whole-result budgets',
 checked_input_identities=len(pins),accepted_provenance_required=True,
 conditioned_gap_error_bounded=False,response_evaluation_error_enclosed=False,physical_response_verified=False,
 source=[identity(R/name) for name in ('moment_response_gap_transport.py','anisotropic_moment_analysis.py','block_frobenius_enclosure.py')],
 inputs=[identity(p) for p in (mp,rp)],wall_s=time.perf_counter()-start,
 process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');print(json.dumps(r,indent=2))
```
