# Direct late-direction retained-kernel control

Two complete retained columns only: L0 and R0 (global66867), direction58. Stream qualified direct formed-basis intervals; reconstruct native A from retained correct kernel plane, weights and stored Z. Enclose exact-normalized stored-kernel A using existing entry_error and same count/weight/denominator context. Exact rational endpoint products, separate dyadic integer accumulation, midpoint/radius containment checks and native maximum equality. Require intersection with prior qualified boxes. This is not full-input coverage or a material norm. No source edits, physical kernels, native helpers, guard allocation or cap increase. Forecast <60s/<64MiB; extra unguarded cost. Public manifest/recipe byte verification before execution.

```python
from pathlib import Path
from fractions import Fraction as F
import sys,json,time,resource,struct,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from inverse_moment_full import prepare,inputs
from block_factor_readback import vector
from stored_kernel_normalization_error import entry_error
from block_frobenius_enclosure import outward
start=time.perf_counter();mp=R/'direct_projection_control001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__)
data=json.loads((R/'expanded_moment_full001_manifest.json').read_text());parent=json.loads((R/'direct_gram001_result.json').read_text());prepared=prepare(data);left,right=data['counts'];n=left+right;rank=data['rank'];assert rank==58
state=vector(data['paths']['state'],5*n);weights=vector(Path(data['paths']['g']).parent/'cross-weights.bin',n);root=Path(data['paths']['g']).parent;records=[]
def integer_add(total,power,x):
 a,b=x.as_integer_ratio();p=b.bit_length()-1;assert b==1<<p
 if p>power:total<<=p-power;power=p
 return total+(a<<(power-p)),power
for side,count,offset,index in ((0,right,left,0),(1,left,0,left)):
 g,raw,u,d=inputs(data,prepared,side,index,index+1);maximum=vector(data['paths']['amax'],n)[index];bound=F(entry_error(maximum,prepared[1][1-side]['denominator_min'],data['weight_error']))
 path=root/('cross-kernel-1.bin' if side==0 else 'cross-right-kernels.bin');kernel_offset=8*right*32 if side==0 else 0
 with path.open('rb') as f:f.seek(kernel_offset);kernels=struct.unpack('<'+'d'*count,f.read(8*count))
 low=F(0);high=F(0);il=ih=pl=ph=0;amax=0.;samples=[]
 with Path(parent['formed']['path']).open('rb') as f:
  f.seek(offset*rank*16)
  for first in range(0,count,128):
   width=min(128,count-first);chunk=f.read(width*rank*16);assert len(chunk)==width*rank*16
   for j in range(width):
    local=first+j;i=offset+local;zl,zh=map(F,struct.unpack_from('<dd',chunk,j*rank*16+(rank-1)*16));a=-kernels[local]*weights[index]/(1.+state[3*n+i]);assert math.isfinite(a);amax=max(amax,abs(a));al,ah=F(a)-bound,F(a)+bound
    products=[zl*al,zl*ah,zh*al,zh*ah];lo,hi=min(products),max(products);low+=lo;high+=hi
    # Distinct midpoint/radius algebra and dyadic integer accumulation.
    zc,zr=(zl+zh)/2,(zh-zl)/2;ac,ar=F(a),bound
    mids=[zc*ac-zr*ac,zc*ac+zr*ac];lower=min(mids)-max(abs(zl),abs(zh))*ar;upper=max(mids)+max(abs(zl),abs(zh))*ar
    # This symmetric radius formula can overbound when z spans zero; require containment.
    assert lower<=lo<=hi<=upper
    il,pl=integer_add(il,pl,lo);ih,ph=integer_add(ih,ph,hi)
    if local in (0,count-1):samples.append(dict(local=local,a=a,z_interval=[float(zl),float(zh)]))
 assert amax==maximum and F(il,1<<pl)==low and F(ih,1<<ph)==high
 products=[v*F(x) for v in (low,high) for x in d[0]];lo,hi=min(products),max(products)
 original=next(r for r in json.loads((R/'projection_screen001_result.json').read_text())['records'] if r['index']==index)['rows'][-1];old=list(map(F,original['projected_interval']));assert max(lo,old[0])<=min(hi,old[1])
 records.append(dict(input_side=side+1,index=index,direction=58,complete_output_states=count,normalization_entry_error_upper=float(bound),direct_interval=[outward(lo,False),outward(hi,True)],direct_width_upper=outward(hi-lo,True),old_interval=original['projected_interval'],contains_zero=lo<=0<=hi,integer_sum_replay_matches=True,samples=samples))
assert check_pins(m)==pins
out=dict(manifest=identity(mp),records=records,checked_input_identities=len(pins),new_physical_kernel_calls=0,new_native_helper_calls=0,full_input_coverage=False,conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_projection_control001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
