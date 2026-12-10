# Prospective independent direct-basis replay

Main exactinteger audit finished22.52s/45350912B/zero swaps; handle48326 terminal0.
Selected late norms stay finite and near1; lastdirection squared norms1.0179/
1.0803, not an intrinsic1e18scale. Independently replay ALL10selected norms with
array-based reader and Fraction-per-product, distinct from struct/integer main.
All exact rational sums must match. Before/after all frozen pins and result/
recipe hashes. No Gram/eigenvalue/rank or inverse acceptance from norms alone.
One saved process, forecast<180s/<64MiB. Public byteverify before execution.
No production changes/newkernels/receipts/cap changes/unrelated app changes.

```python
from array import array
from fractions import Fraction as F
from pathlib import Path
import json,sys,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R));from inverse_material_run import identity,check_pins
start=time.perf_counter();v=json.loads((R/'direct_basis001_validation_manifest.json').read_text());assert v['recipe']==identity(__file__);rp=R/'direct_basis001_result.json';assert v['result']==identity(rp);r=json.loads(rp.read_text());a=json.loads((R/'direct_basis001_manifest.json').read_text());check_pins(a)
screen=json.loads((R/'basis_expansion_screen001_result.json').read_text());m=json.loads((R/'joint_projected_full001_manifest.json').read_text());rm=json.loads((R/'temperature_block_resolvent001_manifest.json').read_text());n=sum(m['counts']);rank=m['rank'];checked=0
with Path(rm['upath']).open('rb') as u:
 for side,count in enumerate(m['counts']):
  first=0 if side==0 else m['counts'][0];record=r['rows'][side];full=next(c for c in screen['blocks'][side]['candidates'] if c['width']==58)['transform_rows'];chosen=[x['direction']-1 for x in record['directions']];cs=[[F(row[j]) for row in full] for j in chosen];sums=[F(0)]*len(chosen)
  for pos in range(first,first+count,256):
   width=min(256,first+count-pos);columns=[]
   for k in range(rank):
    u.seek(8*(k*n+pos));col=array('d');col.fromfile(u,width);columns.append(col)
   for j in range(width):
    uv=[F(c[j]) for c in columns]
    for k,coeff in enumerate(cs):
     z=sum((x*y for x,y in zip(uv,coeff)),F(0));sums[k]+=z*z
  for total,expected in zip(sums,record['directions']):
   q=expected['exact_square'];assert total==F(int(q['numerator']),int(q['denominator'])) and float(total)==expected['nearest_float'];checked+=1
check_pins(a);assert v['result']==identity(rp) and v['recipe']==identity(__file__)
out=dict(result=identity(rp),all_selected_directions_independent_fraction_replay=True,checked_norms=checked,gram_positive_definite_certified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True));p=R/'direct_basis001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
```
