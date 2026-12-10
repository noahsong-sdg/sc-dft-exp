# Prospective independent metric replay

Main saved audit finished24.34s/44646400B/zero swaps, handle62298 terminal0.
Its first norm-square lower61.51647 excludes this candidate. Independently
verify BEFORE adoption/public scientific result with struct-based tiled reader
and exact integer superaccumulator for U*S, distinct from Fraction-per-product
main implementation. Full numerator/denominator/unweighted Gram sums must match;
exact rational inequality norm>7.8 required. Rebind accepted parent/input hashes
before/after; no new kernels or production source edits. Forecast<120s/<96MiB.
Download-byte verify this recipe/manifest before execution.

```python
import json,math,struct,sys,time,resource
from pathlib import Path
from fractions import Fraction as F
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward
start=time.perf_counter();vp=R/'state_metric001_validation_manifest.json';v=json.loads(vp.read_text());assert v['recipe']==identity(__file__)
rp=R/'state_metric001_result.json';r=json.loads(rp.read_text());assert v['result']==identity(rp)
a=json.loads((R/'state_metric001_manifest.json').read_text());m=json.loads(Path(a['parent_manifest']['path']).read_text());rm=json.loads((R/'temperature_block_resolvent001_manifest.json').read_text());pins={p['path']:p for p in m['files']};up=Path(rm['upath']);sp=Path(m['paths']['state']);yp=Path(m['cwd'])/'projected-columns.bin'
inputs=[a['parent_manifest'],a['parent'],a['state'],pins[str(up)],identity(yp)]
assert inputs[-1]==json.loads(Path(a['parent']['path']).read_text())['outputs']['projected-columns.bin']
for p in inputs:assert identity(p['path'])==p
left,right=m['counts'];n=left+right;rank=m['rank'];payload=sp.read_bytes();state=struct.unpack('<'+str(5*n)+'d',payload);del payload
h=[]
for j in range(n):
 x=abs(state[n+j]);w=a['beta']/4 if x==0 else math.tanh(a['beta']*x/2)/(2*x)
 h.append((1+state[3*n+j])*state[2*n+j]*state[4*n+j]*w)
assert [min(h),max(h)]==r['metric_range'] and all(math.isfinite(x) and x>0 for x in h)
del state
nums=[F(0),F(0)];dens=[F(0),F(0)];unweighted=[F(0),F(0)];rows=r['selected_output_rows']
coeff=[[row[rows[s]-16*s].as_integer_ratio() for row in m['transforms'][s]] for s in (0,1)]
with yp.open('rb') as f,up.open('rb') as u:
 for first in range(0,n,128):
  width=min(128,n-first);ys=f.read(512*width);cols=[]
  for k in range(rank):u.seek(8*(k*n+first));cols.append(u.read(8*width))
  for j in range(width):
   index=first+j;s=0 if index<left else 1;integer=0;exponent=0
   for k in range(rank):
    un,ud=struct.unpack_from('<d',cols[k],8*j)[0].as_integer_ratio();sn,sd=coeff[s][k];e=(ud*sd).bit_length()-1;term=un*sn
    if e>exponent:integer<<=e-exponent;exponent=e
    integer+=term<<(exponent-e)
   z=F(integer,1<<exponent);unweighted[s]+=z*z;dens[s]+=F(outward(z*z/F(h[index]),True))
   for side,row in enumerate(rows):
    lo,hi=struct.unpack_from('<dd',ys,512*j+16*row);assert math.isfinite(lo) and math.isfinite(hi) and lo<=hi
    low=F(0) if lo<=0<=hi else F(min(abs(lo),abs(hi)))**2;nums[side]+=F(outward(low/F(h[index]),False))
 assert not f.read(1)
def rat(x):return F(int(x['numerator']),int(x['denominator']))
assert nums==[rat(x) for x in r['weighted_projected_row_energy_lower']]
assert dens==[rat(x) for x in r['weighted_dual_row_energy_upper']]
assert unweighted==[rat(x) for x in r['unweighted_basis_row_exact_square']]
assert all(F(x)<=num/den for x,num,den in zip(r['operator_norm_square_lower'],nums,dens))
assert r['this_metric_excluded']==any(x>y for x,y in zip(nums,dens)) and nums[0]>F(78,10)**2*dens[0]
for p in inputs:assert identity(p['path'])==p
assert v['recipe']==identity(__file__) and v['result']==identity(rp)
out=dict(result=identity(rp),independent_struct_reader_integer_superaccumulator_full_replay=True,exact_norm_exceeds_78_over_10=True,scope='This fixed Bnew and exact chosen positive state metric only; no general metric or physical nonexistence claim',cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'state_metric001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
```
