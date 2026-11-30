# Prospective state-dependent metric screen001

Prior constant-two-side balancing excludes only scalar weights, not state
weights. Test ONE actual positive diagonal H at the PRIOR fixed Bnew and
E=I-Bnew J. Choose the stored evaluation H=(1+Z)*dk*D*w, w=tanh(beta|xi|/2)/
(2|xi|), limitbeta/4 atxi0. This would be a natural symmetrizing weight if the
underlying kernel were reciprocal; actual kernel2 is not. No reciprocity or
self-adjointness is assumed. Any finite positive stored H defines a valid norm,
so tanh evaluation does not need certification to define this candidate H.
Use actual2K rank58 context, not another inverse or excluded96family fit.

Proof: for any nonzero selected output vector z, let y=z^T E. Then
||H^(1/2) E H^(-1/2)||2² >= (sum_j y_j²/H_j)/(sum_j z_j²/H_j).
Indeed y H^(-1/2)=(z^T H^(-1/2)) (H^(1/2) E H^(-1/2)); apply the operator norm
inequality. Saved intervals enclose all y entries for the actual z=U*S row,
not normalized point probes. Stream rows2/18 across ALL134807columns, reconstruct
exact z from original column-major U and exact stored transform entries. Sum
per-term outward dyadic lower numerator and upper denominator with Fraction;
exact dot products for z. Verify unweighted z²<=accepted Gram upper as a layout
control. Existing projected parent covers16896exact controls and two full saved
replays. Standard accepted parent/pins/sourceCI before/after; original stored
representation only, not true physics or equilibrium nonexistence. If lower>1,
stop this H for this Bnew; otherwise this is inconclusive, never an upper bound.

One saved-data process, forecast<180s/<128MiB, no kernels/guard/cap increase.
Exact Fraction dot products avoid a new native arithmetic helper/compile gate.
Only selected two rows, bounded256column tiles; no dense matrix. Public recipe
and manifest byte verification before execution. Record actual additional costs
and failure; no assumption that the candidate must succeed. Guarded ledger
345receipts/41427.595098789316s/cap42000 unchanged. Leave Brave/Docker/OrbStack
and unrelated processes untouched. No production source changes.

```python
from array import array
from fractions import Fraction as F
from pathlib import Path
import json,math,resource,sys,time
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity
from block_factor_readback import vector
from block_frobenius_enclosure import outward
start=time.perf_counter();ap=R/'state_metric001_manifest.json';a=json.loads(ap.read_text());assert a['recipe']==identity(__file__)
m,r,pins=accepted(R/'joint_projected_full001_manifest.json',R/'joint_projected_full001_result.json','projected','joint-projected-full-readback.json')
assert r['independent_persisted_recheck'] and r['independent_persisted_column_checks']==134807 and r['independent_exact_entry_controls']==16896 and r['measured']['full_input_coverage']
assert a['parent']==identity(R/'joint_projected_full001_result.json') and m['source_ci']['conclusion']=='success'
rm=json.loads((R/'temperature_block_resolvent001_manifest.json').read_text());up=Path(rm['upath']);assert identity(up)==pins[str(up)]
left,right=m['counts'];n=left+right;rank=m['rank'];assert n==134807 and rank==58
state=vector(m['paths']['state'],5*n);beta=78943.75620101669;h=array('d')
for j in range(n):
 x=abs(state[n+j]);dk=state[2*n+j];z=state[3*n+j];d=state[4*n+j]
 w=beta/4 if x==0 else math.tanh(beta*x/2)/(2*x)
 value=(1+z)*dk*d*w;assert math.isfinite(value) and value>0;h.append(value)
assert a['beta']==beta and a['state']==identity(m['paths']['state'])
columns=Path(m['cwd'])/'projected-columns.bin';assert identity(columns)==r['outputs']['projected-columns.bin']
nums=[F(0),F(0)];dens=[F(0),F(0)];unweighted=[F(0),F(0)];rows=[2,18];transforms=[[F(row[rows[s]-16*s]) for row in m['transforms'][s]] for s in (0,1)]
assert up.stat().st_size==8*n*rank and columns.stat().st_size==16*32*n
with columns.open('rb') as f,up.open('rb') as u:
 for first in range(0,n,256):
  width=min(256,n-first);values=array('d');values.fromfile(f,64*width)
  cols=[]
  for k in range(rank):u.seek(8*(k*n+first));v=array('d');v.fromfile(u,width);cols.append(v)
  for j in range(width):
   index=first+j;side=0 if index<left else 1
   z=sum((F(cols[k][j])*transforms[side][k] for k in range(rank)),F(0));den=z*z/F(h[index]);dens[side]+=F(outward(den,True));unweighted[side]+=z*z
   for s,row in enumerate(rows):
    lo,hi=values[64*j+2*row:64*j+2*row+2];assert math.isfinite(lo) and math.isfinite(hi) and lo<=hi
    lower=F(0) if lo<=0<=hi else min(F(lo)**2,F(hi)**2)
    nums[s]+=F(outward(lower/F(h[index]),False))
 for s in (0,1):assert 0<unweighted[s]<=F(m['basis_gram_upper'])
for path,pin in pins.items():assert identity(path)==pin
assert a['recipe']==identity(__file__) and a['parent']==identity(R/'joint_projected_full001_result.json')
def rat(x):return dict(numerator=str(x.numerator),denominator=str(x.denominator))
result=dict(manifest=identity(ap),parent=a['parent'],metric_definition='H_j is exact stored binary64 evaluation of (1+Z_j)*dk_j*D_j*w_j, w=tanh(beta*abs(xi)/2)/(2abs(xi)), w(0)=beta/4; any positive H defines the norm. No reciprocity assumed.',metric_range=[min(h),max(h)],selected_output_rows=rows,weighted_projected_row_energy_lower=[rat(x) for x in nums],weighted_dual_row_energy_upper=[rat(x) for x in dens],unweighted_basis_row_exact_square=[rat(x) for x in unweighted],operator_norm_square_lower=[outward(x/y,False) for x,y in zip(nums,dens)],this_metric_excluded=any(x>y for x,y in zip(nums,dens)),general_metrics_excluded=False,conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out=R/'state_metric001_result.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
