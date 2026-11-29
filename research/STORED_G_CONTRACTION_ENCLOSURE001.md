# Actual stored-entry G contraction rounding bound

All3712 rank58 x first64 LEFT-input entries of the RIGHT-output G contraction
now have outward intervals for exact dots of stored U and native-rounded A.
Largest absolute radius upper1.5405869294546778e-10; each dot has67940terms.
This is contraction rounding only, NOT a bound on the underlying mathematical
SCTK kernel or normalization. Kernel, weights/1+Z and derivative/input formation
errors remain separate; neither physical response nor full norm is certified.
The opposite partial orientation is excluded.

The native summary uses ascending separate products/additions, strict no-FMA
flags and its runtime nearest/gradual checks. Accepted original-U Gram002
contains independently replayed full-RIGHT column maxima; accepted native
pilot001 contains independently replayed complete-RIGHT A maxima for every
visited LEFT input. The radius formula uses at most2n rounded operations,
gamma2n times n*maxU*maxA plus gradual-underflow allowance. No sampled error
ratios are extrapolated as proofs, and no inverse or SVD orthogonality assumed.

3592 input identities rechecked. Saved-data wall15.085903292056173s, peak
34439168B (~32.84MiB), additional cost; zero new native kernels, native ledger
unchanged35917.76106216558s/cap36500. The enclosing Python arithmetic uses exact
rationals and outward endpoints. Existing tested gram_dot_enclosure code is
used, not the newly added corrected-cross helper. That later join still needs
H/raw/C/M/normalization and complete-coverage enclosures.

Result: stored_g_contraction_enclosure001_result.json. Reproduction recipe run
from repository root; output must be absent (preserve published result and use
a fresh output filename for independent replay). Inputs require local accepted
artifacts; this is not a rights-cleared public cold start.

```python
import json,sys,time,resource
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'research'))
from compact_tile_material import accepted
from block_factor_readback import vector
from stream_inverse_action import column
from gram_dot_enclosure import enclosure,radius
from block_frobenius_enclosure import outward
from inverse_material_run import check_pins,identity
R=Path.cwd()/'research';began=time.perf_counter()
pm,pr,pins=accepted(R/'native_cross_pilot001_manifest.json',R/'native_cross_pilot001_result.json','material','native-cross-pilot-readback.json')
gm,gr,gpins=accepted(R/'original_u_gram002_manifest.json',R/'original_u_gram002_result.json','gram','original-u-gram-readback.json')
for k,v in gpins.items():
 if k in pins and pins[k]!=v:raise ValueError('Conflicting factor lineage')
 pins[k]=v
assert gm['upath']==str(Path(pm['compact'])/'compact-u.bin')
assert pm['counts']==gm['counts']==[66867,67940] and pm['rank']==gm['rank']==58
assert pr['measured']['completed_left_rows']==64 and pr['measured']['all_input_maxima_reconstructed']==134807
assert gr['measured']['input_factor_treated_as_exact_binary64'] is True
root=Path(pm['cwd']);groot=Path(gm['cwd'])
paths=[root/'cross-g.bin',root/'cross-amax.bin',groot/'block-2-maxima.bin']
for p in paths:assert pins[str(p)]==identity(p)
maxu=vector(paths[2],58);maxa=vector(paths[1],134807)
with paths[0].open('rb') as stream:centers=column(stream,58*64)
intervals=[list(enclosure(centers[j*58+k],67940,maxu[k],maxa[j])) for j in range(64) for k in range(58)]
check_pins(dict(files=list(pins.values())))
result=dict(orientation='RIGHT outputs, first64 LEFT inputs',rows=58,columns=64,dot_terms=67940,
 intervals_fortran_order=intervals,all_contraction_entries_enclosed=58*64,
 largest_radius_upper=outward(max(radius(67940,u,a) for u in maxu for a in maxa[:64]),True),
 target='exact dots of stored U and native-rounded A entries; not mathematical kernel entries',
 native_ascending_dot_source=identity(R/'cross_projection_summary.f90'),
 input_formation_error_enclosed=False,full_space_norm_certified=False,physical_response_verified=False,
 checked_input_identities=len(pins),inputs=[identity(p) for p in paths],
 wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out=R/'stored_g_contraction_enclosure001_result.json';assert not out.exists();out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='intervals_fortran_order'},indent=2))
```
