# Full 116-direction block basis is now qualified

Both complete58-direction blocks have certified positive Gram matrices. The
old±1e18bounds were inconclusive interval estimates, not evidence of rank loss.
Direct outward formation followed by exact spectral witnesses clears this
basis-certification obstacle without a new electronic or pairing kernel pass.

| Block | States | Directions | Gram eigenvalue lower | Upper | Condition upper |
|---|---:|---:|---:|---:|---:|
|1|66867|58|0.125|2.2275328299901727|17.82026263992138|
|2|67940|58|0.0625|2.4494535904804606|39.19125744768737|

The lower inequalities are strict. Disjoint side support gives a116-direction
block basis with overall condition below40. It is not exactly orthonormal;
actual Gram factors must be retained. This qualifies a candidate basis, not an
inverse, contraction, conditioned equilibrium, physical response or1%accuracy.
The96-direction family's prior Frobenius obstruction remains unchanged; no
claim is made that these additional directions remove it.

## What changed and why it works

The earlier conservative route first enclosed U^T U, then contracted it with an
ill-scaled stored transform S. Uncertainty grew before cancellation. The new
source-qualified helper forms each exact stored U*S entry with integer
superaccumulation, rounds it outward, and feeds those intervals into the existing
native interval product. Formation error is included; no point Gram is silently
assumed exact. Bounded tiles keep memory low and preserve all original artifacts.
This avoids another kernel pass or a new native arithmetic implementation.

Full direct accumulation reduced the bound scale from1e18to a few units, but
Gershgorin lower bounds remained-0.1916631039/-0.2887712380. That test loses
matrix correlations and cannot settle positivity here. The existing exact
fraction-free Sylvester helper resolves the saved small matrices instead.

Let M be the exact midpoint after transpose-interval intersection and r the
maximum exact row-radius sum. Then ||G-M||2<=r. Exact positive-definiteness of
M-(r+a)I proves lambda_min(G)>a. Tests at a=1/2,1/4,1/8,1/16 yield the passing
bounds above; failed tests are not used to infer rank loss. Radii are at most
1.6451067379419327e-13 and1.6239951617096245e-13. Independent exact rational
Schur/LDL elimination confirms all58positive pivots on both accepted shifted
midpoints, using a different algorithm from fraction-free Bareiss.

## Evidence and validation scope

[Full result](direct_gram001_result.json) covers all134807states and1054tiles,
with61132FIRST-state exact original-factor entry controls. The125100896Bformed
interval payload is retained locally and pinned; its layout is state-major,
58lower/upper pairs per state, side1then side2. No third-party raw data is newly
redistributed. All3810input identities match before/after.

A complete saved covariance replay uses a distinct struct reader and61132LAST-
state exact source-entry controls; both full Gram interval matrices match the
producer exactly. All10previous independently computed exact norm controls lie
on the corresponding diagonals. This fully replays the persisted covariance
and the declared source controls; it does NOT independently reform every U*S
entry. Remaining formation arithmetic comes from the tested exact integer
algorithm and audited layout. Its focused tests include severe cancellation,
subnormals, overflow cancellation, dependence and stale shape/protocol boundaries.

[Spectral witnesses](direct_gram001_spectral.json) and [independent LDL validation](direct_gram001_spectral_validation.json)
prove positivity on these full replay matrices. Existing arithmetic sources are
unchanged from exactb7298cd/CI46429703286SUCCESS:1092tests190.774s/10platform skips,
all5newformation cases ran; moment replay passed. Local1092PASS246.901s/no skips,
737py_compile/doraise, moment and diff passed. No separately configured typecheck.
The small spectral helper and its existing regressions are included in that gate.
No production source changed for the material run, so no repeated source suite.
All four concrete recipes compile and final git diff --check passes.

## Cost, ownership and public execution

Prospective admission/manifest/four recipe blocks downloaded-byte verified
at4604b4a before launch. Staging6.300881s/38748160B is additional. One420s guard
following120continuous normal-pressure seconds passed189.22863312531263s;
individual peak45875200B (43.75MiB), sampled group45875200B. Group samples are
2seconds apart and are not a continuous simultaneous peak measurement.
All owned PIDs16441/16767/16768/19074 exited; handle90888terminal0.

Whole346threceipt charged and published ate8a337e BEFORE numerical readback.
All346receipts reconcile: new41616.82373191463/cap42000s; historical
11357.646588291973s separate; combined52974.4703202066s;
remaining383.1762680853717s. No cap increase or retry.

Saved full covariance replay102.83s/47251456B (~45.06MiB), zero reported swaps;
internal102.725021s; handle50682terminal0. Exact spectral audit1.34s/32768000B,
zero swaps; internal1.250111s, handle19608terminal0. Independent rational LDL
2.43s/33308672B, zero swaps; internal2.387442s, handle55545terminal0. Their
prospective recipes/parents were publicly byte-verified at139f098 and8e8759b
respectively before execution. All are additional unguarded analysis costs.
Tests/CI/staging/quiet/model/publication are additional too; no complete accepted
physical-result cost or energy claim. Brave/Docker/OrbStack remained untouched.
No live study/watch or persistent worker remains.

## Next scientific requirement

Before a larger conditioning-moment pass, check whether the existing saved
cross-projection enclosures remain useful under the full58transform. Direct
Gram formation fixes one loss of correlation; it does not automatically fix
similar amplification in other projected inputs. Require a plausible route to
a sufficient full-space operator bound and measured information gain before
spending the remaining guard budget. No additional native action is admitted.

Gap conditioning/current functional,4K, derivative/electronic/energy grids,
matched isotropic/reference response and rights-cleared public cold start are
still open. The actual scientific objective remains incomplete.
