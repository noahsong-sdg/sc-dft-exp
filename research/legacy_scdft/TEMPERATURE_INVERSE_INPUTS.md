# Matched 2 K inverse inputs

The rank58 full residual passes its original thresholds, but that does not bound
the equilibrium or response error. Building an inverse requires the derivative
of the same normalized occupation used to form U=AQ. Using the derivative of
the raw thermal occupation would silently change the Jacobian's normalization.
The old inverse driver's four-vector native-map format cannot supply this new
candidate's missing native Jacobian probe.

`temperature_inverse_inputs.load` follows accepted validation -> candidate/Z
parents, checks their closure and receipts through the existing accepted-parent
routine, reads the published preparation's pinned raw record and exact basis
metadata, and independently replays the full nonlinear residual. It requires a
passing full residual and equality with the recorded readback. Candidate and
basis contexts must match; the distinct full-action context remains separate.
It extracts start1, reconstructs `r = -action/(1+Z)-gap`, evaluates normalized D
on active states, and sets D/r to zero on inactive padding after rejecting
nonzero xi, gap or action there. The eventual run owner must pin the returned
closure and enforce fresh outputs and its own resource admission.

The derivative uses the analytic normalized occupation derivative, with an
exponential sech-squared tail and the exact zero-energy limit D=1. This agrees
with the frozen native solver convention without editing historical source.
Finite-difference tests independently differentiate the saved-array occupation
function; sign symmetry, zero-gap and low-temperature-tail checks supplement
the comparison. Loader controls cover changed readback, unaccepted residual,
stale basis temperature/context, changed published preparation, missing basis
pins and nonzero padding. Loader tests isolate accepted-parent and full-action
readback helpers; they are not a real-data run or independent revalidation of
those helpers.

This input adapter plus the streamed M builder provides the compatible route
without inventing a Jacobian probe or loading complete Q/U matrices. It does
not compute M, apply an inverse, establish a full-space norm/radius bound, or
produce a physical response. No real-data execution is claimed by this source
document. Existing failed 8.05 K conditioning tests remain separate evidence.

Source checks: seven focused input/matrix tests passed in 0.083 s; the required
macOS runner passed all 785 tests in 96.985 s, including native fixture builds.
All 571 research Python sources compiled; moment replay and diff whitespace
checks passed. No separate typecheck is configured. The preceding streamed
matrix source a988cfe42645a25c4a56b120adbc38cc1794774b also passed public CI
[46266232734](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46266232734).
