# Stored Jacobian reciprocity audit001

The chosen 2 K discrete operator cannot be made self-adjoint by a positive diagonal metric. This eliminates a tempting symmetry shortcut, not weighted nonsymmetric bounds, other inverses, multi-step bounds, equilibrium existence or the physical response project.

## Execution path and root cause

`portable_gap/tiled_operator.f90:build_tile` evaluates two phonon orientations, Kweight(beta,abs(x),abs(xp),om) and its argument-swapped counterpart, then adds the same Coulomb term. The code does not impose reciprocal equality. `cross_projection_native_pass_v4.f90` emits both orientations in Fortran order. `cross_projection_joint.f90:accumulate_joint` forms

A_LR(i,j) = -K12(i,j) w_R(j)/(1+Z_L(i)),
A_RL(j,i) = -K21(j,i) w_L(i)/(1+Z_R(j)),
J = I - A D.

The normal-state thermal factor is w=dk*tanh(beta*abs(xi)/2)/(2*abs(xi)), with limit dk*beta/4. This is the exact intended normalization in `thermal_weight_enclosure.py`; it must not be replaced by dk alone. With beta>0, dk>0, 1+Z>0 and D>0, the two off-diagonal J entries have the signs of K12 and K21. Unequal orientations are a property of the evaluated model; this audit does not diagnose an implementation bug.

A positive diagonal H could satisfy H J = J^T H only if h_L J_LR = h_R J_RL for every state pair. Opposite-sign nonzero entries violate that necessary condition for every h_L,h_R>0. In simple terms, multiplying both entries by positive weights cannot make one negative entry equal a positive entry. No eigenvalue or singular-value estimate is needed for this exclusion.

## Verified saved evidence

All134807 state records were scanned: dk and D0 are strictly positive, and Z>-1. All endpoints in the separately accepted occupation-derivative intervals were independently checked positive (minimum7.880864707166701e-5), so replacing the stored D0 with the enclosed mathematical derivative does not change this sign argument. The generic signed-weight warning in GAP_CONDITIONING_PROTOCOL.md must not be read as a measured negative weight in this particular case.

The two retained complete 32-row tiles contain4348160 paired orientations:3240276 unequal,14856 opposite-sign. Counts describe only these64 LEFT rows, not the entire kernel. Whole files and the complete state were SHA256 checked against accepted native-full parent pins both before and after the scan. Independent scalar seeks repeat the first opposite-sign witness, and an exact Fraction product is negative.

Zero-based LEFT7 / RIGHT10819:

- K12 = -0.0006773314942423482
- K21 = 0.0045579746483033305

The two public derived scalars suffice to replay the sign inequality. Their material provenance depends on the accepted source/input chain and the recorded hashes. Raw third-party inputs are not newly redistributed. Kernel-construction error is not enclosed: this is a stored-model statement, not an assertion about an exact continuum physical kernel.

```python
import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/stored_jacobian_reciprocity001_result.json').read_text())
p=r['first_opposite_sign_pair']
assert F(p['k12'])*F(p['k21'])<0
for side in ('left','right'):
    s=p['state_factors'][side]
    assert F(s['dk'])>0 and F(s['D0'])>0 and 1+F(s['Z'])>0
print('Exact opposite-sign diagonal-symmetry obstruction PASS')
```

## Cost, checks and next decision

Exploratory scan:1.19s outer,20086784B maximum RSS. Provenance-checked recorded scan:1.87s outer/1.8465797919780016s internal,24985600B outer RSS (~23.83MiB). Input hash reads are64KiB chunks; paired scans4096 doubles; one state field is held at a time. Independent scalar and derivative-endpoint check also passed. Zero new SCTK kernels; all are additional unguarded saved-data analysis costs. Guarded ledger remains40315.22365270648s/cap41000, remaining684.7763472935185s; no extension or material run admitted. Model/publication time is additional.

No production source was changed. The validation for this documentation/data checkpoint is hash verification, complete retained-pair scan, independent scalar offsets, exact rational sign checks, all derivative endpoints positive, public JSON witness replay and git diff --check. The previous1050-test source gate remains evidence for its own source revision; it is not represented as newly rerun here.

Together with the previous ||I-Bnew J||2>1.9 witness, the consequence is specific: do not try to repair that fixed Euclidean one-step certificate with extra precision, and do not assume this unpreconditioned Jacobian is diagonally symmetrizable. Positive diagonal scaling can still change a nonsymmetric induced norm; its failure is NOT proved here. Nor does this check exclude a general positive-definite dense metric or a property of a differently preconditioned operator.

Before more substantial compute, justify and price a nonsymmetric error argument against the actual observable and current-functional assumptions. An adjoint residual alone cannot replace a missing equilibrium-neighborhood bound: for e=g*-g0, F(g0+e)=F(g0)+J e+N(e), and a trial adjoint z gives s^T e=-z^T F(g0)+(s-J^T z)^T e-z^T N(e). The last two terms still require controlled e and nonlinear remainder. Do not present that identity as a numerical certificate. A different inverse or multi-step contraction also requires independent full-space controls and a prospective cost/value decision. Close the current/reference mapping before another expensive response allocation.

No accepted equilibrium radius, physical response, 1% total numerical uncertainty, other-temperature comparison or public cold start is added. The full campaign goal remains incomplete.

## Exact recorded scan recipe

```python
import array, hashlib, json, math, resource, struct, time
from fractions import Fraction as F
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research'
began=time.perf_counter()
def identity(p):
 p=Path(p);h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(65536),b''):h.update(chunk)
 return dict(path=str(p),bytes=p.stat().st_size,sha256=h.hexdigest())
def verify(pin):
 assert identity(pin['path'])==pin,pin['path']
mp=R/'native_joint_full001_manifest.json';rp=R/'native_joint_full001_result.json'
m=json.loads(mp.read_text());r=json.loads(rp.read_text());left,right=m['counts'];n=left+right
assert r['terminal_guard_pass'] and r['inputs_unchanged'] and r['measured']['complete_summaries']
statepin=next(p for p in m['files'] if p['path']==m['statepath']);verify(statepin)
fields={}
with open(m['statepath'],'rb') as f:
 for name in ['gap','xi','dk','Z','D0']:
  a=array.array('d');a.fromfile(f,n);assert all(map(math.isfinite,a))
  fields[name]=dict(minimum=min(a),maximum=max(a),negative=sum(x<0 for x in a),zero=a.count(0.))
assert fields['dk']['minimum']>0 and fields['D0']['minimum']>0 and fields['Z']['minimum']>-1
unequal=opposite=total=0;first=None;maxdiff=0.;largest=None
pins=[statepin]
for t in (1,2):
 pin=r['outputs'][f'cross-kernel-{t}.bin'];verify(pin);pins.append(pin)
 with open(pin['path'],'rb') as f,open(pin['path'],'rb') as g:
  g.seek(8*right*32)
  for start in range(0,right*32,4096):
   width=min(4096,right*32-start);a=array.array('d');b=array.array('d');a.fromfile(f,width);b.fromfile(g,width)
   for j,(x,y) in enumerate(zip(a,b)):
    assert math.isfinite(x) and math.isfinite(y)
    index=start+j;pair=dict(left_zero_based=(t-1)*32+index//right,right_zero_based=index%right,k12=x,k21=y)
    total+=1;unequal+=x!=y
    if (x<0<y) or (y<0<x):
     opposite+=1
     if first is None:first=pair
    if abs(x-y)>maxdiff:maxdiff=abs(x-y);largest=pair
assert total==64*right and first is not None
# Independent scalar-position and exact-rational check, outside the array scan.
i,j=first['left_zero_based'],first['right_zero_based'];tile=1+i//32;offset=(i%32)*right+j
with open(r['outputs'][f'cross-kernel-{tile}.bin']['path'],'rb') as f:
 f.seek(8*offset);x=struct.unpack('<d',f.read(8))[0]
 f.seek(8*(right*32+offset));y=struct.unpack('<d',f.read(8))[0]
assert x==first['k12'] and y==first['k21'] and F(x)*F(y)<0
# Explicit material-state entries ensure positive diagonal factors in both orientations.
with open(m['statepath'],'rb') as f:
 first['state_factors']={}
 for label,index in [('left',i),('right',left+j)]:
  vals={}
  for name,k in [('xi',1),('dk',2),('Z',3),('D0',4)]:
   f.seek(8*(k*n+index));vals[name]=struct.unpack('<d',f.read(8))[0]
  assert vals['dk']>0 and vals['D0']>0 and 1+F(vals['Z'])>0
  first['state_factors'][label]=vals
for pin in pins:verify(pin)
result=dict(scope='Saved chosen 2 K stored-kernel Jacobian; planning diagnostic, not a root or physical-response certificate',
 parent_manifest=identity(mp),parent_result=identity(rp),inputs=pins,counts=[left,right],beta=m['beta'],state_fields=fields,
 retained_pair_count=total,unequal_orientations=unequal,opposite_sign_pairs=opposite,first_opposite_sign_pair=first,
 largest_absolute_difference=maxdiff,largest_difference_pair=largest,independent_scalar_replay=True,exact_binary64_product_negative=F(x)*F(y)<0,
 excludes='Positive diagonal H satisfying H J = J transpose H for this stored Jacobian',
 does_not_exclude=['Nonsymmetric weighted contraction','A different approximate inverse','Multi-step contraction','Observable-specific error estimates','Existence or accuracy of an equilibrium'],
 kernel_construction_error_enclosed=False,physical_response_verified=False,new_kernel_calls=0,
 cost=dict(wall_s=time.perf_counter()-began,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_data_audit=True))
out=R/'stored_jacobian_reciprocity001_result.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

```
