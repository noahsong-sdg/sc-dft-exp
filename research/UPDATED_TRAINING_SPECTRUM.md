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
