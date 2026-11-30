# Independent original-column controls001

Prospective saved analysis before using the prepared material intervals. For
LEFT columns0/63 reconstruct all67940 native A entries from retained plane2
kernels, LEFT thermal weights and RIGHT stored Z. Independently sum exact
rational point-center products for directions0/28/57, and exact A squares.
Enclose true formed-point/exact-normalization targets by termwise formation
and normalization radii; demand the resulting intervals lie inside prepared
projection/square intervals. Use no native projection reduction and no interval
projection helper. This covers six full-output projections and two squares,
not every basis direction or either complete input orientation. Accepted point
formation premises are inherited; source U*S is not freshly regenerated.

Forecast<90s/<96MiB extra saved analysis; one process, no native call or guard,
no cap increase/build/coefficient selection. Stream three point vectors in small
chunks; leave Brave/Docker/OrbStack and unrelated processes untouched. Publish
and download-byte-verify exact recipe before execution. Any failed containment
is a failed experiment, preserve it and investigate before material use. These
controls establish neither inverse quality, a full norm, nor physical response.

```python
import array,hashlib,json,math,resource,struct,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
start=time.perf_counter();out=R/'projected_inverse_inputs001_exact_controls.json';assert not out.exists()
x=json.loads((R/'projected_inverse_inputs001_result.json').read_text())
assert identity(x['tile']['path'])==x['tile']
for item in x['source_inputs']:assert identity(item['path'])==item
m,r,pins=accepted(R/'direct_projection_pilot001_manifest.json',R/'direct_projection_pilot001_result.json','material','native-direct-pilot-readback.json')
assert r['independent_persisted_recheck'] and r['measured']['left_complete_columns']==64
assert not r['measured']['right_input_columns_complete'] and m['counts']==[66867,67940] and m['rank']==58
p=json.loads((R/'basis_point_full001_result.json').read_text());a=json.loads((R/'a_curvature_budget001_result.json').read_text());tile=json.loads(Path(x['tile']['path']).read_text())
assert tile['columns']==[0,63] and a['state']==identity(m['statepath'])
left,right=m['counts'];n=left+right;native=Path(m['cwd']);directions=[0,28,57]
def read_values(path,offset,count):
 with Path(path).open('rb') as f:f.seek(8*offset);data=f.read(8*count)
 assert len(data)==8*count
 return struct.unpack('<'+str(count)+'d',data)
Z=read_values(m['statepath'],3*n+left,right)
# Retain three direction vectors, not the whole58-direction point array.
points=[array.array('d') for _ in directions]
with Path(p['points']['path']).open('rb') as f:
 f.seek(8*58*left)
 for first in range(0,right,512):
  count=min(512,right-first);data=f.read(8*58*count);assert len(data)==8*58*count
  for k,i in enumerate(directions):points[k].extend(struct.unpack_from('<d',data,8*(58*j+i))[0] for j in range(count))
records=[]
for colindex,j in enumerate(tile['columns']):
 kernel=read_values(native/f'direct-kernel-{j//32+1}.bin',(32+j%32)*right,right)
 weight=read_values(native/'direct-weights.bin',j,1)[0]
 native_a=[-k*weight/(1+z) for k,z in zip(kernel,Z)]
 assert all(map(math.isfinite,native_a))
 maximum=max(map(abs,native_a));assert maximum==read_values(native/'direct-amax.bin',j,1)[0]
 # Independent exact rational normalization-radius formula, without entry_error.
 u=F(1,2**53);eta=F(1,2**1075);q=F(a['minimum_stored_Z_denominator_lower']);eps=F(a['relative_thermal_weight_error_upper']);gamma=3*u/(1-3*u)
 alpha=eta*((1+u)/(q*(1-u))+1);relative=eps/(1-eps)
 ae=((gamma+relative)*F(maximum)+(1+relative)*alpha)/(1-gamma)
 aa=[F(value) for value in native_a];absolute_sum=sum(map(abs,aa),F(0));square=sum((value*value for value in aa),F(0));sr=2*ae*absolute_sum+right*ae*ae
 lo,hi=map(F,tile['raw_square'][colindex]);assert lo<=max(F(0),square-sr)<=square+sr<=hi
 for k,direction in enumerate(directions):
  pp=[F(value) for value in points[k]];pe=F(p['blocks'][1]['formation_error_maxima'][direction]);center=sum((v*w for v,w in zip(pp,aa)),F(0))
  error=ae*sum(map(abs,pp),F(0))+pe*absolute_sum+right*pe*ae
  lo,hi=map(F,tile['v'][58+direction][colindex]);assert lo<=center-error<=center+error<=hi
  records.append(dict(input_column=j,basis_direction=58+direction,exact_center_and_formation_normalization_radius_contained=True,full_output_states=right))
check_pins(dict(files=list(pins.values())))
assert identity(x['tile']['path'])==x['tile']
result=dict(scope='Selected complete LEFT original-kernel exact rational projection/square controls; not full input coverage',tile=x['tile'],input_preparation=identity(R/'projected_inverse_inputs001_result.json'),recipe=identity(R/'PROJECTED_INVERSE_COLUMN_CONTROLS_ADMISSION001.md'),controls=records,exact_column_square_controls=2,all_six_projection_controls_pass=True,native_projection_reduction_not_called=True,interval_projection_helper_not_called=True,point_formation_scope_inherited_not_recomputed=True,full_Gram_recomputed=False,kernel_construction_error_enclosed=False,new_native_calls=0,material_inverse_evaluated=False,conditioned_equilibrium_verified=False,physical_response_verified=False,checked_parent_bindings=len(pins),cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
