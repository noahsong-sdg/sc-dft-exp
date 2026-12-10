# Saved-projection independent endpoint validation

Replay all 348 rows with separate signed rational endpoint sums and rounding. Verify exact cap squared dominates the Cauchy product, and every intersection. Source reader is shared; this does not independently requalify native G or full-space coverage. No kernels or new guard allocation; forecast <30s/<64MiB.

```python
from pathlib import Path
from fractions import Fraction as Q
import sys,json,time,resource,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from inverse_moment_full import prepare,inputs
start=time.perf_counter();m=json.loads((R/'projection_screen001_manifest.json').read_text());pins=check_pins(m)
a=json.loads((R/'projection_screen001_result.json').read_text());data=json.loads((R/'expanded_moment_full001_manifest.json').read_text());basis=json.loads((R/'basis_expansion_screen001_result.json').read_text());gram=json.loads((R/'direct_gram001_result.json').read_text());p=prepare(data);checked=0;summary=[]
def rounded(x,upper):
 f=float(x)
 if (upper and Q(f)<x) or (not upper and Q(f)>x):f=math.nextafter(f,math.inf if upper else -math.inf)
 return f
for rec in a['records']:
 side=rec['input_side']-1;out=1-side;i=rec['index'];g,raw,u,d=inputs(data,p,side,i,i+1);s=next(c for c in basis['blocks'][out]['candidates'] if c['width']==58)['transform_rows'];assert rec['derivative_interval']==d[0] and rec['column_square_upper']==raw[0][1]
 for row in rec['rows']:
  j=row['direction']-1;lo=Q(0);hi=Q(0)
  for k in range(data['rank']):
   products=[Q(s[k][j])*Q(v) for v in g[k][0]];lo+=min(products);hi+=max(products)
  products=[v*Q(w) for v in (lo,hi) for w in d[0]];lo=min(products);hi=max(products)
  assert row['projected_interval']==[rounded(lo,False),rounded(hi,True)]
  assert row['independent_box_width_upper']==rounded(hi-lo,True)
  cap=Q(row['cauchy_absolute_upper']);square=Q(gram['raw']['blocks'][out]['gram_intervals'][j][j][1])*Q(raw[0][1])*max(abs(Q(x)) for x in d[0])**2
  assert cap>=0 and cap*cap>=square>=0
  low=max(lo,-cap);high=min(hi,cap);assert low<=high
  assert row['intersected_interval']==[rounded(low,False),rounded(high,True)] and row['intersected_contains_zero']==(low<=0<=high)
  checked+=1
 summary.append(dict(input_side=side+1,index=i,selected=[dict(direction=r['direction'],width=r['independent_box_width_upper'],cap=r['cauchy_absolute_upper'],contains_zero=r['intersected_contains_zero']) for r in rec['rows'] if r['direction'] in (16,48,49,56,57,58)]))
assert checked==348 and check_pins(m)==pins
v=dict(parent=identity(R/'projection_screen001_result.json'),validated_rows=checked,exact_signed_endpoint_replay=True,exact_cauchy_square_inequalities=True,shared_source_reader=True,full_input_coverage=False,summary=summary,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
(R/'projection_screen001_validation.json').write_text(json.dumps(v,indent=2)+'\n');print(json.dumps(v,indent=2))
```
