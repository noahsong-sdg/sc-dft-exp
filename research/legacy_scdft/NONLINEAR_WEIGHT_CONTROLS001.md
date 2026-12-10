# Independent saved nonlinear-weight controls001

Verify the persisted2.16MB interval payload identity and input pins. Compare
8prospectively selected first/interior/side-boundary/last actual input intervals
to an independent110digit direct Decimal hypot/exp occupation formula. Forecast
<5s/<64MiB; no native calls. These are high-precision point controls, not a
second all-entry enclosure algorithm or a residual/eta certificate. Publish and
download-byte-verify exact recipe before execution; preserve any failure.

```python
import json,resource,sys,time
from decimal import Decimal,localcontext
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
start=time.perf_counter();out=R/'nonlinear_weight_price001_controls.json';assert not out.exists()
x=json.loads((R/'nonlinear_weight_price001_result.json').read_text());assert identity(x['payload']['path'])==x['payload']
for item in x['inputs']:assert identity(item['path'])==item
records=[]
for row in x['representative_controls']:
 with localcontext() as ctx:
  ctx.prec=110
  xx,dd,ww,bb=map(Decimal.from_float,(row['xi'],row['gap'],row['dk'],x['beta']))
  ee=(xx*xx+dd*dd).sqrt();tail=(-bb*ee).exp();reference=ww/2*dd/ee*(1-tail)/(1+tail) if ee else Decimal(0)
  assert Decimal.from_float(row['interval'][0])<=reference<=Decimal.from_float(row['interval'][1])
 records.append(dict(index=row['index'],independent_110_digit_reference_in_interval=True))
assert len(records)==8 and x['active_weight_intervals']==sum(x['counts'])==134807
assert identity(x['payload']['path'])==x['payload']
report=dict(scope='Eight independent high-precision material input controls only; not an all-entry independent interval proof or residual certificate',inputs=[identity(R/'nonlinear_weight_price001_result.json'),identity(R/'NONLINEAR_WEIGHT_CONTROLS001.md')],controls=records,payload_hash_verified=True,actual_eta_certified=False,new_native_kernel_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
```
