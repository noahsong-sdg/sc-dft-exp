# Prospective direct selected-basis norm audit

The existing all58Gram interval bounds are about±1e18 after multiplication
by an ill-scaled whitening transform. Negative Gershgorin bounds do not prove
rank loss. Before collecting another Gram producer, evaluate the ACTUAL stored
transformed vectors directly. Use directions16(control),49,56,57,58 on each
side. Integer superaccumulation computes exact U*S entries, then exact squared
norm sums. Full original column-major U, actual stored transforms, no oldGram
interval multiplication. Direction16 must lie inside accepted full16Gram bound.

This tests whether near-unit whitening remains true for these selected vectors.
It is not a complete Gram/orthogonality/rank/spectrum test and cannot qualify an
inverse. If selected norms remain near one, direct transformed-Gram arithmetic
may remove interval cancellation; if huge/small, revisit factor construction
before treating oldS as whitening. No native moment action admitted.

All frozen parent/input/source identities checked before/after; no production
source change. One bounded saved-data process, forecast<120s/<64MiB, no kernels,
guard receipt/cap increase or unrelated process change. Record actual costs.
Public admission/manifest/recipe byte verification before execution.

```python
import json,struct,sys,time,resource
from pathlib import Path
from fractions import Fraction as F
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R));from inverse_material_run import identity,check_pins
start=time.perf_counter();ap=R/'direct_basis001_manifest.json';a=json.loads(ap.read_text());assert a['recipe']==identity(__file__);check_pins(a)
screen=json.loads((R/'basis_expansion_screen001_result.json').read_text());old=json.loads((R/'joint_projected_full001_manifest.json').read_text());rm=json.loads((R/'temperature_block_resolvent001_manifest.json').read_text());n=sum(old['counts']);rank=old['rank'];assert rank==58 and n==134807
rows=[]
with Path(rm['upath']).open('rb') as u:
 for side,count in enumerate(old['counts']):
  first=0 if side==0 else old['counts'][0];full=next(c for c in screen['blocks'][side]['candidates'] if c['width']==58)['transform_rows'];assert [row[:16] for row in full]==old['transforms'][side]
  chosen=[15,48,55,56,57];coeff=[[(full[k][j]).as_integer_ratio() for k in range(rank)] for j in chosen];sums=[F(0) for j in chosen]
  for pos in range(first,first+count,128):
   width=min(128,first+count-pos);cols=[]
   for k in range(rank):u.seek(8*(k*n+pos));cols.append(u.read(8*width))
   for j in range(width):
    uv=[struct.unpack_from('<d',c,8*j)[0].as_integer_ratio() for c in cols]
    for index,cs in enumerate(coeff):
     total=0;exponent=0
     for (un,ud),(sn,sd) in zip(uv,cs):
      e=(ud*sd).bit_length()-1
      if e>exponent:total<<=e-exponent;exponent=e
      total+=(un*sn)<<(exponent-e)
     sums[index]+=F(total*total,1<<(2*exponent))
  assert F(old['basis_gram_lower'])<=sums[0]<=F(old['basis_gram_upper'])
  rows.append(dict(side=side+1,directions=[dict(direction=j+1,exact_square=dict(numerator=str(s.numerator),denominator=str(s.denominator)),nearest_float=float(s)) for j,s in zip(chosen,sums)]))
check_pins(a);assert a['recipe']==identity(__file__)
out=dict(manifest=identity(ap),rows=rows,scope='Exact stored transformed-vector norms, not Gram eigenvalues/rank proof or new inverse qualification',gram_positive_definite_certified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_basis001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
