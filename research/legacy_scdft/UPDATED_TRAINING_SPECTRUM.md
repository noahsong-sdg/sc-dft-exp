# Diagnose the changed training residual before more kernels

The60-column candidate fails complete-row contraction despite E60*v<=1.08e-14
on all nine original training-derived directions. This rules out failure to
remove those selected directions in the measured rows. It does not identify
all remaining error or prove a global conditioning mechanism. All old/new
heldouts already viewed remain validation history.

The next question is whether the *updated* residual on original rows1:64 has
a small dominant right subspace. Reusing the old training spectrum cannot
answer it. No new material kernel sweep is needed: the retained first64kernel
rows, original U51, accepted nine A actions and accepted C60 determine
E60[1:64,:]=(A[1:64,:]+U60[1:64,:]*C60)*D.

updated_spectrum_run.py constructs a separate analysis input view: Q=[Q51,trial9],
U=[U51,Atrial9], C is a byte-for-byte copy of accepted C60, and state bytes are
unchanged. Only the view's declared rank changes51to60; this is not a new
native physical state or adopted solver basis. Merged streams are bounded to
1MiB copy buffers, exact sizes and pinned identities; originals stay unchanged.
The frozen defect_row_spectrum.f90 is freshly compiled, retaining the same
64-row diagnostic/Gram/leading-three-direction rule and kernel orientations.
No new Fortran variant, kernels, temperature or physical normalization.

updated_spectrum_readback.py retains the independent Gram/eigenpair/eigenvector,
row1norm, scalar direction-action, sampled basis overlap, A-only kernel baseline
and finite/shape checks. It additionally compares every component and norm of
training rows1/32/64 with the accepted nine-row inverse diagnostic. Element
comparison uses fixed1e-12*(1+abs(reference)); this is an arithmetic consistency
check, not an outward bound. Full64row agreement with another physical solver
is not claimed. The other six reference rows are not used for training checks.

Native fixture uses canonical eleven-column Q/U and independently formed B*J
from the sixty-column diagnostic toy. It checks merged Q prefix/payload,
actual spectrum executable/readback, changed reference rejection and stale
output/control/cwd/console/final input pin boundaries. The underlying frozen
native fixtures also cover exact two-mode eigenvalues, overlap and stale payloads.

## Prospective analysis001 only

90s cap,120continuous normal-pressure seconds,3GiB group/workspace, one heavy
owner. No material kernels or inverse adoption. Current charged native/material
wall23177.884741212558s/25200 leaves2022.1152587874418s; worst90 leaves
1932.1152587874418s. Stop on guard/provenance/shape/numeric failure; no automatic
retry, enrichment, fullnorm sweep or budget expansion. Brave/other study untouched.
This diagnoses training residual only; any proposed further basis change would
need its own independent checks, prospective resource admission and fresh
registered validation rows before computing their results.

Staged analysis0011990pins; separate parent staging/merged-view copy
2.983929959125817s. Previous result75853d5 CI46154288853PASS.

Final source gate342testsPASS58.675s including native fixture builds;326Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

## Analysis001 accepted; trial-only preparation admitted

TerminalPASS6.8599914577789605s/310673408B (~296.28MiB),1990staged/2007closure
pins, exact receipt/watcher/output hashes checked. Shared training row elements
match accepted E60 bitwise (maxerror0). Independent Gram/eigenpair/action/overlap
and A-only baselines PASS. Sourcecd033f4 CI46154642603PASS.
[Result](updated_spectrum001_result.json).

Largest1/3updated training energy fractions0.9995663143686925/0.999976818496677;
three selected eigenvalues2.6973597552388576e-5,1.964302067188452e-4,
0.5439821478719523. Their squared Q60 projection norms1.8454e-6/1.0168e-6/
2.0495e-6. Orthogonality4.21e-12; sensitivity actionerror7.15e-14.
Updated training maximum27.457857475655597 still exceeds1. These are limited
training diagnostics, not a global low-rank/error claim. Inference: testing
three new mapped directions is more justified than repeating the original nine.

Admit only updated-trials-001 using frozen sensitivity_enrichment.py: twice
reorthogonalize D*v against all60existing Q columns, verify reconstruction and
orthogonality, write3new trial inputs. No A actions, W/inverse adoption or
native physical context qualification. The merged analysis view lacks compact W;
a future native context must explicitly bind accepted W60, Q60/U60 and original
state before it could be used by a native action driver.

90s/quiet120/3GiB; charge23184.744732670337s/25200 leaves2015.255267329663s;
worst90 leaves1925.255267329663s. No automatic retry/kernel sweep/expansion.
Reuse existing frozen tested producer;342testsPASS58.675s/326Python/native
fixtures/moment/diffcheck PASS, no new source changes for this preparation.

### Register any next validation before action/candidate results

For a possible subsequent63-column candidate, report training1/32/64 and fresh
left67/22289/55723, right3/22646/56616 (global66870/89513/123483). The matching
geometry formulas are min(67,left),ceil(left/3),ceil(5left/6), and3,floor(right/3),
floor(5right/6). These rows have not been used in the preceding inverse row
diagnostics. Existing viewed validation rows remain history. Any tested complete
row>=1 rejects the candidate for unweighted contraction; no tuning on new
validation results. A sampled pass alone never certifies full space/outward error.
No such material/inverse pass is admitted by this checkpoint.

Trial preparation2007pins, parentstage2.1375870001502335s separate workflow cost.

## Updated trial preparation001 accepted

TerminalPASS11.727362958714366s/107184128B (~102.22MiB),2007staged/2014closure
pins, exact receipt/watcher/output identity checked. Source10d4a79
CI46154938245PASS. Three mapped targets have squared existing-basis fractions
4.03e-6–8.17e-6, residual norm fractions>=0.9999959. Twice MGS yields maximum
orthogonality5.230131363117195e-18 and reconstruction3.995262008985904e-16.
[Result](updated_trials001_result.json). No A action, native context, augmented
inverse, global error or physical response accepted. Charge23196.47209562905s/
25200 leaves2003.5279043709495s. All owners terminal.

### Next concrete execution path, not an admitted material pass

Prepare a distinct compact60 native input context using the accepted merged
Q60/U60/state, accepted W60 from resolved-inverse-001, and these three new trials.
Verify byte identities/shapes and preserved operator/gap/Z/derivative lineage.
The rejected W60 is only a diagnostic preconditioner, never an adopted inverse.
For a later63-column diagnostic, the baseline projection P60 can be composed
row-by-row from frozen complete P51 and accepted extra P9 with bitwise replay;
C60 and original state stay unchanged. Copy/interleave in bounded buffers.
Do not alter the already pinned analysis view to insert missing W.

Then a distinct three-input action variant can reuse the frozen accumulation
core and physics, changing only saved validation indices to the registered set.
Compute only the three missing A/P actions, not all twelve accumulated inputs.
Native read_compact_defect will require consistent Q60/U60/W60/state; a fresh
source build and selected pilot must precede complete-pass admission. The saved
old nine actions remain exact accepted inputs. A separate63-column diagnostic
can reuse the three-input small-matrix algebra with this60-column baseline.
No kernel pass/retry/inverse adoption/budget increase admitted by this checkpoint.
