# Columnwise nonlinear bound001

## Traced requirement and derivation

CONDITIONING_TARGET_REVIEW001.md requires K controlling Bnew times Jacobian
variation in a Euclidean ball. The normalized occupation proof supplies ell_j
with |phi_j''|<=ell_j uniformly over real gaps. The earlier sufficient bound
||Bnew A diag(ell)||F combines all column contributions even though a unit pair
of perturbation/test vectors cannot place unit mass in every column. In simple
terms, that estimate may count many worst cases as if they occur simultaneously.
This is conservatism in the proposed certificate, not a production solver bug.
No existing frozen helper or physical behavior is changed.

For any FIXED matrix M=Bnew A, let s_j>=||M[:,j]||2² and ell_j>=sup|phi_j''|.
For e=g-g0 and arbitrary v, the mean value theorem and triangle inequality give

    ||M diag(phi'(g)-phi'(g0)) v||2
      <= sum_j ||M[:,j]||2 ell_j |e_j v_j|
      <= (max_j ell_j sqrt(s_j)) sum_j |e_j v_j|
      <= (max_j ell_j sqrt(s_j)) ||e||2 ||v||2.

The last step is Cauchy-Schwarz. Thus

    K <= max_j ell_j sqrt(s_j).

This is global in g if ell is global. It requires no orthogonal columns and no
inherited U=AQ or exact inverse. It can be attained by a single-column supported
pair for constant scalar second derivative. It is never larger than the
corresponding Frobenius sufficient bound sqrt(sum_j ell_j²*s_j); for n identical
weighted column norms, it improves that sufficient estimate by sqrt(n).
A1024-column exact fixture gives32-fold tightening. This is not an actual Nb
bound, runtime gain, physical accuracy result or proof that conditioning passes.

## Implementation and checks

column_curvature_bound.column_lipschitz_upper takes nonempty equal-length finite
nonnegative binary64 column-square uppers and curvature uppers. It evaluates
max(s_j*ell_j²) exactly as rational numbers, rounds the squared upper outward,
and uses exact-square checked upward square root. A positive underflow tail is
retained; nonfinite/missing/mismatched/negative/bool/string inputs reject.
As with existing squared-norm enclosures, a squared upper outside finite
binary64 range rejects rather than silently returning a finite certificate.

Three focused tests PASS0.002s: exact rational endpoint/sqrt checks including
subnormal products and zero columns; exact bilinear actions with signed,
nonorthogonal columns and an attained bound; invalid/mismatched contexts.
The proof, not those finite samples, establishes the inequality. Final gate
is recorded separately below. No material kernel or derivative evaluation error
is supplied by the scalar reducer. Caller must independently prove all entries,
errors, context and complete intended column coverage.

## Consequence for the next material calculation

Do not adopt partial column maxima as full bounds. Existing first64LEFT-input
columns cover RIGHT outputs completely, but allRIGHT-input columns only cover
first64LEFT outputs. A maximum across these pilot entries misses unvisited
outputs. Bnew also mixes outputs: direct A summaries do not become BnewA norms.
The saved old C represents a projection subject to formation errors; it cannot
be relabeled as the contraction needed for BnewA.

A joint full pass should retain per-input raw squared column sums, alongside
contractions required to enclose corrected columns of BnewA. Apply ell_j AFTER
enclosing each complete corrected column norm, then take a maximum. This
requires only O(n) additional scalar storage rather than a dense operator;
134807binary64 values occupy1078456bytes (about1.03MiB) per endpoint array.
The same per-column reduction can also sum corrected defect squares for q0,
with distinct input weights/formulas. Do not conflate q0 with nonlinear K.

Before admission: derive the exact BnewA low-rank action, recover/qualify old
projection formation or recompute its required projection in that SAME pass,
price contraction cost, preserve first64 controls in full mode, and bound all
normalization/true-D/kernel/residual errors. Full-space q0 and eta remain
mandatory. No automatic cap increase or full pass is authorized by this result.

Final local source gate:958tests PASS169.983s via macos_research_checks_v2.py;
675research Python files compile; moment_refinement.py and git diff --check
PASS. Native build/arithmetical fixtures are included in that suite. No separate
typecheck configured. No material native job launched or ledger charge added.
