# Complete saved-G tail20 energy bound001

Prospective saved analysis: all134807columns/bothorientations, ten missing
whitened directions per output side. Compute exact rational S*Q coefficients
from qualified fixed binary64 transforms. Original G encloses exact stored
U^T A under its qualified reduction/normalization premises. Precombine those
radii through absolute exact coefficients. Explicitly bound coefficient rounding
and116 sequential binary64 product/add operations; no FMA/overflow/excess
precision assumed. All positive radius operations round toward+infinity with
nextafter. Square each absolute projection upper times trueD upper, then sum
those binary64 uppers exactly as rational numbers. No midpoint-as-proof step.
Forty first/last-column exact controls independently compare the full original-G
interval linear expression against the fast bound. Both complete orientations,
unchanged pins and independently persisted replay are required before acceptance.

Use a streaming256column buffer and small vectors/matrices, forecast<120s/
128MiB additional saved work; no nativecall/guard/build/cap increase, no K fit.
Publish/download-byte-verify this recipe BEFORE execution. Preserve failures.
A floor>=1 excludes ONLY this basis family's Frobenius certificate; a weaker
floor is inconclusive. No operator-norm/root/physical conclusion is permitted.
Brave/Docker/OrbStack/unrelated processes untouched. Scientificgoal incomplete.

No execution of the earlier draft occurred. Before launch, replace float pow2
with explicit multiplication so the positive-operation outward rounding argument
uses only the declared binary64 multiply/add operations.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from joint_summary_tile_enclosure import coefficients
from stored_kernel_normalization_error import entry_error
from block_frobenius_enclosure import outward
start=time.perf_counter();out=R/'full_basis_tail001_result.json';assert not out.exists()
m,r,pins=accepted(R/'expanded_moment_full001_manifest.json',R/'expanded_moment_full001_result.json','moment','inverse-moment-readback.json')
assert r['independent_persisted_recheck'] and r['full_input_coverage'] and r['independent_persisted_column_checks']==134807
assert m['counts']==[66867,67940] and m['rank']==58
x=json.loads((R/'full_basis_gate001_result.json').read_text());validation=json.loads((R/'full_basis_gate001_validation.json').read_text());assert validation['parent']==identity(R/'full_basis_gate001_result.json') and validation['exact_threshold_witness_conservative']
for item in x['inputs']:assert identity(item['path'])==item
assert identity(x['transform_payload']['path'])==x['transform_payload']
transforms=json.loads(Path(x['transform_payload']['path']).read_text());screen=json.loads(Path(m['screen_result']).read_text());S=[next(c['transform_rows'] for c in b['candidates'] if c['width']==58) for b in screen['blocks']];del screen
h=json.loads((R/'direct_gram001_result.json').read_text());gm=json.loads((R/'direct_gram001_manifest.json').read_text());assert h['manifest']==identity(R/'direct_gram001_manifest.json') and gm['upath']==m['upath'] and gm['counts']==m['counts'] and gm['screen']==m['screen_result']
a=json.loads((R/'a_curvature_budget001_result.json').read_text());assert a['state']==identity(m['paths']['state']) and a['relative_thermal_weight_error_upper']==m['weight_error']
assert a['counts']==m['counts']
def read_vector(path,count):
 v=array.array('d')
 with Path(path).open('rb') as f:v.fromfile(f,count)
 assert Path(path).stat().st_size==8*count and all(map(math.isfinite,v));return v
n=sum(m['counts']);D=read_vector(m['paths']['derivative'],2*n);amax=read_vector(m['paths']['amax'],n)
assert min(amax)>=0 and all(0<=D[j]<=D[n+j]<=1 for j in range(n))
u=F(1,2**53);operations=116;gamma=operations*u/(1-operations*u);underflow=F(operations,2**1075)/(1-operations*u)
def up(value):
 assert math.isfinite(value) and value>=0
 return math.nextafter(value,math.inf)
models=[]
for side in range(2):
 Q=transforms[side]['exact_binary64_upper_triangular_Q'];s=S[side];umax=read_vector(m['umax'][side],58);coef=coefficients(m['counts'][side],umax,[0.]*58);rows=[]
 for col in range(48,58):
  exact=[sum((F(s[i][k])*F(Q[k][col]) for k in range(58)),F(0)) for i in range(58)];rounded=list(map(float,exact));delta=sum((abs(t-F(c)) for t,c in zip(exact,rounded)),F(0))
  alpha=sum((abs(t)*v[0] for t,v in zip(exact,coef)),F(0));beta=sum((abs(t)*v[1] for t,v in zip(exact,coef)),F(0));constant=sum((abs(t)*v[2] for t,v in zip(exact,coef)),F(0))+underflow
  round_coefficient=delta+gamma*58*max(map(lambda c:abs(F(c)),rounded))
  rows.append(dict(exact=exact,rounded=rounded,alpha=outward(alpha,True),beta=outward(beta,True),constant=outward(constant,True),round=outward(round_coefficient,True)))
 models.append((rows,coef))
blocks=[];first=0;controls=0;seen=0
with Path(m['paths']['g']).open('rb') as stream:
 assert Path(m['paths']['g']).stat().st_size==8*58*n
 for side,count in enumerate(m['counts']):
  rows,coef=models[1-side];totals=[F(0)]*10;error_totals=[F(0)]*10;max_errors=[0.]*10
  for pos in range(0,count,256):
   width=min(256,count-pos);values=array.array('d');values.fromfile(stream,58*width);assert len(values)==58*width and all(map(math.isfinite,values))
   for offset in range(width):
    j=first+pos+offset;g=values[58*offset:58*(offset+1)];maximum=max(map(abs,g));ae=entry_error(amax[j],a['minimum_stored_Z_denominator_lower'],m['weight_error'])
    for k,row in enumerate(rows):
     center=0.
     for c,value in zip(row['rounded'],g):center+=c*value
     assert math.isfinite(center)
     error=up(up(up(row['alpha']*amax[j])+up(row['beta']*ae))+up(up(row['round']*maximum)+row['constant']))
     image=up(up(abs(center)+error)*D[n+j]);top=up(image*image);totals[k]+=F(top);error_image=up(error*D[n+j]);error_totals[k]+=F(up(error_image*error_image));max_errors[k]=max(max_errors[k],error)
     if pos+offset in (0,count-1):
      exact_center=sum((t*F(v) for t,v in zip(row['exact'],g)),F(0));exact_error=sum((abs(t)*(alpha*F(amax[j])+beta*F(ae)+constant) for t,(alpha,beta,constant) in zip(row['exact'],coef)),F(0))
      assert abs(F(center)-exact_center)+exact_error<=F(error)
      assert (abs(exact_center)+exact_error)**2*F(D[n+j])**2<=F(top);controls+=1
    seen+=1
  blocks.append(dict(input_side=side,columns=count,output_basis_side=1-side,tail_direction_energy_uppers=[outward(v,True) for v in totals],tail_energy_upper=outward(sum(totals,F(0)),True),projection_error_energy_upper=outward(sum(error_totals,F(0)),True),maximum_projection_errors=max_errors))
  first+=count
 assert not stream.read(1)
assert seen==n and controls==40;check_pins(m)
tail=sum((F(b['tail_energy_upper']) for b in blocks),F(0));floor=max(F(0),F(x['complete_raw_L_square_interval'][0])-(F(x['prefix96_projected_energy_upper'])+tail)/F(x['common_transformed_Gram_lower']))
extra=[R/'full_basis_gate001_result.json',R/'full_basis_gate001_validation.json',R/'FULL_BASIS_TAIL_ADMISSION001.md',R/'a_curvature_budget001_result.json',R/'direct_gram001_manifest.json',R/'joint_summary_tile_enclosure.py',R/'stored_kernel_normalization_error.py']
result=dict(scope='Complete saved original-G bound for missing20 directions of full116basis; no new kernel',inputs=[identity(p) for p in extra],transform_payload=x['transform_payload'],blocks=blocks,complete_input_columns=seen,complete_orientations=2,tail_energy_upper=outward(tail,True),exclusion_threshold=x['strict_tail20_energy_upper_threshold_for_Frobenius_exclusion'],squared_Frobenius_lower=outward(floor,False),family_Frobenius_certificate_excluded=floor>=1,exact_original_G_control_checks=controls,exact_S_times_Q_coefficients=True,nominal_dot_roundoff_and_coefficient_rounding_enclosed=True,original_G_reduction_and_normalization_enclosed=True,kernel_construction_error_enclosed=False,operator_norm_failure_proved=False,material_inverse_selected=False,conditioned_equilibrium_verified=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
