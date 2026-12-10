# All-state mathematical derivative result001

The mathematical normalized occupation derivative D=phi'(g0) is now enclosed
for every134807active state of the frozen2K compact state, from exact stored
xi/gap/beta. Chosen stored preconditioner D0 is kept distinct. This closes the
D-versus-D0 evaluation discrepancy for THIS discrete model, not physical input
uncertainty, kernel construction, full q0, eta, a root or physical response.

| Block | States | Minimum D lower | Maximum D upper | Maximum absolute stored-D0 error upper |
|---|---:|---:|---:|---:|
|LEFT|66867|0.0001934999898623363|0.9999999998153735|5.551115123125783e-16|
|RIGHT|67940|7.880864707166701e-05|0.9999999999902274|6.661338147750939e-16|

Every error upper is max(|D0-lower|,|D0-upper|), computed exactly as rational
binary64 endpoints, rounded outward. Maximum interval width upper on each
block is1.1102230246251565e-16.77693stored values lie outside the extremely
narrow derivative intervals; this is explicitly bounded, not evidence of a
platform-libm bug. Do not replace that discrepancy by zero or claim D0 exactly D.

## Evidence and costs

Accepted nativepilotv2 closure3575pins checked before/after; saved metadata
matches counts/rank/beta/2K and source identities match before/after. All-state
positive ordered endpoints, full binary payload readback and11independent
110digitDecimal derivative controls PASS. Reference evaluates sech² through
4exp(-beta E)/(1+exp(-beta E))², avoiding cancellation. See helper derivation
OCCUPATION_DERIVATIVE_ENCLOSURE001.md. Report includes first64LEFTintervals and
hash of full2156912B local payload (alllower then allupper, LEFTthenRIGHT).

Source2cbec9c was public before application. Local source gate971testsPASS
173.508s;684compile/moment/diffPASS. SourceCI pending during saved analysis;
no native execution/admission relied on it. No production code changed after
that gate. SourceCI must be green before native use.

Accepted saved-data analysis21.589614083059132s, peak46317568B (~44.17MiB),
zero native calls. Earlier arithmetic-complete attempt failed final pin checking
because sources included an identical existing parent pin; its extra runtime
was not persisted separately. That failed payload remains in
raw/occupation-derivative-001 and was not overwritten. Accepted fresh root is
raw/occupation-derivative-002. Recipe now merges identical identities and rejects
any disagreement before the full final check. No historical parent/source was
modified to make validation pass. Serialization/publication/check/model work
additional; guarded native35992.47109883124s/cap36500 unchanged,507.528901s
headroom; historical11357.646588s separate. No owned study/watch, cap increase,
Brave/Docker/OrbStack intervention or physical accuracy claim.

Next transport these D intervals through the corrected column-defect identity,
including both output blocks. First64input coverage still cannot certify full
q0 or K. Complementary coverage, residual application, physical functional,
4K/grids/reference and rights-cleared cold-start remain open.

## Exact saved-data recipe

```python
import array,json,resource,sys,time
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from occupation_derivative_enclosure import derivative_interval
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'occupation_derivative_input001_result.json';root=R/'raw/occupation-derivative-002'
assert not out.exists() and not root.exists()
sources=[identity(R/name) for name in ('occupation_derivative_enclosure.py','thermal_weight_enclosure.py','block_frobenius_enclosure.py')]
m,r,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
left,right=m['counts'];n=left+right;statepath=Path(m['statepath']);meta=statepath.with_name('compact-state.meta')
assert pins[str(statepath)]==identity(statepath) and pins[str(meta)]==identity(meta)
lines=meta.read_text().splitlines();assert list(map(int,lines[1].split()))==[left,right,max(left,right),m['rank']]
assert float(lines[2])==m['beta'] and m['temperature_kelvin']==2
state=vector(statepath,5*n);assert sys.byteorder=='little' and array.array('d').itemsize==8
low=array.array('d');high=array.array('d');errors=array.array('d');outside=0
controls={0,1,27,31,63,left//2,left-1,left,left+1,left+right//2,n-1};control_count=0
for j in range(n):
 lo,hi=derivative_interval(state[n+j],state[j],m['beta']);d0=state[4*n+j]
 assert 0<=lo<=hi and d0>=0
 low.append(lo);high.append(hi);errors.append(outward(max(abs(F(d0)-F(lo)),abs(F(d0)-F(hi))),True))
 outside+=not lo<=d0<=hi
 if j in controls:
  with localcontext() as c:
   c.prec=110;x,g,b=map(D.from_float,(state[n+j],state[j],m['beta']))
   e=(x*x+g*g).sqrt();q=(-b*e).exp();t=(1-q)/(1+q)
   if x:
    qx=(-b*abs(x)).exp();h=(1-qx)/(1+qx)/abs(x)
   else:h=b/2
   ref=(x*x*t/e**3+b*g*g/(2*e*e)*4*q/(1+q)**2)/h if g else D(1)
   assert D.from_float(lo)<=ref<=D.from_float(hi);control_count+=1
stats=[]
for side,(first,count) in enumerate(((0,left),(left,right)),1):
 last=first+count;idx=max(range(first,last),key=lambda j:errors[j])
 stats.append(dict(side=side,states=count,minimum_derivative_lower=min(low[first:last]),maximum_derivative_upper=max(high[first:last]),
  maximum_stored_D0_absolute_error_upper=errors[idx],maximum_error_global_zero_based_index=idx,
  maximum_interval_width_upper=outward(max(F(b)-F(a) for a,b in zip(low[first:last],high[first:last])),True)))
root.mkdir();payload=root/'derivative-intervals.bin'
with payload.open('wb') as stream:low.tofile(stream);high.tofile(stream)
assert vector(payload,2*n)==low+high
merged=dict(pins)
for item in sources:
 assert item['path'] not in merged or merged[item['path']]==item
 merged[item['path']]=item
check_pins(dict(files=list(merged.values())))
report=dict(target='All-active mathematical normalized occupation derivative D at frozen 2K gap, distinct from chosen stored D0',
 temperature_kelvin=2,beta=m['beta'],counts=m['counts'],blocks=stats,payload=identity(payload),
 layout='little-endian binary64; all134807lower endpoints followed by all134807upper endpoints; LEFT then RIGHT within each',
 first64_LEFT_derivative_intervals=[[low[j],high[j]] for j in range(64)],
 stored_D0_outside_derivative_interval_count=outside,independent_110digit_Decimal_controls=control_count,
 stored_D0_error_enclosed_for_exact_stored_inputs=True,physical_input_error_enclosed=False,
 full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 inputs=[identity(statepath),identity(meta),identity(R/'native_cross_pilot_v2_001_manifest.json'),identity(R/'native_cross_pilot_v2_001_result.json')],sources=sources,
 checked_input_identities=len(pins),wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('first64_LEFT_derivative_intervals','inputs','sources')},indent=2))
```

Persisted publication check: all134807 lower/upper endpoints ordered/nonnegative;
each stored-D0 difference from either endpoint no greater than its published
block bound; all64published intervals equal binary payload; report input/source/
payload identities all PASS. git diff2cbec9c for Python/Fortran empty, so the
971test full gate remains applicable. git diff --check PASS. This saved-data
result introduces no executable source change or new native admission.
