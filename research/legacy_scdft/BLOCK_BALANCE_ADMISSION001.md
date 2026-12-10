# Prospective saved cross-block balancing witness001

Test a genuinely different metric for the PRIOR fixed E=I-Bnew J, not coefficients in the excluded96-direction Frobenius family. For t>0 define S=diag(I_left,tI_right) and norm ||S^-1 x||2. If cross blocks are F=E01,G=E10, ||S^-1 E S||2>=max(t||F||2,||G||2/t), hence its fourth power is >=||F||2^2||G||2^2. No same-side term is dropped from an upper bound; these are lower bounds from supported inputs.

Use fixed previously viewed output rows2/18 of accepted Y=Z^T E from joint_projected_full001, sourcebd427e7/CI46380941733. Its two saved replays cover134807columns/16896exact controls; actual16-per-side Gram eigenvalue upper b is accepted. Sum exact squared lower absolute interval endpoints over OPPOSITE input side only: l0/l1. Then ||F||2^2>=l0/b,||G||2^2>=l1/b, and every block-scalar scaled norm has fourth power>=l0*l1/b^2. If this exceeds1, stop this entire constant-two-side Euclidean scaling shortcut. General state-dependent weights, other inverses, multi-step methods and physical existence remain open. No claim that a failed sufficient UPPER bound proves failure.

Main audit requires standard accepted parent/sourceCI, all full coverage/control/layout identities, bounded256-column streaming, exact rational endpoint squares, original Gram b and before/after all accepted pins. Independent struct-stream replay uses a different reader, rebinds data, recomputes exact sums and rational product and checks outward displays/flags. This scalar application is verified by its exact rational witness/independent replay; sourceCI qualifies producer/enclosure helpers. Download and byte-compare public admission/manifest, and both copied recipe texts before execution. No fresh kernels, native producer, retry, cap increase or coefficient fit. Record actual wall/RSS; one owned analysis at a time, leave Brave/Docker/OrbStack/unrelated processes alone. Guarded ledger41425.66046037292/cap42000 unchanged; all analysis/model/publication costs extra. Goal incomplete.

The preceding cheap B=I column-max planning diagnostic is ordinary point arithmetic, not a bound: input envelopes130.7852/130.5205 yield130.6528. It offers no free contraction certificate and proves no actual operator failure. Do not spend on tightening that loose envelope. This new cross-block lower witness directly tests the separate rescaling shortcut with existing saved data.

## Exact audit

```python
from array import array
import json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity
from block_frobenius_enclosure import outward
start=time.perf_counter();ap=R/'block_balance001_manifest.json';audit=json.loads(ap.read_text());assert audit['recipe']==identity(Path(__file__))
mp=R/'joint_projected_full001_manifest.json';rp=R/'joint_projected_full001_result.json';m,r,pins=accepted(mp,rp,'projected','joint-projected-full-readback.json')
assert audit['inputs']==[identity(mp),identity(rp)] and audit['source_ci']==m['source_ci']==r['source_ci'] and r['source_commit']==m['source_commit']
assert m['source_ci']['headSha']==m['source_commit'] and m['source_ci']['status']=='completed' and m['source_ci']['conclusion']=='success'
assert r['independent_persisted_recheck'] and r['independent_persisted_column_checks']==134807 and r['independent_exact_entry_controls']==16896 and r['measured']['full_input_coverage']
left,right=m['counts'];rows=audit['selected_output_rows'];assert rows==[2,18] and r['measured']['projected_rows']==32 and left+right==134807
path=Path(m['cwd'])/'projected-columns.bin';assert audit['columns']==identity(path)==r['outputs']['projected-columns.bin'] and path.stat().st_size==16*32*(left+right)
sums=[F(0),F(0)];counts=[0,0]
with path.open('rb') as f:
 for first in range(0,left+right,256):
  width=min(256,left+right-first);values=array('d');values.fromfile(f,64*width);assert len(values)==64*width
  for local in range(width):
   side=1 if first+local<left else 0;row=rows[side];lo,hi=values[64*local+2*row:64*local+2*row+2]
   assert math.isfinite(lo) and math.isfinite(hi) and lo<=hi
   a,b=F(lo),F(hi);sums[side]+=F(0) if a<=0<=b else min(a*a,b*b);counts[side]+=1
 assert not f.read(1)
b=F(m['basis_gram_upper']);assert b>0
product=sums[0]*sums[1]/b**2
for path0,pin in pins.items():assert identity(path0)==pin
assert audit['inputs']==[identity(mp),identity(rp)] and audit['columns']==identity(path) and audit['recipe']==identity(Path(__file__))
rational=lambda x:dict(numerator=str(x.numerator),denominator=str(x.denominator))
result=dict(manifest=identity(ap),inputs=audit['inputs'],columns=identity(path),selected_output_rows=rows,cross_input_counts_by_output=counts,gram_eigenvalue_upper=float(b),cross_projected_row_square_lower_exact=[rational(x) for x in sums],cross_operator_square_lower=[outward(x/b,False) for x in sums],weighted_operator_fourth_power_lower=outward(product,False),exact_product=rational(product),all_positive_block_scalar_euclidean_scalings_excluded=product>1,weighted_operator_exceeds_19_over_10_for_every_scaling=product>F(19,10)**4,general_state_weights_excluded=False,other_inverses_excluded=False,equilibrium_nonexistence_proved=False,physical_response_verified=False,proof='For cross blocks F=E01,G=E10, selected row energies imply ||F||2^2>=l0/b and ||G||2^2>=l1/b. For every t>0, ||diag(I,tI)^-1 E diag(I,tI)||2 >=max(t||F||2,||G||2/t), whose fourth power is >=l0*l1/b^2. No same-side term is omitted from an upper bound.',cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out=R/'block_balance001_result.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

```

## Independent exact stream replay

```python
import json,math,resource,struct,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
start=time.perf_counter();ap=R/'block_balance001_manifest.json';a=json.loads(ap.read_text());assert a['validation_recipe']==identity(Path(__file__))
rp=R/'block_balance001_result.json';r=json.loads(rp.read_text());assert r['manifest']==identity(ap) and r['inputs']==a['inputs'] and r['columns']==a['columns']
for pin in [*a['inputs'],a['columns']]:assert identity(pin['path'])==pin
m=json.loads(Path(a['inputs'][0]['path']).read_text());left,right=m['counts'];sums=[F(0),F(0)];counts=[0,0]
with Path(a['columns']['path']).open('rb') as f:
 for j in range(left+right):
  data=f.read(512);assert len(data)==512;s=1 if j<left else 0;i=a['selected_output_rows'][s];lo,hi=struct.unpack_from('dd',data,16*i)
  assert math.isfinite(lo) and math.isfinite(hi) and lo<=hi
  if lo>0 or hi<0:sums[s]+=F(min(abs(lo),abs(hi)))**2
  counts[s]+=1
 assert not f.read(1)
rat=lambda x:F(int(x['numerator']),int(x['denominator']));b=F(m['basis_gram_upper']);product=sums[0]*sums[1]/b**2
assert [rat(x) for x in r['cross_projected_row_square_lower_exact']]==sums and rat(r['exact_product'])==product and r['cross_input_counts_by_output']==counts
assert r['gram_eigenvalue_upper']==m['basis_gram_upper'] and r['selected_output_rows']==a['selected_output_rows']
assert all(F(x)<=v/b for x,v in zip(r['cross_operator_square_lower'],sums)) and F(r['weighted_operator_fourth_power_lower'])<=product
assert r['all_positive_block_scalar_euclidean_scalings_excluded']==(product>1) and r['weighted_operator_exceeds_19_over_10_for_every_scaling']==(product>F(19,10)**4)
assert all(r[k] is False for k in ('general_state_weights_excluded','other_inverses_excluded','equilibrium_nonexistence_proved','physical_response_verified'))
for pin in [*a['inputs'],a['columns']]:assert identity(pin['path'])==pin
out=R/'block_balance001_validation.json';assert not out.exists();v=dict(result=identity(rp),independent_struct_stream_and_exact_rational_replay=True,all_positive_block_scalar_euclidean_scalings_excluded=product>1,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True));out.write_text(json.dumps(v,indent=2)+'\n');print(json.dumps(v,indent=2))

```
