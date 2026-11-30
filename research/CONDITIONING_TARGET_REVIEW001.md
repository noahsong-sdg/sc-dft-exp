# Conditioning target and next-pass value review001

## Measured scale: credible target, no root certificate

The response's illustrative quarter-percent gap-contribution target requires a
sufficient infinity-gap radius2.89675178658963e-08Ry for both grids. An accepted
Euclidean gap-radius bound this small would also suffice, because infinity norm
is at most Euclidean norm. This target does not allocate the full1%uncertainty
budget or enclose evaluation/current/grid errors.

The ENTIRE134807-element saved corrected-residual vector has exact stored-vector
Euclidean norm in[1.1907421022376034e-09,1.1907421022376036e-09]Ry and infinity
norm1.8485514741136326e-11Ry. These endpoints enclose the norm of STORED BnewR
entries: exact Fraction squares plus verified outward sqrt. They do NOT include
error in residual/preconditioner evaluation and therefore are not an actual
eta certificate. The matching compact state, counts and all134807D values were
independently checked against the response and block-resolvent contexts.

This scale leaves a credible numerical margin for a conditioning calculation;
it does not prove it will succeed. With zero nonlinear variation and no omitted
eta error, q0 would need to be below0.9588938856359703. A statement merely
q0<1 would not alone establish the desired radius.

## Exact feasibility inequalities and illustrative thresholds

For F(g)=g-A*phi(g), fixed finite-dimensional preconditioner Bnew and g0, require
independently justified upper bounds

    eta >= ||Bnew F(g0)||2,
    q0 >= ||I-Bnew J(g0)||2,
    ||Bnew(J(g)-J(g0))||2 <= K*||g-g0||2 on the radius-r ball.

The map T(g)=g-BnewF(g) maps that ball into itself and contracts if

    eta+q0*r+(K/2)*r² <= r,
    q0+K*r < 1.

Taylor's integral remainder gives the first; the derivative bound gives the
second. For square finite-dimensional J, q0<1 also implies BJ and hence B
invertible, so a fixed point is an F root. Existence/uniqueness is only in this
ball and this specified discrete model, not global uniqueness or physical
accuracy. None of the actual eta/q0/K inputs is certified by this review.

At the stored-vector upper as a PLANNING proxy for eta, r above gives:

| Hypothetical q0 upper | K self-map ceiling (<=),1/Ry | K strict contraction ceiling (<),1/Ry |
|---|---:|---:|
|0.50|31683341.856240295|17260712.578644995|
|0.75|14422629.277595297|8630356.289322497|
|0.90|4066201.7304082965|3452142.5157289985|
|0.95|614059.2146793014|1726071.2578645013|
|0.99|-2147654.797903901|345214.2515729002|

Ceilings rounded DOWN; negative margin retained. Hypothetical q0=.90,K=3e6
passes these algebraic inequalities with selfmap margin in
[4.4733404738549373e-10,4.473340473854938e-10]Ry and contraction margin
[.013097446402311072,.013097446402311074]. Hypotheticalq0=.95,K=5e5 also passes;
q0=.99,K=0 fails self-mapping at this radius. These are sensitivity examples,
not measured operator norms/nonlinear constants or a declared passing study.
Additional eta uncertainty consumes the selfmap margin. No inverse norm is
assumed and no residual is relabeled solution error.

## Load-bearing requirements before another full native pass

The existing partial H/G/raw bounds cover only first64LEFTinputs and allRIGHT
outputs; opposite orientation incomplete. They cannot bound q0. A complete
cross bound also needs stored-small-inverse residual/same-side terms, kernel/
normalization/trueD uncertainty, and the difference between storedC and the
true preconditioned defect representation. U=AQ or an exact inverse must not
be assumed. Inherited P/C arithmetic and normalization errors cannot vanish
from the proof just because the cross contraction is precise. Qualify their
closure, or collect a fresh independently controlled projection that supplies
it. This requirement must be resolved in source fixtures BEFORE full admission.

For nonlinear transport, if ell_j uniformly bounds |phi_j''| in the ball, then

    K <= ||Bnew A diag(ell)||F

is sufficient: derivative differences have diagonal entries bounded by
ell_j*|e_j|, and operator norm <=Frobenius norm. Current raw-square summaries
are weighted by D_j, not ell_j. They do NOT directly measure this K expression.
First price a conservative bound from existing maxima/factor norms; if too loose,
collect ell-weighted raw-square/maxima alongside the SAME H/G kernel tiles.
No extra kernel sweep is needed just to change input weights. The correct
low-rank BnewA action still needs its own exact algebra/provenance/formation
bounds; do not silently replace the corrected defect by BnewA or reuse oldP asH.
A globally valid ell must be independently proved and outward evaluated.

The next producer/owner should therefore be reviewed around BOTH q0 and K
information, not merely completion of the existing visited-block experiment.
Minimum: complete coverage; retained first64reference controls; actual emitted
normalization weights; required projection-formation closure; requested extra
weighted raw summaries; strict runtime arithmetic checks; independent original-
factor controls, provenance, tested interruption/freshness and bounded readback.
Keep memory below3GiB and reserve the laptop for normal use. A passing source
fixture is not permission to skip prospective full-action cost/value admission.

The old64-row pilot's linearCPU proxy~802s already exceeds current533.122s
headroom, but it is NOT a full-wall forecast. New outputs/contractions/controls
and terminal readback add cost. No full pass or cap increase is admitted here.
TWO_WEEK_GOAL_PROMPT.md authorizes a recorded evidence-based expansion up to
sixteen cumulative native hours only for a credible scientific path; that is a
ceiling, not a target. Any change to the current36500s cap must prospectively
state whole-path cost, information gain, remaining scientific gates and stop
conditions. Retain the registered objective; do not spend on this without a
route from complete conditioning to the now measured response accuracy target.

## Checked evidence, cost and public scope

Accepted block-resolvent3423identities checked before/after; independent saved
full-matrix replay already recorded. Energy-target input/source identities and
state/derivative matching independently verified. Exact stored-norm endpoints,
nonnegative/negative margins and the two passing/one failing HYPOTHETICAL
inequality examples checked. Machine resultconditioning_target001_result.json
keeps actual_eta/q0/K_certified and conditioned_equilibrium_verified FALSE.

Saved analysis7.1916108331643045s/32931840B (~31.41MiB); additional state/D/context
check.018841125071048737s/44515328B (~42.45MiB), both beyond the native ledger.
Serialization/publication/checks extra; no whole-result cost/energy or memory-
saving claim. No library code changed. Previous exact energy-bound sourceCI
46328245820 independently verified SUCCESS;952localtests/671compile/moment/diff
PASS remain the applicable source gate. No separate typecheck. Finaldiffcheck.

Native35966.87766783158s/cap36500/headroom533.1223321684229s unchanged. No study
or watcher launched; Brave/Docker/OrbStack and unrelated processes untouched.
4K, physical current/functional, response/electronic/energy grids, matched
isotropic reference and rights-cleared public cold start remain open.
The actual scientific goal is incomplete.

## Exact saved-data recipes

Python3.13 from repository root, no-O, local accepted inputs required. Output
must be fresh. Run the context check after the first script, before adoption.

```python
import json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'conditioning_target001_result.json';assert not out.exists()
m,r,pins=accepted(R/'temperature_block_resolvent001_manifest.json',R/'temperature_block_resolvent001_result.json','resolvent','block-resolvent-readback.json')
assert r['independent_persisted_recheck'] and r['independent_full_matrix_recheck']
targetpath=R/'energy_gap_material001_result.json';target_identity=identity(targetpath);target=json.loads(targetpath.read_text())
for item in target['inputs']+target['source']:assert identity(Path(item['path']))==item
assert target['temperature_kelvin']==2 and m['temperature_kelvin']==2
path=Path(m['cwd'])/'corrected-residual.bin';assert pins[str(path)]==identity(path)
values=vector(path,sum(m['counts']));square=sum(F(v)**2 for v in values)
upper=sqrt_upper(outward(square,True));lower=math.sqrt(float(square))
if F(lower)**2>square:lower=math.nextafter(lower,0.)
assert F(lower)**2<=square<=F(upper)**2
radius=min(row['sufficient_gap_radius_lower_Ry_by_fraction']['1/400'] for row in target['grids'])
rho=F(radius);eta=F(upper)
qmax=outward(1-eta/rho,False)
rows=[]
for q in (.25,.5,.75,.9,.95,.99):
 qf=F(q);selfmax=2*((1-qf)*rho-eta)/rho**2;contractmax=(1-qf)/rho
 rows.append(dict(proposed_q0_upper=q,
  nonlinear_K_selfmap_ceiling_lower=outward(selfmax,False),
  nonlinear_K_contraction_strict_ceiling_lower=outward(contractmax,False),
  nonnegative_K_compatible_with_stored_point=selfmax>=0 and contractmax>0))
examples=[]
for q,k in ((.9,3e6),(.95,5e5),(.99,0.)):
 qf,kf=F(q),F(k);sm=(1-qf)*rho-eta-kf*rho*rho/2;cm=1-qf-kf*rho
 examples.append(dict(HYPOTHETICAL_q0=q,HYPOTHETICAL_K=k,
  selfmap_margin_interval=[outward(sm,False),outward(sm,True)],
  contraction_margin_interval=[outward(cm,False),outward(cm,True)],
  satisfies_if_inputs_were_certified=sm>=0 and cm>0))
check_pins(dict(files=list(pins.values())));assert identity(targetpath)==target_identity
result=dict(scope='Measured stored-vector scale and hypothetical conditioning feasibility; not a root or true residual certificate',
 count=len(values),stored_vector_norm2_interval=[lower,upper],stored_vector_infinity=max(map(abs,values)),
 target_gap_radius_Ry=radius,zero_K_q0_strict_ceiling_lower=qmax,
 nonlinear_feasibility=rows,hypothetical_examples=examples,
 actual_eta_certified=False,actual_q0_certified=False,actual_K_certified=False,
 conditioned_equilibrium_verified=False,physical_response_verified=False,
 checked_resolvent_identities=len(pins),inputs=[identity(path),target_identity],
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_factor_readback import vector
start=time.perf_counter();path=R/'conditioning_target001_result.json';result=json.loads(path.read_text())
assert 'target_and_resolvent_same_state_and_diagonal' not in result
m=json.loads((R/'temperature_block_resolvent001_manifest.json').read_text())
cm_path=R/'compact_response_2k001_manifest.json';cm=json.loads(cm_path.read_text());target=json.loads((R/'energy_gap_material001_result.json').read_text())
assert identity(cm_path) in target['inputs']
statepath=Path(cm['statepath']);assert statepath==Path(m['upath']).with_name('compact-state.bin')
pins={x['path']:x for x in m['files']}
for p in (statepath,Path(m['diagonal_path'])):assert pins[str(p)]==identity(p)
n=sum(m['counts']);assert cm['counts']==m['counts']
assert vector(statepath,5*n)[4*n:5*n]==vector(Path(m['diagonal_path']),n)
result.update(target_and_resolvent_same_state_and_diagonal=True,
 context_inputs=[identity(p) for p in (cm_path,statepath,Path(m['diagonal_path']))],
 additional_context_check_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
path.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(result['additional_context_check_cost']))
```
