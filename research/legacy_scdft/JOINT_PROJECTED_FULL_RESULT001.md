# Complete projected pass001 — accepted result and failed fixed contraction criterion

All134807input columns/528tiles completed,32projected rows and16896independent exact controls. The stored-kernel operator upper improves from6.233281031966923 (Frobenius) to4.62674991600159. Full projected covariance spectral-square upper3.9031980127262456 (old Gershgorin5.701169671628235); trace lower21.350181580234796. Kernel construction and physical response remain unqualified.

## A lower witness rules out this particular certificate

This is more informative than a large upper bound. Define E=I-Bnew J for the CURRENT chosen2K stored-kernel problem, Z=blockdiag(U_s S_s), Y=Z^T E. For column z_i of Z, (YY^T)_ii=||E^T z_i||2² <= ||E||2² ||z_i||2² <= ||E||2² b, where the accepted original Gram bound gives b=1.0000002347904218.

Accepted covariance diagonal lower at zero-based row18 is3.723725932258308. Therefore ||E||2² >=3.723725932258308/b > (19/10)². The last inequality was checked with exact rational binary64 endpoints, without a floating square root. The current operator norm is ABOVE1.9, not merely insufficiently bounded from above. The witness JSON and exact publication recipe identify all inputs.

Stop attempts to rescue this FIXED one-step unweighted Euclidean contraction certificate by tighter bounds, more selected directions or smaller radius. They cannot make its actual norm below1. This does not prove solver divergence, absence of an equilibrium root, inaccurate gap values, failure of other norms/inverses or any physical nonexistence. No symmetry, perfect inverse, U=AQ or exact whitening assumption is used.

## Actual execution and acceptance cost

One guard PASS1409.3939762921073s/1950 (23.49minutes), individual peak104660992B (~99.81MiB), sampled group106430464B (~101.50MiB). Engine1331.2684095422737s; prepare0.6435267920605838s. Normal-pressure gate passed. Session1949 terminal0; owned PIDs30206/30525/30526/34918 gone. Zero new SCTK kernel calls. Saved column payload69,021,184B, rechecked in bounded<=256-input tiles.

Full receipt charged FIRST in public61105c2. All339terminal receipts reconciled: new40315.22365270648s/cap41000, remaining684.7763472935185s. Historical11357.646588291973s separate; combined51672.870240998454s. No capincrease/retry/extension.

Staging83.32s outer/79.81204004213214s internal,66207744B outer peak. Accounting0.23s/40583168B. Saved readback1122 terminal0:266.02s outer/265.93016637535766s internal,89194496B peak. Separate persisted recheck78571 terminal0:268.54s outer/264.95151470787823s internal,89243648B outer peak. Both analyses include all134807records and16896exact controls; full covariance, spectral/error bounds and output identities agree. Standard accepted-parent validation passes3801pins. These analyses/staging/accounting are EXTRA unguarded cost; quiet waits, source tests/CI, model/publication are also additional, not zero.23.49minutes is guard wall, not end-to-end accepted physical-response cost.

Exact numerical sourcebd427e7/CI46380941733 SUCCESS1050tests258.260s/moment. Local1050tests217.304s, sixfocused0.695s,713Pythoncompile doraise/moment/diff PASS; separate typecheck not configured. Exact executed/prospective recipes are in JOINT_PROJECTED_FULL_ADMISSION001.md and JOINT_PROJECTED_FULL_EXECUTION001.md. Final publication diff check passed. Frozen source/parents were unchanged.

## Consequence for the scientific goal

The complete calculation and persisted validation fit commodity-laptop memory comfortably. The limiting issue for this certificate is the chosen inverse/norm, not memory or lack of extra precision. Further heavy allocation needs a justified different metric/inverse or another response-error argument, with independent controls and measured value. No additional run is admitted here. Close the declared current/functional/reference bridge before presenting a physical response.

Kernel-construction error, qualified eta/equilibrium radius, current/functional assumptions,4K/8.05K/reference,1% total numerical uncertainty and rights-cleared public cold start remain open. The full two-week scientific objective is NOT achieved; this is a reproducible stop decision for one numerical path.

## Public witness replay

From a repository checkout, this exact endpoint check needs only the two public JSON files, not private raw payloads. It verifies the displayed rational inequality; the validity of the enclosures still depends on the accepted source/input chain.

```python
import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/joint_projected_full001_result.json').read_text())
m=json.loads(Path('research/joint_projected_full001_manifest.json').read_text())
lo=r['measured']['covariance_intervals'][18][18][0]
assert F(lo)>F(m['basis_gram_upper'])*F(19,10)**2
print('Exact stored-kernel contraction counter-witness PASS')
```

## Exact executed publication/witness recipe

```python
import json,re,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward
began=time.perf_counter();mp=R/'joint_projected_full001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);rp=R/'joint_projected_full001_result.json';r=json.loads(rp.read_text());v=r['measured'];account=json.loads((R/'joint_projected_full001_terminal_accounting.json').read_text())
assert r['terminal_guard_pass'] and r['independent_persisted_recheck'] and r['independent_persisted_column_checks']==134807 and r['independent_exact_entry_controls']==16896
summary=json.JSONDecoder().raw_decode(Path('/tmp/sc-dft-joint-projected-full001-accept.log').read_text())[0];assert summary['result']==identity(rp)
row=max(range(32),key=lambda i:v['covariance_intervals'][i][i][0]);ell=F(v['covariance_intervals'][row][row][0]);b=F(m['basis_gram_upper']);assert ell>b*F(19,10)**2
recipe=root/'publication-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
witness=dict(result=identity(rp),manifest=identity(mp),row_zero_based=row,covariance_diagonal_lower=float(ell),basis_gram_eigenvalue_upper=float(b),norm_square_lower=outward(ell/b,False),norm_exceeds_exact_rational='19/10',exact_inequality_verified=ell>b*F(19,10)**2,derivation='Y=Z^T E; (YY^T)_ii=||E^T z_i||^2 <= ||E||_2^2 ||z_i||^2 <= ||E||_2^2 b',scope='Chosen2K stored-kernel E=I-Bnew J at g0, one-step unweighted Euclidean contraction criterion only',kernel_construction_error_enclosed=False,physical_response_verified=False,publication_recipe=identity(recipe))
(R/'joint_projected_full001_norm_witness.json').write_text(json.dumps(witness,indent=2)+'\n')
costs={}
for kind,tmp,session in [('readback','readback',1122),('acceptance','accept',78571)]:
 text=Path('/tmp/sc-dft-joint-projected-full001-'+tmp+'.log').read_text();wall=float(re.search(r'^\s*([0-9.]+) real',text,re.M)[1]);rss=int(re.search(r'^\s*(\d+)  maximum resident set size',text,re.M)[1]);costs[kind]=dict(session=session,exit=0,outer_wall_s=wall,peak_rss_bytes=rss,additional_unguarded_cost=True)
 (R/('joint_projected_full001_'+kind+'_execution.json')).write_text(json.dumps(costs[kind],indent=2)+'\n')
validation=dict(result=identity(rp),accepted_parent_pins=summary['accepted_pins'],persisted_column_checks=134807,exact_entry_controls=16896,complete_input_coverage=True,stored_kernel_operator_upper=v['stored_kernel_operator_bound']['operator_upper'],chosen_one_step_euclidean_contraction_ruled_out=True,norm_witness=identity(R/'joint_projected_full001_norm_witness.json'),new_guarded_total_s=account['new_guarded_after_s'],remaining_new_guarded_s=account['remaining_new_guarded_s'],full_space_norm_certified=False,physical_response_verified=False,publication_cost=dict(wall_s=time.perf_counter()-began,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
(R/'joint_projected_full001_validation.json').write_text(json.dumps(validation,indent=2)+'\n')
text=f'''# Complete projected pass001 — accepted result and failed fixed contraction criterion

All134807input columns/528tiles completed,32projected rows and16896independent exact controls. The stored-kernel operator upper improves from6.233281031966923 (Frobenius) to4.62674991600159. Full projected covariance spectral-square upper3.9031980127262456 (old Gershgorin5.701169671628235); trace lower21.350181580234796. Kernel construction and physical response remain unqualified.

## A lower witness rules out this particular certificate

This is more informative than a large upper bound. Define E=I-Bnew J for the CURRENT chosen2K stored-kernel problem, Z=blockdiag(U_s S_s), Y=Z^T E. For column z_i of Z, (YY^T)_ii=||E^T z_i||2² <= ||E||2² ||z_i||2² <= ||E||2² b, where the accepted original Gram bound gives b=1.0000002347904218.

Accepted covariance diagonal lower at zero-based row{row} is3.723725932258308. Therefore ||E||2² >=3.723725932258308/b > (19/10)². The last inequality was checked with exact rational binary64 endpoints, without a floating square root. The current operator norm is ABOVE1.9, not merely insufficiently bounded from above. The witness JSON and exact publication recipe identify all inputs.

Stop attempts to rescue this FIXED one-step unweighted Euclidean contraction certificate by tighter bounds, more selected directions or smaller radius. They cannot make its actual norm below1. This does not prove solver divergence, absence of an equilibrium root, inaccurate gap values, failure of other norms/inverses or any physical nonexistence. No symmetry, perfect inverse, U=AQ or exact whitening assumption is used.

## Actual execution and acceptance cost

One guard PASS1409.3939762921073s/1950 (23.49minutes), individual peak104660992B (~99.81MiB), sampled group106430464B (~101.50MiB). Engine1331.2684095422737s; prepare0.6435267920605838s. Normal-pressure gate passed. Session1949 terminal0; owned PIDs30206/30525/30526/34918 gone. Zero new SCTK kernel calls. Saved column payload69,021,184B, rechecked in bounded<=256-input tiles.

Full receipt charged FIRST in public61105c2. All339terminal receipts reconciled: new40315.22365270648s/cap41000, remaining684.7763472935185s. Historical11357.646588291973s separate; combined51672.870240998454s. No capincrease/retry/extension.

Staging83.32s outer/79.81204004213214s internal,66207744B outer peak. Accounting0.23s/40583168B. Saved readback1122 terminal0:{costs['readback']['outer_wall_s']}s outer/265.93016637535766s internal,89194496B peak. Separate persisted recheck78571 terminal0:{costs['acceptance']['outer_wall_s']}s outer/{r['post_guard_recheck_cost']['wall_s']}s internal,{costs['acceptance']['peak_rss_bytes']}B outer peak. Both analyses include all134807records and16896exact controls; full covariance, spectral/error bounds and output identities agree. Standard accepted-parent validation passes{summary['accepted_pins']}pins. These analyses/staging/accounting are EXTRA unguarded cost; quiet waits, source tests/CI, model/publication are also additional, not zero.23.49minutes is guard wall, not end-to-end accepted physical-response cost.

Exact numerical sourcebd427e7/CI46380941733 SUCCESS1050tests258.260s/moment. Local1050tests217.304s, sixfocused0.695s,713Pythoncompile doraise/moment/diff PASS; separate typecheck not configured. Exact executed/prospective recipes are in JOINT_PROJECTED_FULL_ADMISSION001.md and JOINT_PROJECTED_FULL_EXECUTION001.md. Final publication diff check passed. Frozen source/parents were unchanged.

## Consequence for the scientific goal

The complete calculation and persisted validation fit commodity-laptop memory comfortably. The limiting issue for this certificate is the chosen inverse/norm, not memory or lack of extra precision. Further heavy allocation needs a justified different metric/inverse or another response-error argument, with independent controls and measured value. No additional run is admitted here. Close the declared current/functional/reference bridge before presenting a physical response.

Kernel-construction error, qualified eta/equilibrium radius, current/functional assumptions,4K/8.05K/reference,1% total numerical uncertainty and rights-cleared public cold start remain open. The full two-week scientific objective is NOT achieved; this is a reproducible stop decision for one numerical path.

## Public witness replay

From a repository checkout, this exact endpoint check needs only the two public JSON files, not private raw payloads. It verifies the displayed rational inequality; the validity of the enclosures still depends on the accepted source/input chain.

```python
import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/joint_projected_full001_result.json').read_text())
m=json.loads(Path('research/joint_projected_full001_manifest.json').read_text())
lo=r['measured']['covariance_intervals'][18][18][0]
assert F(lo)>F(m['basis_gram_upper'])*F(19,10)**2
print('Exact stored-kernel contraction counter-witness PASS')
```

## Exact executed publication/witness recipe

```python
'''+Path(__file__).read_text()+'\n```\n'
(R/'JOINT_PROJECTED_FULL_RESULT001.md').write_text(text)
p=P/'CAMPAIGN_STATE.md';t=p.read_text();a=t.index('Complete projected full001 guard PASS');b=t.index('\n## ',a) if '\n## ' in t[a:] else len(t);t=t[:a]+'''Complete projected full001 ACCEPTED after both persisted analyses/standard parent
validation.134807columns/528tiles/16896exactcontrols; guard1409.393976s (~23.49min),
individual peak99.81MiB. Upper improves6.2333->4.626749916. Exact covariance
row18/Gram witness proves CURRENT chosen2K stored-kernel E norm>1.9: this fixed
one-step unweighted Euclidean contraction route is RULED OUT, not just loose.
Stop tightening this same certificate/basis/radius. Not solver divergence or
physical nonexistence; different metric/inverse or response-error method remains
possible. No extra run/cap increase/retry admitted; no owned study job active.
See research/JOINT_PROJECTED_FULL_RESULT001.md and norm_witness/validation JSON.
Next derive/price a justified alternative and close current/functional/reference
mapping before more heavy allocation. Kernel construction, eta/root, other
 temperatures/1%/public cold start and actual physical goal remain open.
'''+t[b:];p.write_text(t)
p=P/'README.md';t=p.read_text();a=t.index('The [complete saved-summary bound]');b=t.index('Earlier [layout]',a);t=t[:a]+'''The [complete projected bound](research/JOINT_PROJECTED_FULL_RESULT001.md)
now covers all134807columns with two persisted-data checks and no new kernels.
The guard took23.49minutes at99.81MiB individual peak RAM. Its upper improves
6.2333->4.6267, but a rigorously enclosed covariance row proves the CURRENT
chosen stored-kernel operator norm exceeds1.9. This rules out the fixed one-step
unweighted Euclidean contraction certificate; more precision or a smaller radius
cannot rescue it. It does not prove solver divergence, absence of a root or
physical nonexistence. A different metric/inverse or error method is needed.
'''+t[b:];t=t.replace('Current guarded native total is38824.70178312296s','Current guarded native total is40315.22365270648s');p.write_text(t)
with (P/'RESEARCH_LEDGER.md').open('a') as f:f.write(f'\n\n## Complete projected full001 accepted; fixed one-step Euclidean certificate ruled out\n\nBoth saved analyses1122/78571 terminal0, {costs["readback"]["outer_wall_s"]}s/{costs["acceptance"]["outer_wall_s"]}s outer; all134807records/16896exact controls/covariance/spectral/error/identities agree, standard accepted-parent check{summary["accepted_pins"]}pins PASS. Upper6.2333->4.62674991600159. Accepted covariance row18 lower3.723725932258308 divided by Gram upper1.0000002347904218 proves ||E||>1.9 via exact rational inequality. Stop this fixed one-step unweighted Euclidean certificate route; not physical nonexistence or solver divergence. No extra run/capincrease/retry admitted. Guard1409.393976s/~99.81MiB charged earlier; ledger40315.22365270648/cap41000 unchanged, remaining684.7763472935185s, historical11357.646588291973s separate. All staging/analyses/tests/wait/model/publication extra. Next justified alternative metric/inverse/error method plus physical current bridge, full objective incomplete.\n')
print(json.dumps(dict(validation=validation,witness=witness,costs=costs),indent=2))

```
