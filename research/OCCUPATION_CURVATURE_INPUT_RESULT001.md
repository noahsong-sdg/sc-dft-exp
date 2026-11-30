# Actual 2 K occupation-curvature inputs001

## Result and limitation

The source proof in OCCUPATION_CURVATURE_ENCLOSURE001.md was applied to every
134807 active energy in the accepted 2 K compact state (66867 LEFT,67940 RIGHT).
All3575 accepted native-pilot input identities were checked before and after;
metadata counts/rank/beta and exact binary payload roundtrip also passed.
The outward global-in-gap curvature weights are positive, with block minima
0.37548350356733295/0.3756069239360379 and common maximum39471.878100508344.
Their stored-vector 2-norm uppers are4919834.811026568/4999893.4326245375.

The actual occupation is normalized by its zero-gap energy factor; ignoring
that factor would bound a different equation. The new mathematical envelope
min(beta/2,3/(2|xi|)), beta/2 at zero energy, fixes that analysis requirement
without changing the production solver. Exact rational arithmetic and one
outward rounding avoid numerical transcendental/series error; this is preferred
to a tighter sampled/local envelope because it is inexpensive and uniform over
all real gaps. See the source proof for the independent primary identity.

No stored D entries vanish, but maximum ell/storedD ratios are203989044.7983496
and500857197.3658347. These are diagnostic ratios of stored numbers, not native
D evaluation-error enclosures or actual Jacobian Lipschitz constants. They show
why copying the D-weighted raw squares as ell-weighted squares is invalid;
they do not prove the attainable K is large or rule out a conditioned root.
Next price conservative factor/maxima bounds before admitting a full pass.
If those are too loose, collect ell-weighted summaries in the same kernel pass
as the complete q0 summaries, with independent controls and all formation errors.

The local binary has1078456bytes, SHA256
`d100a7eb4d5c23a3e57ddf41714457e1b5805b3a66609f93cad8a74f1def49e3`.
It is little-endian binary64, all LEFT then RIGHT active weights, no padding.
It is a local derived input, not a rights-cleared public microscopic cold start.
No new native kernels were evaluated and no new material run was admitted.
K, eta, q0, conditioned equilibrium and physical response remain unqualified.

## Cost and checks

Saved-data generation8.452317791059613s, process peak57065472B (~54.42MiB);
serialization, source checks and publication extra. New guarded native total
unchanged35966.87766783158s/cap36500;533.1223321684229s headroom. Historical
11357.646588s separate. No owned heavy study/watcher or unrelated process change.
Sourcebac01e3 passed955tests169.885s,673Python compilations, moment_refinement
and diff check locally. CI46329709436 pending at this analysis; no future native
admission may treat pending CI as green. Source proof and fixtures, not the
finite sample alone, justify the scalar envelope. Public result JSON records
source/input/payload identities and explicit false acceptance flags.

## Exact saved-data recipe

Run once in a fresh output root with the accepted private microscopic inputs
present. It refuses to overwrite either result or payload root.

```python
import array,json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from occupation_curvature_enclosure import curvature_upper
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'occupation_curvature_input001_result.json';root=R/'raw/occupation-curvature-001'
assert not root.exists() and not out.exists()
m,r,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
left,right=m['counts'];n=left+right;statepath=Path(m['statepath']);meta=statepath.with_name('compact-state.meta')
assert pins[str(statepath)]==identity(statepath) and pins[str(meta)]==identity(meta)
lines=meta.read_text().splitlines();assert list(map(int,lines[1].split()))==[left,right,max(left,right),m['rank']]
assert float(lines[2])==m['beta'] and m['temperature_kelvin']==2
state=vector(statepath,5*n);assert sys.byteorder=='little' and array.array('d').itemsize==8
weights=array.array('d',(curvature_upper(state[n+j],m['beta']) for j in range(n)))
assert len(weights)==134807 and min(weights)>0
stats=[]
for side,(first,count) in enumerate(((0,left),(left,right)),1):
 block=weights[first:first+count];d=state[4*n+first:4*n+first+count]
 assert min(d)>=0
 ratios=[F(w)/F(value) for w,value in zip(block,d) if value>0]
 stats.append(dict(side=side,states=count,minimum_curvature_upper=min(block),maximum_curvature_upper=max(block),
  stored_D_zero_count=sum(value==0 for value in d),positive_stored_D_max_ell_ratio_upper=outward(max(ratios),True) if ratios else None,
  exact_stored_ell_norm2_upper=sqrt_upper(outward(sum(F(w)**2 for w in block),True))))
root.mkdir();payload=root/'curvature-upper.bin';payload.write_bytes(weights.tobytes())
assert vector(payload,n)==weights
check_pins(dict(files=list(pins.values())))
report=dict(target='All-active2K global-in-gap |normalized occupation second derivative| upper weights',
 temperature_kelvin=2,beta=m['beta'],counts=m['counts'],rank=m['rank'],blocks=stats,
 formula='min(beta/2,3/(2|xi|)) with beta/2 at xi=0; exact rational/outward binary64',
 derivative_is_uniform_over_all_real_gaps=True,primary_starting_identity='https://dlmf.nist.gov/4.36.E2',
 payload=identity(payload),layout='little-endian binary64; all LEFT then all RIGHT active states, no padding',
 inputs=[identity(statepath),identity(meta)],source=[identity(R/'occupation_curvature_enclosure.py')],
 checked_input_identities=len(pins),stored_D_ratio_is_diagnostic_only=True,
 native_D_evaluation_error_enclosed=False,nonlinear_operator_K_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report,indent=2))
```
