# Saved complete-column input preparation001

Prospective saved analysis, not a material native pilot or inverse acceptance.
Prepare LEFT columns0 and63 only, each complete over67940RIGHT outputs. Bind
accepted direct/full parents, qualified point serialization/formation and Gram,
true occupation derivative and complete A-square payloads at the same2K state.
Use stream reads rather than loading whole point/projection arrays. Produce a
local tile with interval inputs and public provenance/cost summary only; do not
redistribute microscopic entries. Formation, reduction and stored-kernel
normalization bounds are explicit. Kernel construction and physical errors
remain outside this scope. No K is selected or evaluated, no norm/root inferred.

Forecast<60s/<128MiB extra saved analysis; no native call, guard charge, build,
cap increase, or change to any accepted scientific input. Publish/download-byte
verify this exact recipe before execution. Failure preserves partial evidence.
The later material interval pilot still requires separate admission, source
qualification, whole-run guard, charge-before-readback and independent controls.

```python
import json,struct,sys,time,resource
from pathlib import Path
from fractions import Fraction as F
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from joint_summary_tile_enclosure import coefficients
from stored_kernel_normalization_error import entry_error
from block_frobenius_enclosure import outward
start=time.perf_counter();root=R/'raw/projected-inverse-inputs-001';assert not root.exists()
m,r,pins=accepted(R/'direct_projection_pilot001_manifest.json',R/'direct_projection_pilot001_result.json','material','native-direct-pilot-readback.json')
fm,fr,fp=accepted(R/'native_joint_full001_manifest.json',R/'native_joint_full001_result.json','material','native-joint-full-readback.json')
for k,v in fp.items():assert k not in pins or pins[k]==v;pins[k]=v
assert r['independent_persisted_recheck'] and fr['independent_persisted_recheck']
assert r['measured']['left_complete_columns']==64 and not r['measured']['right_input_columns_complete']
assert all(m[k]==fm[k] for k in ('counts','rank','beta','statepath','meta'))
assert m['counts']==[66867,67940] and m['rank']==58
names=['basis_point_full001_result.json','basis_point_full001_validation.json','direct_gram001_result.json','occupation_derivative_input001_result.json','a_curvature_budget001_result.json']
p, pv, h, d, a=[json.loads((R/name).read_text()) for name in names]
assert p['counts']==m['counts'] and pv['parent']==identity(R/names[0]) and pv['points']==p['points']
assert pv['all_entries_checked']==58*sum(m['counts']) and pv['serialization_midpoints_global_maxima_and_minimal_outward_errors_pass']
assert d['inputs'][0]==a['state']==identity(m['statepath'])
assert d['counts']==a['counts']==m['counts'] and d['beta']==a['beta']==m['beta']
for obj in (p['points'],d['payload'],a['payload']):assert identity(obj['path'])==obj
assert h['persisted_full_covariance_replay_matches'] and h['raw']['blocks'][0]['states']==66867 and h['raw']['blocks'][1]['states']==67940
# These identities retain the accepted Gram formation lineage for a later owner.
extra=[R/name for name in names]+[Path(p['points']['path']),Path(d['payload']['path']),Path(a['payload']['path']),R/'PROJECTED_INVERSE_INPUTS_ADMISSION001.md']
for path in extra:
 item=identity(path);assert str(path) not in pins or pins[str(path)]==item;pins[str(path)]=item
# Stream only selected entries; never materialize the 62.6MB projection/point arrays.
def read(path,index):
 with Path(path).open('rb') as f:f.seek(8*index);b=f.read(8)
 assert len(b)==8
 return struct.unpack('<d',b)[0]
n=sum(m['counts']);cols=[0,63];native=Path(m['cwd']);full=Path(fm['cwd'])
assert a['relative_thermal_weight_error_upper']==fr['measured']['native_weight_error_bound']['maximum_relative_error_upper']
coeff=coefficients(67940,p['blocks'][1]['point_maxima'],p['blocks'][1]['formation_error_maxima'])
v=[[] for _ in range(116)];z=[[] for _ in range(116)];raw=[];derivatives=[];max_width=0.
for j in cols:
 maximum=read(native/'direct-amax.bin',j)
 assert maximum==read(full/'cross-amax.bin',j)
 assert read(native/'direct-column-square.bin',j)==read(full/'cross-column-square.bin',j)
 ae=entry_error(maximum,a['minimum_stored_Z_denominator_lower'],a['relative_thermal_weight_error_upper'])
 raw.append([read(a['payload']['path'],2*j+t) for t in (0,1)])
 derivatives.append([read(d['payload']['path'],j+t*n) for t in (0,1)])
 for i in range(58):
  center=F(read(native/'direct-g.bin',58*j+i));alpha,beta,c=coeff[i];error=alpha*F(maximum)+beta*F(ae)+c
  pair=[outward(center-error,False),outward(center+error,True)];max_width=max(max_width,pair[1]-pair[0]);v[i].append([0.,0.]);v[58+i].append(pair)
  center=F(read(p['points']['path'],58*j+i));error=F(p['blocks'][0]['formation_error_maxima'][i])
  z[i].append([outward(center-error,False),outward(center+error,True)]);z[58+i].append([0.,0.])
gram=[[[0.,0.] for _ in range(116)] for _ in range(116)]
for side in range(2):
 for i,row in enumerate(h['raw']['blocks'][side]['gram_intervals']):
  for j,pair in enumerate(row):gram[58*side+i][58*side+j]=pair
check_pins(dict(files=list(pins.values())))
root.mkdir();tile=root/'column-inputs.json';tile.write_text(json.dumps(dict(columns=cols,v=v,z=z,gram=gram,raw_square=raw,derivative=derivatives),allow_nan=False)+'\n')
result=dict(scope='Saved complete LEFT-column input preparation only; no inverse or norm evaluated',columns=cols,full_output_states_per_column=67940,right_orientation_prepared=False,source_inputs=[identity(path) for path in extra],tile=identity(tile),checked_bindings=len(pins),maximum_projection_interval_width=max_width,new_native_calls=0,material_pilot_admitted=False,conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
(R/'projected_inverse_inputs001_result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
