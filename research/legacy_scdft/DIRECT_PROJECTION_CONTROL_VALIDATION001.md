# Independent direct-projection validation

Reconstruct exact stored-kernel A with weight bounds what/(1+epsilon) through what/(1-epsilon) and exact rational 1+Z. Round entries outward; require containment in primary uniform entry bound. Separate sign-based product extrema and sums must fit primary final interval. Shared qualified formed-basis parent and original relative-weight premise remain explicit. Two columns only, no kernel/helper/guard call. Forecast <60s/<64MiB, extra unguarded cost.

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
    if zlo>=0:
     lower=zlo*al if al>=0 else zhi*al;upper=zhi*ah if ah>=0 else zlo*ah
    elif zhi<=0:
     lower=zlo*ah if ah>=0 else zhi*ah;upper=zhi*al if al<=0 else zlo*al
    else:
     lower=min(zlo*ah,zhi*al);upper=max(zlo*al,zhi*ah)
    lo+=lower;hi+=upper
 dl,dh=Q(derivatives[index]),Q(derivatives[n+index]);assert dl>=0
 lower=lo*(dl if lo>=0 else dh);upper=hi*(dh if hi>=0 else dl);outer=list(map(Q,rec['direct_interval']));assert outer[0]<=lower<=upper<=outer[1]
 records.append(dict(index=index,direction=58,complete_output_states=count,independent_interval=[roundout(lower,False),roundout(upper,True)],contained_in_primary=True))
assert check_pins(m)==pins
out=dict(parent=identity(R/'direct_projection_control001_result.json'),records=records,independent_exact_kernel_weight_denominator_reconstruction=True,independent_signed_endpoint_summation=True,shared_formed_basis_parent=True,full_input_coverage=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_projection_control001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
