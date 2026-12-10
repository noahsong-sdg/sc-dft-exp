# Prospective larger-basis saved-data screen001

The fixed16-directions-per-side inverse family has a rigorous Frobenius obstruction. Before spending on larger moments or more accurate Gram arithmetic, determine which leading24,32,48,58directions per side already have a positive Gram bound from the EXISTING accepted original Gram intervals. Also recompute16 as a byte-identical accepted positive control. No full moment pass, kernel evaluation, inverse fit/adoption, guard allocation/cap increase or producer retry is admitted.

Trace: joint_projected_pilot.basis explicitly fixes width=min(16,rank); this is a chosen retained scope, not proof that more directions fail. projected_gram_enclosure.projected_gram accepts arbitrary matching rectangular transforms and encloses SᵀKS with exact rational interval contractions and Gershgorin bounds. It is unchanged from qualified source815af9c4ae2bcb35d2a71004dbf07f94623edde3/publicCI46402074973SUCCESS1070tests162.965s/9platform skips; its exact nonorthogonal control, uncertain-full/positive-subspace, underflow/symmetry and invalid-domain tests passed. No numerical source change is needed for this audit.

Use the complete accepted full parent/actual original Gram, matched singular/vt payloads and exact stored binary64 transforms. Check all source/data pins before/after; all16-column prefixes and recomputed bounds must equal the accepted selection exactly. A positive eigenvalue lower proves eligibility only, not a small defect or successful inverse. Nonpositive bounds mean these intervals cannot certify that candidate; they do NOT prove rank deficiency or physical failure. Record condition upper only where lower is positive. Independently recompute conservative Gershgorin bounds from persisted matrix intervals before adoption.

This is additional UNGUARDED small-matrix saved analysis; parent reconstruction/hash cost expected to dominate at about70s plus candidate rational matrix products. Record actual total wall/RSS and failures. Keep one owned analysis and leave Brave/Docker/OrbStack and unrelated processes alone. No n-by-n matrix or full U/G array is allocated. Existing guarded ledger40794.46045278991/cap41000 remains unchanged. Tests/model/publication also cost resources. All physical response/one-percent/public-cold-start gates remain open.

Verify public admission/manifest/accepted result bytes and exact recipe SHA before execution. Write fresh result only. Prospective exact recipe:

```python
import json,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins,require
from block_factor_readback import vector
from projected_gram_enclosure import projected_gram
from block_frobenius_enclosure import outward
import inverse_moment_full as owner
start=time.perf_counter();source='815af9c4ae2bcb35d2a71004dbf07f94623edde3';ci=json.loads(subprocess.check_output(['gh','run','view','46402074973','--json','headSha,status,conclusion,url'],text=True));assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in ('projected_gram_enclosure.py','block_frobenius_enclosure.py','test_projected_gram_enclosure.py'):
 assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
recipe=identity(Path(__file__).resolve());mp=R/'inverse_moment_full001_manifest.json';rp=R/'inverse_moment_full001_result.json';before=[identity(mp),identity(rp)]
m,r,pins=accepted(mp,rp,'moment','inverse-moment-readback.json');_,_,_,data=owner.context(mp)
assert r['independent_persisted_recheck'] and r['full_input_coverage'] and data['rank']==58
selection=Path(m['selection']);require(pins,(selection,));report=json.loads(selection.read_text());input_pins={item['path']:item for item in report['inputs']};rank=data['rank'];blocks=[]
for side in (1,2):
 paths=[]
 for suffix in ('singular','vt'):
  candidates=[Path(p) for p in input_pins if Path(p).name==f'block-{side}-factor-{suffix}.bin'];assert len(candidates)==1;require(pins,candidates);assert identity(candidates[0])==input_pins[str(candidates[0])];paths.extend(candidates)
 singular=vector(paths[0],rank);vt=vector(paths[1],rank*rank);assert min(singular)>0 and all(b<=a for a,b in zip(singular,singular[1:]))
 full=[[vt[i*rank+j]/singular[j] for j in range(rank)] for i in range(rank)]
 assert [row[:16] for row in full]==data['transforms'][side-1]
 candidates=[]
 for width in (16,24,32,48,58):
  tick=time.perf_counter();s=[row[:width] for row in full];bounded=projected_gram(data['blocks'][side-1]['gram'],s)
  if width==16:assert bounded=={k:v for k,v in next(c for c in report['blocks'][side-1]['candidates'] if c['width']==16).items() if k not in ('width','transform_rows')}
  a,b=bounded['gram_eigenvalue_lower'],bounded['gram_eigenvalue_upper'];condition=outward(F(b)/F(a),True) if a>0 else None
  candidates.append(dict(width=width,transform_rows=s,**bounded,condition_upper=condition,processing_wall_s=time.perf_counter()-tick))
 blocks.append(dict(side=side,candidates=candidates))
check_pins(m);assert [identity(mp),identity(rp)]==before and identity(Path(__file__).resolve())==recipe
out=R/'basis_expansion_screen001_result.json';assert not out.exists()
record=dict(inputs=before,recipe=recipe,source_commit=source,source_ci=ci,blocks=blocks,original_gram_unchanged=True,exact_stored_transform_points=True,negative_bound_proves_rank_deficiency=False,new_kernel_evaluations=0,new_moments_evaluated=0,new_inverse_adopted=False,physical_response_verified=False,guarded_native_total_s=40794.46045278991,guarded_native_cap_s=41000,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n');print(json.dumps(dict(result=identity(out),cost=record['cost'],blocks=[dict(side=b['side'],candidates=[{k:c[k] for k in ('width','gram_eigenvalue_lower','gram_eigenvalue_upper','condition_upper','positive_lower_bound','processing_wall_s')} for c in b['candidates']]) for b in blocks]),indent=2))

```
