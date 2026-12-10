# Independent sparse-polynomial readback001

Execute only after terminal guard, complete receipt charge and public download
verification of the charge. Require unchanged manifest pins and successful
terminal watch. Recheck frozen diagnostic K. Independently use exact rational
interval arithmetic for the two nonzero rows, all scalar cross/Gram terms, and
both BA/E quantities on each saved column. Require each exact interval inside
the native-composed output. This is an independent arithmetic implementation,
not an independent microscopic model or full operator/physical proof. Preserve
all scope limits. Forecast<5s/<48MiB additional saved readback; no native call.
A separate persisted recheck must repeat against saved raw output before final
acceptance of this partial-column arithmetic pilot.

```python
import json,sys,time,resource
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity,check_pins
start=time.perf_counter();mp=R/'projected_inverse_tile001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);charge=json.loads((R/'projected_inverse_tile001_terminal_accounting.json').read_text())
assert mp.read_bytes()==(root/'run-manifest.json').read_bytes();check_pins(m)
receipt=root/'results/columns/receipt.json';r=json.loads(receipt.read_text());assert charge['receipt']==identity(receipt) and charge['scientific_acceptance'] is False
assert r['status']=='PASS' and r['exit']==0 and r['error'] is None and 0<r['wall_s']<60
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256']
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
t=json.loads(Path(m['tile']['path']).read_text());rawpath=root/'raw-column-bounds.json';v=json.loads(rawpath.read_text());assert v['columns']==t['columns']==[0,63] and v['diagnostic_K_only'] and not v['material_inverse_selected']
for i,row in enumerate(v['K']):
 for j,value in enumerate(row):assert value==({(57,57):.25,(115,115):.25,(57,115):-.125,(115,57):.0625}.get((i,j),0.))
def pair(x):return tuple(map(F,x))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):
 z=[a*b for a in x for b in y];return min(z),max(z)
def scale(x,a):return mul(x,(F(a),F(a)))
def minus(x,y):return add(x,(-y[1],-y[0]))
records=[]
for col in range(2):
 d=pair(t['derivative'][col]);s=pair(t['raw_square'][col]);pv=[pair(t['v'][i][col]) for i in (57,115)];z=[pair(t['z'][i][col]) for i in (57,115)];dv=[mul(d,x) for x in pv];w=[minus(x,y) for x,y in zip(dv,z)]
 for label,base,source,projection in [('preconditioned_column_squares',s,pv,pv),('defect_column_squares',mul(s,mul(d,d)),w,dv)]:
  low=[add(scale(source[0],F(1,4)),scale(source[1],F(-1,8))),add(scale(source[0],F(1,16)),scale(source[1],F(1,4)))]
  total=base
  for k,i in enumerate((57,115)):
   total=add(total,scale(mul(low[k],projection[k]),2));total=add(total,mul(low[k],mul(pair(t['gram'][i][i]),low[k])))
  expected=(max(F(0),total[0]),total[1]);observed=pair(v[label][col]);assert observed[0]<=expected[0]<=expected[1]<=observed[1]
  records.append(dict(input_column=t['columns'][col],quantity=label,exact_sparse_polynomial_contained=True,interval_width=float(observed[1]-observed[0]),relative_width_descriptive=float((observed[1]-observed[0])/max(abs(observed[0]),abs(observed[1]))) if any(observed) else 0.))
check_pins(m)
out=dict(scope='Two complete LEFT column interval arithmetic with fixed diagnostic K only',manifest=identity(mp),receipt=identity(receipt),charge=identity(R/'projected_inverse_tile001_terminal_accounting.json'),raw_output=identity(rawpath),input_tile=m['tile'],checks=records,all_four_exact_interval_controls_pass=True,full_input_coverage=False,right_orientation_checked=False,material_inverse_selected=False,full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,helper_wall_s=v['helper_wall_s'],helper_process_peak_rss_bytes=v['process_peak_rss_bytes'],guard_wall_s=r['wall_s'],guard_peak_process_rss_bytes=r['max_individual_descendant_rss_bytes'],readback_cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
path=R/'projected_inverse_tile001_result.json';assert not path.exists();path.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps(out,indent=2))
```
