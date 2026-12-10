# Prospective full-basis saved-projection screen

Before another moment pass, trace whether saved G=U^T A boxes remain useful
under the full58transform S. Existing96familyfloor is unchanged; the newly
positive116basis does not imply useful projection enclosures. Test the FIRST,
MIDDLE and LAST source column of each side, all58opposite output directions.
Use existing qualified inverse_moment_full.prepare/inputs to preserve original
count/maxima/normalization/true-derivative contexts; no new physical kernels.

Compute exact interval S^T G followed by D; this is a rigorous application of
the existing marginal boxes, not a point-center accuracy assumption. Also use
Cauchy-Schwarz |z^T A_col D|²<=Gram_jj*(A_col square upper)*max|D|² with the
new qualified exact stored-basis Gram and SAMEcolumn-square context. Intersect
these two independently justified enclosures. This can expose amplification
without claiming actual operator failure. An empty intersection must stop for
context investigation. Six columns cannot establish a full-space norm.

Record all intervals/selected-direction comparisons, pin before/after, forecast
<30s/<64MiB. One saved-data process, no native helper calls/guard/cap increase.
Runtime readers match sourceb7298cd/CI46429703286SUCCESS; no production changes.
Public recipe/manifest byteverification before execution, independent exact
projection/Gram/Cauchy endpoint checks before adopting findings. Nativeledger
346receipts/41616.82373191463/cap42000 unchanged. Brave/Docker/OrbStack untouched.

```python
from pathlib import Path
from fractions import Fraction as F
import json,sys,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from inverse_moment_full import prepare,inputs
from block_frobenius_enclosure import add,multiply,interval,outward,sqrt_upper
start=time.perf_counter();mp=R/'projection_screen001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__)
data=json.loads((R/'expanded_moment_full001_manifest.json').read_text());basis=json.loads((R/'basis_expansion_screen001_result.json').read_text());gram=json.loads((R/'direct_gram001_result.json').read_text());cert=json.loads((R/'direct_gram001_spectral_validation.json').read_text());assert cert['full_basis_gram_positive'] and cert['parent']==identity(R/'direct_gram001_result.json')
prepared=prepare(data);left,right=data['counts'];counts=[left,right];rank=data['rank'];records=[]
for side,count in enumerate(counts):
 offset=0 if side==0 else left;output=1-side;transform=next(c for c in basis['blocks'][output]['candidates'] if c['width']==58)['transform_rows']
 for index in (offset,offset+count//2,offset+count-1):
  g,raw,u,d=inputs(data,prepared,side,index,index+1);rows=[]
  for j in range(rank):
   value=(F(0),F(0))
   for k in range(rank):value=add(value,multiply((F(transform[k][j]),F(transform[k][j])),interval(g[k][0])))
   value=multiply(value,interval(d[0]));norm2=F(gram['raw']['blocks'][output]['gram_intervals'][j][j][1]);ds=max(abs(F(d[0][0])),abs(F(d[0][1])))
   square=norm2*F(raw[0][1])*ds*ds;assert square>=0;cap=sqrt_upper(outward(square,True));tight=(max(value[0],-F(cap)),min(value[1],F(cap)));assert tight[0]<=tight[1]
   rows.append(dict(direction=j+1,projected_interval=[outward(value[0],False),outward(value[1],True)],independent_box_width_upper=outward(value[1]-value[0],True),cauchy_absolute_upper=cap,intersected_interval=[outward(tight[0],False),outward(tight[1],True)],intersected_contains_zero=tight[0]<=0<=tight[1]))
  records.append(dict(input_side=side+1,output_side=output+1,index=index,derivative_interval=d[0],column_square_upper=raw[0][1],rows=rows))
assert check_pins(m)==pins and m['recipe']==identity(__file__)
out=dict(manifest=identity(mp),records=records,checked_input_identities=len(pins),scope='Six declared source columns only. Exact interval application of stored S to qualified G boxes, then derivative interval. Cauchy cap uses independently qualified exact-basis Gram diagonal and same A column-square bound. No sampled result is a full operator upper or lower bound.',new_kernel_calls=0,full_input_coverage=False,conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'projection_screen001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(cost=out['cost'],rows=[dict(input_side=r['input_side'],index=r['index'],directions=[x for x in r['rows'] if x['direction'] in (16,48,49,56,57,58)]) for r in records]),indent=2))
```
