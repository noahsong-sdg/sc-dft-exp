# Prospective omitted raw support audit001

No material audit executed yet. Source/public CI and final local checks are bound
by omitted_support001_manifest.json. The copied recipes below are exact. Before
execution download this admission/manifest and accepted2K result from their public
commit; byte-compare all and compare fenced recipes to copied files. Check all
manifest pins. Run main once, then independent validator; never overwrite results.
No guard allocation/new kernels/cap increase. Full closure hashes and original
receipt/watch/output identities checked before/after. Bounded cache arrays in main
and one-cell struct reads in independent replay. A positive missing contribution
will be reported as a bound for arbitrary missing gaps, not invented gap values,
physical accuracy or a whole-response certificate. Native cached-band single
exceptions must be0 for the separate other-band source-path argument.

Commands from repo root: Python3.13 research/raw/omitted-support-audit-001/recipe.py
and Python3.13 research/raw/omitted-support-audit-001/validate.py. Entire costs
including additional replay/tests/CI/staging/model/publication remain separate
from343 terminal guarded receipts41425.66046037292/42000s.

### Main

```python
import json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity,require
from fetch_public_response_inputs import digest
from cell_moment_cache import read_pair
from omitted_moment_support import omitted_summary
from block_frobenius_enclosure import outward
start=time.perf_counter();mp=R/'omitted_support001_manifest.json';m=json.loads(mp.read_text())
pins=check_pins(m);assert m['source_ci']['conclusion']=='success' and m['source_ci']['headSha']==m['source_commit']
pm=R/'compact_response_2k001_manifest.json';pr=R/'compact_response_2k001_result.json'
parent=json.loads(pm.read_text());recorded=json.loads(pr.read_text());original=check_pins(parent)
assert len(original)==3670 and all(pins[k]==v for k,v in original.items())
root=Path(parent['cwd']);receipt=json.loads((root/'results/response/receipt.json').read_text())
assert recorded['manifest_sha256']==digest(pm) and recorded['replay_receipt']==receipt
assert recorded['replay_terminal_guard_pass'] and recorded['independent_persisted_recheck'] and recorded['checked_input_identities']==3670
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==parent['command'] and receipt['cwd']==parent['cwd']
assert receipt['guard_source_sha256']==parent['guard_source_sha256'] and receipt['continuous_deadline_s']==parent['guard_seconds']
assert 0<receipt['wall_s']<parent['guard_seconds']
assert all(0<=receipt[k]<=parent['group_rss_cap_bytes'] for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
for key in ('replay_stdout','replay_receipt_identity','replay_watch_identity'):
 assert identity(recorded[key]['path'])==recorded[key];require(pins,[recorded[key]['path']])
for path,sha in recorded['sha256'].items():
 assert digest(Path(path))==sha;require(pins,[path])
dims,p,raw,avg=read_pair(Path(parent['cache']))
assert dims==recorded['dimensions'] and p[:2]==[recorded['qnorm'],recorded['volume']]
assert recorded['beta']==parent['beta']==78943.75620101669 and parent['temperature_kelvin']==2
assert dims==[100,6,7,512,2] and parent['counts'][:2]==[66867,67940]
rows=[]
for side in range(2):
 s=omitted_summary(dims,raw,avg,side,recorded['beta'],p[1],p[0])
 retained=dims[0]*(dims[2]-dims[1]+1)*dims[3]-s['omitted_entries']
 assert retained==recorded['grids'][side]['retained_resolved_states']
 assert s['single_cell_band_pairs']==0 and recorded['omitted_native_states'][side]==24*512
 scale=abs(recorded['grids'][side]['combined_raw_second']);assert scale>0
 s.update(grid=side+1,retained_resolved_states=retained,other_band_single_states=24*512,
          observed_response_scale=scale,upper_over_observed_scale=outward(F(s['absolute_response_upper'])/F(scale),True))
 rows.append(s)
assert check_pins(m)==pins and check_pins(parent)==original
out=dict(scope='Uniform-in-missing-gaps omitted complement of exact stored raw-moment functional, not total response error',
 manifest=identity(mp),source_commit=m['source_commit'],source_ci=m['source_ci'],beta=recorded['beta'],dimensions=dims,qnorm=p[0],volume=p[1],
 grids=rows,checked_input_identities=len(pins),source_and_inputs_unchanged=True,
 cached_band_single_state_exceptions=0,other_band_single_state_selector_independence='Source path only: interpolated bands/d_et/d2_et, not symm_dosk; no new finite-Q material calculation',
 missing_gaps_assigned=False,raw_moment_construction_error_enclosed=False,conditioned_gap_error_bounded=False,
 response_evaluation_error_enclosed=False,physical_response_verified=False,new_native_kernel_calls=0,
 cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
result=R/'omitted_support001_result.json';assert not result.exists();result.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(grids=rows,cost=out['cost'],pins=len(pins)),indent=2))
```

### Independent saved-data replay

```python
import json,math,resource,struct,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
start=time.perf_counter();mp=R/'omitted_support001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m)
rp=R/'omitted_support001_result.json';r=json.loads(rp.read_text());assert r['manifest']==identity(mp)
root=Path(json.loads((R/'compact_response_2k001_manifest.json').read_text())['cache'])
parent=json.loads((R/'compact_response_2k001_result.json').read_text())
beta=F(r['beta']);assert r['source_commit']==m['source_commit'] and r['source_ci']==m['source_ci']
assert r['dimensions']==[100,6,7,512,2] and beta==F(parent['beta'])
assert r['qnorm']==parent['qnorm'] and r['volume']==parent['volume']
def up(v):
 y=float(v)
 if F(y)<v:y=math.nextafter(y,math.inf)
 assert F(y)>=v
 return y
nx=100;length=100*2*512*2;stride=length//2
with (root/'cell-moments-raw.bin').open('rb') as raw,(root/'cell-moments-averaged.bin').open('rb') as avg:
 xi=struct.unpack('<100d',raw.read(800));dx=struct.unpack('<100d',raw.read(800))
 for side in range(2):
  total=F(0);omitted=nonzero=single=0
  for offset in range(side*stride,(side+1)*stride,nx):
   avg.seek(16*nx+8*offset);dos=struct.unpack('<100d',avg.read(800))
   raw.seek(16*nx+16*length+8*offset);second=struct.unpack('<100d',raw.read(800))
   raw.seek(16*nx+24*length+8*offset);curvature=struct.unpack('<100d',raw.read(800))
   keep=[d>1e-12 for d in dos];resolved=sum(keep)>=2;single+=not resolved
   for ix in range(nx):
    if resolved and keep[ix]:continue
    x=abs(F(xi[ix]));n=min(1075,int(beta*x));t=F(up(min(beta,4*beta/F(2**n))))
    h=4 if x else 0
    total+=abs(F(dx[ix])*F(second[ix]))*t+abs(F(dx[ix])*F(curvature[ix]))*h
    omitted+=1;nonzero+=bool(second[ix] or curvature[ix])
  total/=F(r['volume'])*F(r['qnorm'])**2;s=r['grids'][side]
  assert F(int(s['exact_upper_numerator']),int(s['exact_upper_denominator']))==total
  assert s['absolute_response_upper']==up(total)
  assert [s['omitted_entries'],s['nonzero_omitted_moment_entries'],s['single_cell_band_pairs']]==[omitted,nonzero,single]
  assert s['retained_resolved_states']==stride-omitted==parent['grids'][side]['retained_resolved_states']
  assert single==0 and s['other_band_single_states']==12288==parent['omitted_native_states'][side]
  scale=abs(parent['grids'][side]['combined_raw_second']);assert s['observed_response_scale']==scale
  assert s['upper_over_observed_scale']==up(F(s['absolute_response_upper'])/F(scale))
assert check_pins(m)==pins and r['checked_input_identities']==len(pins) and r['source_and_inputs_unchanged']
assert all(r[k] is False for k in ('missing_gaps_assigned','raw_moment_construction_error_enclosed','conditioned_gap_error_bounded','response_evaluation_error_enclosed','physical_response_verified'))
out=dict(result=identity(rp),independent_struct_reader_and_exact_rational_sums=True,
 all_omitted_labels_and_single_state_counts_verified=True,
 cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
vp=R/'omitted_support001_validation.json';assert not vp.exists();vp.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```

