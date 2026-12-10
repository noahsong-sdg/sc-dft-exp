# Independent normal band-sum replay

Use existing strict cache/assignment readers rather than producer offsets; combine local thermal/curvature terms before summation and group singleton contributions by all24 bands. Use cosh thermal evaluation on its safe range and exponential evaluation in the tail. Require agreement within64eps times primary absolute term sum; this checks recorded arithmetic, not transcendental interval/continuum/physical accuracy. Verify every singleton band has512states pergrid. Forecast<30s/<128MiB, no new native call/guard/cap. Public recipe byte check before execution; parent hash and all pins before/after.

```python
from pathlib import Path
import sys,json,math,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from cell_moment_cache import read_cache
from response_assignment_analysis import read_assignment
start=time.perf_counter();m=json.loads((R/'normal_sum_rule001_manifest.json').read_text());pins=check_pins(m);parent=identity(R/'normal_sum_rule001_result.json');a=json.loads((R/'normal_sum_rule001_result.json').read_text());beta=157887.51240203338/2;records=[]
def thermal(x):
 y=beta*x/2
 if abs(y)<350:return beta/math.cosh(y)**2,4*math.tanh(y)
 t=math.exp(-2*abs(y));return beta*4*t/(1+t)**2,4*math.tanh(y)
for case,previous in zip(m['cases'],a['cases']):
 dims,p,raw=read_cache(case['root'],'raw');nx,first,last,cells,sides=dims;stride=len(raw['dos'])//2;q,volume=p[:2];d,physical,assigned,*_=read_assignment(case['root']);assert physical==[q,volume];maximum=d[2];rows=[]
 for side in (0,1):
  resolved=[]
  for i in range(side*stride,(side+1)*stride):
   ix=i%nx;t,h=thermal(raw['xi0'][ix]);resolved.append(raw['dx0'][ix]*(t*raw['second'][i]+h*raw['curvature'][i])/(volume*q*q))
  byband={};singlecount=0
  for i in range(side*maximum,side*maximum+d[side]):
   band=assigned['bindx'][i]
   if first<=band<=last:continue
   singlecount+=1;t,h=thermal(assigned['xi'][i]);term=assigned['dk'][i]*(t*(assigned['dxq'][i]/q)**2+h*assigned['d2xq'][i]/(q*q))/volume;byband.setdefault(band,[]).append(term)
  assert len(byband)==24 and all(len(v)==cells for v in byband.values()) and singlecount==24*cells
  single=math.fsum(math.fsum(v) for v in byband.values());total=math.fsum([math.fsum(resolved),single]);prior=previous['rows'][side];allowance=64*sys.float_info.epsilon*prior['absolute_term_sum'];assert abs(total-prior['normal_sum_defect'])<=allowance
  assert abs(single-prior['single_state'])<=allowance
  rows.append(dict(side=side+1,independent_defect=total,absolute_replay_difference=abs(total-prior['normal_sum_defect']),floating_replay_allowance=allowance,single_by_band={str(k):math.fsum(v) for k,v in byband.items()},single_state_count=singlecount))
 records.append(dict(label=case['label'],rows=rows));del raw,assigned,resolved,byband
assert check_pins(m)==pins and parent==identity(R/'normal_sum_rule001_result.json')
out=dict(parent=parent,cases=records,independent_existing_schema_readers=True,independent_combined_terms_and_band_grouping=True,full_periodic_continuum_error_bound=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'normal_sum_rule001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
