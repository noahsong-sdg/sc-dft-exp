# Prospective saved 2 K curvature leverage audit

Trace: v3 contract adds dx0*(T*second+H*curvature)/(volume*qnorm²);
separate single-state path uses assigned dk, dxq², d2xq with identical thermal
coefficients. The stencil comparison varied only velocity. Curvature remains
untested. Before another native derivative run, isolate its actual signed and
absolute leverage on the accepted diagnostic. Use exact rational products/sums
of stored binary64 moments and evaluated thermal coefficients. Reconstruct the
accepted total independently, bind actual 2 K context and every accepted input
before/after, and check all retained/single-state counts. No remapping.

Also sum the existing |H|<=4 uniform-in-missing-gap envelope, including singles.
Report the conditional relative curvature perturbation that would consume a
quarter-percent of the observed total; this is a requirement for a future
derivative bound, not evidence the actual curvature error satisfies it. Zeros
in this relative perturbation model remain zero; no arbitrary additive error
is covered. Actual thermal evaluation is not interval-certified. No physical
normalization, current/vertex, equilibrium or continuum accuracy claim.

Forecast <30s/<256MiB saved-data analysis; no new native kernels or guarded
receipt, no cap increase, one analysis process. Public byte verification before
execution. Record actual additional wall/RSS; preserve frozen sources/artifacts.
The recipe uses existing source-qualified readers/arithmetic; no production
source change. Exact source45b8d6d CI46424379699 was successful.
Brave/Docker/OrbStack and unrelated processes remain untouched.

Exact Python3.13 recipe from repository root:

```python
import json,math,sys,time,resource
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from compact_response_inputs import load
from compare_legacy_gap import native_arrays
from response_assignment_analysis import read_assignment
from cell_moment_cache import read_pair
from anisotropic_moment_analysis import coefficients
start=time.perf_counter();mp=R/'curvature_2k001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m)
assert Path(__file__).read_bytes()==Path(m['recipe']).read_bytes()
parent=json.loads((R/'stencil_2k001_result.json').read_text());cache=Path(m['cache']);gap,context=load(m['statepath'],m['prepare']);assert context==parent['result']['compact_state_readback']
counts,state=native_arrays(m['prepare']);dims,physical,raw,avg=read_pair(cache);_,_,assigned,_,_=read_assignment(cache)
nx,first,last,cells,_=dims;bands=last-first+1;den=F(physical[1])*F(physical[0])**2;beta=context['beta'];groups=defaultdict(list)
for side,count in enumerate(counts[:2]):
 for i in range(side*counts[2],side*counts[2]+count):groups[side,state['kindx'][i],state['bindx'][i]].append(i)
rows=[]
for side in (0,1):
 velocity=F(0);curvature=F(0);absolute=F(0);uniform=F(0);retained=0;single=0
 for (s,cell,band),indices in groups.items():
  if s!=side:continue
  offset=nx*((band-first)+bands*(cell-1+cells*side)) if first<=band<=last else None
  labels=[ix for ix in range(nx) if avg['dos'][offset+ix]>1e-12] if offset is not None else []
  if len(labels)<2:
   assert len(indices)==1;i=indices[0];single+=1;t,h=coefficients(assigned['xi'][i],gap[i],beta)
   v=F(assigned['dk'][i])*F(t)*F(assigned['dxq'][i])**2
   c=F(assigned['dk'][i])*F(h)*F(assigned['d2xq'][i]);u=4*abs(F(assigned['dk'][i])*F(assigned['d2xq'][i]))
   velocity+=v;curvature+=c;absolute+=abs(c);uniform+=u
  else:
   by_energy={state['xi'][i]:i for i in indices};assert len(by_energy)==len(labels)
   for ix in labels:
    i=by_energy[raw['xi0'][ix]];j=offset+ix;t,h=coefficients(state['xi'][i],gap[i],beta);assert t>=0 and abs(h)<=4+1e-14 and raw['second'][j]>=0
    v=F(raw['dx0'][ix])*F(t)*F(raw['second'][j]);c=F(raw['dx0'][ix])*F(h)*F(raw['curvature'][j])
    velocity+=v;curvature+=c;absolute+=abs(c);uniform+=4*abs(F(raw['dx0'][ix])*F(raw['curvature'][j]));retained+=1
 velocity/=den;curvature/=den;absolute/=den;uniform/=den;target=parent['result']['grids'][side]['combined_raw_second']
 assert retained==parent['result']['grids'][side]['retained_resolved_states'] and single==12288
 assert abs(float(velocity+curvature)-target)<1e-12*abs(target)
 assert abs(curvature)<=absolute<=uniform
 def ratio(x):return dict(numerator=str(x.numerator),denominator=str(x.denominator),nearest_float=float(x))
 rows.append(dict(grid=side+1,retained=retained,single=single,velocity=ratio(velocity),curvature=ratio(curvature),absolute_curvature=ratio(absolute),uniform_in_gap_absolute_curvature=ratio(uniform),reconstructed_total=float(velocity+curvature),accepted_diagnostic=target,absolute_curvature_over_diagnostic=float(absolute/F(target)),uniform_curvature_over_diagnostic=float(uniform/F(target)),conditional_relative_curvature_error_for_quarter_percent=float(F(target)*F(1,400)/absolute)))
assert check_pins(m)==pins
out=dict(manifest=identity(mp),parent=identity(R/'stencil_2k001_result.json'),grids=rows,binary64_coefficient_products_summed_exactly=True,thermal_evaluation_interval_certified=False,actual_curvature_error_bounded=False,physical_response_verified=False,scope='Sensitivity to relative perturbations of stored curvature moments/assigned curvatures at fixed support/velocity. Conditional requirement, not measured derivative error. Uniform-in-gap uses existing |H|<=4 theorem.',cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'curvature_2k001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
