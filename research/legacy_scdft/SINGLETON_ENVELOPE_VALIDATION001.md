# Independent singleton polynomial validation

Use existing strict assignment reader, independently factored c=2|w*b|/(V*x²), and a separate exact-rational/upward float rounder. Match all six coefficient endpoints and every recorded scenario exactly. Four boundary controls include the positive half-subnormal and above-exact-integer cases. Also test CONDITIONAL radius .004Ry against onequarterpercent of each observed fixedstate response; failure must remain a failure, no changed threshold. This radius is NOT proved for a root. Bounds only address the stored singleton functional, not omitted continuum/unknown derivative/mapping error. Shared contextual gap loader and analytic theorem are explicit. Forecast<30s/<128MiB, zero native calls/guard/cap increase, parent+pins before/after and public recipe byte check before execution.

```python
from pathlib import Path
from fractions import Fraction as Q
import sys,json,time,resource,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from response_assignment_analysis import read_assignment
from compact_response_inputs import load
start=time.perf_counter();m=json.loads((R/'singleton_envelope001_manifest.json').read_text());pins=check_pins(m);parent=identity(R/'singleton_envelope001_result.json');a=json.loads((R/'singleton_envelope001_result.json').read_text());dims,p,s,*_=read_assignment(m['cache']);gap,context=load(m['statepath'],m['prepare']);assert context==a['context'];beta=Q(context['beta']);q,volume=map(Q,p);maximum=dims[2];records=[]
def upper(x):
 f=float(x)
 return math.nextafter(f,math.inf) if Q(f)<x else f
# Boundary checks for directed rounding, including a subnormal positive term.
for x in (Q(0),Q(1,2**1075),Q(1,3),Q(2**54+1)):
 assert Q(upper(x))>=x and (upper(x)==0 or Q(math.nextafter(upper(x),-math.inf))<x)
for side,count in enumerate(dims[:2]):
 sums=[Q(0),Q(0),Q(0)];seen=0
 for i in range(side*maximum,side*maximum+count):
  if s['bindx'][i] in (6,7):continue
  x=abs(Q(s['xi'][i]));g=abs(Q(gap[i]));assert x>0;w=abs(Q(s['dk'][i]))/volume;v=Q(s['dxq'][i])/q;h=abs(Q(s['d2xq'][i]))/(q*q);u=beta*x;k=u.numerator//u.denominator;tail=Q(1,2**min(k,1075));c=2*w*h/(x*x)
  terms=[c*g*g+w*v*v*beta*min(Q(1),4*tail)+8*w*h*tail,2*c*g,c]
  for j,t in enumerate(terms):sums[j]+=Q(upper(t))
  seen+=1
 abc=list(map(upper,sums));assert abc==a['rows'][side]['polynomial_upper_coefficients_A_B_C'] and seen==12288
 for case in a['rows'][side]['conditional_cases']:
  r=Q(case['CONDITIONAL_infinity_gap_radius_Ry']);v=Q(abc[0])+Q(abc[1])*r+Q(abc[2])*r*r;assert upper(v)==case['absolute_singleton_response_upper']
 # Additional declared cost/value witness: broad radius .004Ry, same stored measure only.
 r=Q(.004);b=Q(abc[0])+Q(abc[1])*r+Q(abc[2])*r*r;scale=Q(json.loads((R/'stencil_2k001_result.json').read_text())['result']['grids'][side]['combined_raw_second']);assert b<=scale/400
 records.append(dict(side=side+1,states=seen,coefficient_replay_exact=True,all_recorded_scenarios_exact=True,additional_CONDITIONAL_radius_Ry=.004,absolute_response_upper=upper(b),upper_over_fixed_state_response=upper(b/scale),below_quarter_percent_of_observed_scale=True))
assert check_pins(m)==pins and parent==identity(R/'singleton_envelope001_result.json')
out=dict(parent=parent,rows=records,rounding_boundary_controls=4,independent_strict_assignment_reader=True,independent_factored_coefficient_replay=True,actual_gap_radius_certified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'singleton_envelope001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
