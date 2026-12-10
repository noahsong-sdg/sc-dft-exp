# Actual conditioned projection bases from original-U intervals

The accepted Gram002 intervals support leading1,2,4,8,16directions on BOTH
sides. Every tested candidate has a positive outward Gershgorin lower bound.
For16directions LEFT eigenvalues lie in
[0.9999997900336195,1.0000002099663825], RIGHT in
[0.9999997652095893,1.0000002347904218]. These conditional stored-factor
Gram enclosures establish well-conditioned proposed output bases despite the
full saved-U singular ratios~1e14. They do not establish an operator norm.

Proposed S columns are matched saved right singular vectors divided by matched
singular values. Fortran Vt indexing is vt[i*58+j]=Vt[j,i]. Computed binary64 S
is treated as exact; no SVD backward error or exact orthogonality is assumed.
Actual original-U interval K, not saved singular squares, supplies S^T K S.
No factors are truncated in the original error operator: omitted directions
stay in the full Frobenius remainder under PROJECTED_ERROR_BOUND001.md.

Inputs: accepted Gram002 manifest/result/raw-readback hash and matched unit
spectrum factor/singular identities from the same parent chain. All small
input identities rechecked after processing. Exact core helper sourceCI
46313187849 PASS879tests134.410s+moment; independently tested exact-factor
interval and2x2PSD controls are documented in PROJECTED_GRAM_ENCLOSURE001.md.
ResultJSON stores all transforms, all small Gram intervals and input hashes.
No additional native calculation/kernel/factorization; no large U load.

Processing1.157012749928981s/34553856B32.95MiB additional. Native total
35872.96136987381s/cap36500 unchanged. This is a cost measurement for this
small-matrix analysis, not a general memory improvement.

Next needs enclosed projected Y and total full-space Frobenius square from a
complete correctly oriented H/G/raw pass, with imperfect inverse, old C and
projection/kernel/input formation errors. A good Gram basis supplies only a,b
to the conditional operator bound. Full-space conditioning, nonlinear root
transport, physical current/normalization,4K,1% grids and public cold start
remain incomplete. No complete-pass admission is implied.

## Exact analysis recipe

Run from the repository using Python3.13 after obtaining the pinned local
inputs. This recipe performs only the described small-matrix postprocessing;
it requires a fresh result filename and verifies its accepted parent context.

```python
import json,math,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from projected_gram_enclosure import projected_gram
from inverse_material_run import identity
from block_factor_readback import vector
from fetch_public_response_inputs import digest
began=time.perf_counter();mp=R/'original_u_gram002_manifest.json';rp=R/'original_u_gram002_result.json';m=json.loads(mp.read_text());r=json.loads(rp.read_text());pins={x['path']:x for x in m['files']}
assert r['terminal_guard_pass'] and r['independent_persisted_recheck'] and r['receipt']['status']=='PASS' and r['manifest_sha256']==digest(mp)
assert digest(Path(m['cwd'])/'original-u-gram-readback.json')==r['readback_sha256']
assert json.loads((R/'temperature_block_spectrum001_manifest.json').read_text())['upath']==m['upath']
inputs=[identity(mp),identity(rp),identity(R/'projected_gram_enclosure.py'),identity(R/'block_frobenius_enclosure.py')];reports=[]
base=R/'raw/temperature-block-spectrum-001/unit';rank=58
for b in r['measured']['blocks']:
 side=b['side'];sp=base/f'block-{side}-factor-singular.bin';vp=base/f'block-{side}-factor-vt.bin'
 for p in (sp,vp):
  item=identity(p);assert pins[str(p)]==item;inputs.append(item)
 singular=vector(sp,rank);vt=vector(vp,rank*rank)
 assert all(math.isfinite(x) and x>0 for x in singular)
 assert all(singular[j]>=singular[j+1] for j in range(rank-1))
 flat=b['gram_intervals_fortran_order'];k=[[flat[j*rank+i] for j in range(rank)] for i in range(rank)]
 candidates=[]
 for width in (1,2,4,8,16):
  s=[[vt[i*rank+j]/singular[j] for j in range(width)] for i in range(rank)]
  bounded=projected_gram(k,s)
  candidates.append(dict(width=width,transform_rows=s,**bounded))
 reports.append(dict(side=side,candidates=candidates))
for item in inputs:assert identity(Path(item['path']))==item
out=R/'projected_gram_selection001_result.json';assert not out.exists()
result=dict(inputs=inputs,source_ci='https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46313187849',blocks=reports,
 processing_wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 input_factor_treated_as_exact_binary64=True,transform_treated_as_exact_binary64=True,full_space_norm_certified=False,
 physical_response_verified=False,native_kernels_evaluated=False,native_total_s=35872.96136987381)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(dict(cost={k:result[k] for k in ('processing_wall_s','process_peak_rss_bytes')},blocks=[dict(side=b['side'],candidates=[{k:c[k] for k in ('width','gram_eigenvalue_lower','gram_eigenvalue_upper','positive_lower_bound')} for c in b['candidates']]) for b in reports]),indent=2))
```
