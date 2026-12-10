# Corrected independent direct-projection validation

Review found a sign-branch bug in validation001: for a nonpositive basis interval and negative A lower endpoint, the upper product uses the more negative basis endpoint. The previous branch selected the other endpoint and could underbound. Its terminal PASS is rejected; preserve that attempt and charge10.57s/63111168B/zero swaps. The primary four-corner interval algorithm was unaffected.

Fix only this endpoint selection and factor the sign algebra for36 exact signed/zero/crossing quadrant regressions against four-corner extrema. Then repeat the two-column independent exact-normalization replay to fresh validation_v2 output. This is the smallest correction; no production source/accepted parent changed, no fallback or kernel regeneration. Same <60s/<64MiB forecast, extra cost, public recipe byte verification first.

```python
from pathlib import Path
from fractions import Fraction as Q
import sys,json,time,resource,struct,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from block_factor_readback import vector
start=time.perf_counter();m=json.loads((R/'direct_projection_control001_manifest.json').read_text());pins=check_pins(m);data=json.loads((R/'expanded_moment_full001_manifest.json').read_text());result=json.loads((R/'direct_projection_control001_result.json').read_text());gram=json.loads((R/'direct_gram001_result.json').read_text());left,right=data['counts'];n=left+right;r=data['rank'];root=Path(data['paths']['g']).parent
state=vector(data['paths']['state'],5*n);weights=vector(root/'cross-weights.bin',n);derivatives=vector(data['paths']['derivative'],2*n);epsilon=Q(data['weight_error']);records=[]
def roundout(x,up):
 f=float(x)
 if (up and Q(f)<x) or (not up and Q(f)>x):f=math.nextafter(f,math.inf if up else -math.inf)
 return f
def signed_product(zlo,zhi,al,ah):
 if zlo>=0:
  return (zlo*al if al>=0 else zhi*al, zhi*ah if ah>=0 else zlo*ah)
 if zhi<=0:
  return (zlo*ah if ah>=0 else zhi*ah, zlo*al if al<=0 else zhi*al)
 return min(zlo*ah,zhi*al),max(zlo*al,zhi*ah)
regressions=0
for a in ((-3,-1),(-2,0),(-2,3),(0,0),(0,2),(1,4)):
 for b in ((-4,-1),(-2,0),(-2,3),(0,0),(0,2),(1,3)):
  products=[Q(x)*Q(y) for x in a for y in b]
  assert signed_product(*map(Q,a),*map(Q,b))==(min(products),max(products))
  regressions+=1
for rec in result['records']:
 index=rec['index'];side=rec['input_side']-1;count=right if side==0 else left;offset=left if side==0 else 0;assert rec['complete_output_states']==count
 path=root/('cross-kernel-1.bin' if side==0 else 'cross-right-kernels.bin')
 with path.open('rb') as f:f.seek(8*right*32 if side==0 else 0);kernel=struct.unpack('<'+'d'*count,f.read(8*count))
 wlo=Q(weights[index])/(1+epsilon);whi=Q(weights[index])/(1-epsilon);lo=hi=Q(0)
 with Path(gram['formed']['path']).open('rb') as f:
  f.seek(offset*r*16)
  for first in range(0,count,128):
   width=min(128,count-first);chunk=f.read(width*r*16);assert len(chunk)==width*r*16
   for j in range(width):
    k=first+j;i=offset+k;zlo,zhi=map(Q,struct.unpack_from('<dd',chunk,j*r*16+(r-1)*16));denom=1+Q(state[3*n+i]);assert denom>0
    aends=[-Q(kernel[k])*w/denom for w in (wlo,whi)];al,ah=Q(roundout(min(aends),False)),Q(roundout(max(aends),True));native=-kernel[k]*weights[index]/(1.+state[3*n+i]);err=Q(rec['normalization_entry_error_upper']);assert Q(native)-err<=al<=ah<=Q(native)+err
    # Independently choose extrema by sign instead of four-product min/max.
    lower,upper=signed_product(zlo,zhi,al,ah)
    lo+=lower;hi+=upper
 dl,dh=Q(derivatives[index]),Q(derivatives[n+index]);assert dl>=0
 lower=lo*(dl if lo>=0 else dh);upper=hi*(dh if hi>=0 else dl);outer=list(map(Q,rec['direct_interval']));assert outer[0]<=lower<=upper<=outer[1]
 records.append(dict(index=index,direction=58,complete_output_states=count,independent_interval=[roundout(lower,False),roundout(upper,True)],contained_in_primary=True))
assert check_pins(m)==pins
out=dict(parent=identity(R/'direct_projection_control001_result.json'),records=records,independent_exact_kernel_weight_denominator_reconstruction=True,independent_signed_endpoint_summation=True,shared_formed_basis_parent=True,signed_product_regressions=regressions,supersedes_rejected_validation001=True,full_input_coverage=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_projection_control001_validation_v2.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
