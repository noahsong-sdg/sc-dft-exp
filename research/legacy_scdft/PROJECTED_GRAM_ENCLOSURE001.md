# Certified small projection Gram bounds from original-factor intervals

## Missing link and execution path

PROJECTED_ERROR_BOUND001.md requires independently justified aI <= Z^T Z <= bI
with a>0. Its scalar operator_bound deliberately cannot infer these numbers.
Original-factor Gram intervals are the planned input, while a stored SVD point
is not an enclosure. Full-U singular ratios near1e14 make unrestricted inverse
whitening unsafe. In plain terms, nearly duplicate directions can amplify tiny
errors; choosing fewer directions is allowed because the operator bound keeps
the omitted directions in its full Frobenius remainder.

projected_gram_enclosure.projected_gram now consumes interval K=U^T U and a
finite stored transform S, defining Z=U S exactly. It has no material loader,
SVD, inverse, kernel call, process launcher or automatic candidate selection.
The actual material K intervals remain unavailable after pressure-rejected
admission001; this source change does not claim to have computed them.

## Exact enclosure and eigenvalue proof

Every binary64 endpoint and S entry is converted to its exact rational value.
The true K is symmetric, so transposed interval pairs may be intersected;
disjoint pairs contradict the input premise and are rejected. The code computes
interval products K S then S^T(K S) by exact signed scalar multiplication and
addition. Repeated appearances of K can widen these intervals but cannot make
them exclude the true H=S^T K S. No independence assumption is needed.

For each row i let rho_i=sum(j!=i) max(abs(H_ij_lower),abs(H_ij_upper)).
Gershgorin gives every eigenvalue of the true symmetric H within

    a=min_i(H_ii_lower-rho_i), b=max_i(H_ii_upper+rho_i).

Only final binary64 endpoints round outward, using the existing exact checked
helper. positive_lower_bound reports whether the outward a is strictly positive.
A nonpositive result cannot be fed to an inverse-based certificate; it does not
prove rank deficiency. Zero or dependent S columns consequently cannot create
a false positive certificate. Asymmetric supplied intervals are permitted only
when they admit a shared symmetric value. Physical-factor uncertainty must
already be in K if it is to be covered; this function cannot manufacture it.

The two-step contraction costs O(r*r*p+r*p*p) interval operations, storing only
rank-scale matrices. This avoids an O(r*r*p*p) four-index expansion or inversion
of the whole Gram. Gershgorin is conservative: failure can justify a different
well-conditioned S, but never an unverified replacement eigenvalue. No claim
of optimal tightness or measured material runtime is made.

## Verification and downstream boundary

Four focused tests pass: independently form (U S)^T(U S) in exact rational
arithmetic, check interval containment and the2x2 characteristic-polynomial
PSD inequalities for H-aI and bI-H; reject uncertain full basis while accepting
a selected direction; check underflow outward rounding, symmetric intersection,
JSON round trip and malformed/nonfinite/contradictory inputs. These are algebraic
controls, not a material norm. Full suite and final gate results recorded below.

Next material use requires fresh public admission for actual K intervals, then
actual matched S and its identities, positive bounds, enclosures of projected Y
and total Frobenius square, plus the imperfect-inverse/formation errors. Neither
this helper nor a positive small Gram proves full-space conditioning, a nonlinear
root bound, the1% response target, functional validity or public cold start.

Final local gate: python3.13 research/macos_research_checks_v2.py PASS879tests
164.960s, including native build fixtures;636researchPythonfiles compiled via
py_compile(doraise=True), moment_refinement.py and git diff --check PASS.
No separate typecheck configured. These costs are additional, with no native
study run or new admission. Native35859.993869165744s/cap36500 unchanged.
