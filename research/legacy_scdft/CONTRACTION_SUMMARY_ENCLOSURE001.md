# Streaming contraction maxima and conditional endpoints

## Problem and traced cause

The frozen cross_projection_combined.accumulate_hg normalizes each tile and
accumulates H=C D A, G=U^T A and the weighted raw squares. It discards normalized
A and weighted A D maxima, which are needed to bound recurrence roundoff and
propagate upstream entry-formation errors. In plain terms, the point sums alone
do not say how much rounding they may contain. Reloading all tiles solely to
recover these maxima would add a pass; retaining the full kernel is unnecessary.

The versioned cross_projection_summary.accumulate_summary preserves the same
normalization and ascending paired contractions. In their existing loops it
records amax(j), the largest absolute stored normalized A entry for input j,
and vmax(1:2), the largest absolute stored A D entry in each orientation.
Added persistent storage is n+2binary64 values (~1.03MiB for134807states), not
an additional rank-by-state baseline copy. No measured material memory/runtime
comparison is claimed; the complete study driver has not been built or run.

Versioning preserves pinned historical source/receipts. This intentional frozen
core copy avoids changing the benchmark evidence or introducing indirection
into its qualified arithmetic. Amax and vmax must be zero at the first tile,
nonnegative/finite, correctly shaped and advanced with contiguous coverage.
At a partial LEFT prefix, RIGHT-input amax covers only visited LEFT outputs;
it is not a full-side bound. LEFT-input maxima for visited columns cover all
RIGHT outputs. Coverage metadata remains essential, and the core does not
certify completion merely by emitting a summary.

## Exact conditional scalar endpoints

contraction_summary_enclosure.dot_interval uses the qualified direct-dot radius
for stored factors plus the exact absolute entry-formation perturbation

    n*(max_left*error_right + error_left*max_right + error_left*error_right).

All four maxima/errors must be independently justified. Signed dots, negative
weights and cancellation need no modified rule. H needs actual CD maxima plus
CD/A formation errors; G needs actual U maxima plus U/A formation errors.
Computing amax does not supply these missing formation bounds.

For raw squares, let s=sum stored_v², and c be the computed ascending sum of
computed products. With k=2n,u=2^-53,eta=2^-1075, ku<1, the same direct finite
nearest/gradual arithmetic model gives

    |c-s| <= gamma*s + alpha,
    gamma=ku/(1-ku), alpha=k*eta/(1-ku).

When gamma<1, this yields

    (c-alpha)/(1+gamma) <= s <= (c+alpha)/(1-gamma).

Unlike n*max_v², the observed nonnegative sum makes this rounding magnitude
useful even when a safe maximum is loose or column magnitudes vary. Formation
error |true_v-stored_v|<=e adds n*(2*max_v*e+e²) to each side. Intersect the
lower endpoint with0, an independent sum-of-squares invariant; no signed
Frobenius expansion is clamped. Rational arithmetic and final outward rounding
cover underflow. Overflow/nonfinite intermediates, FMA/reordered sums or an
unverified roundoff environment invalidate the premise. The raw count is the
number of kernel pairs per orientation, not a side length.

## Verification and remaining work

Native regression compiles both frozen and new cores with-O2,
-ffp-contract=off,-fcheck=all. Every H/G/raw output is compared by transferred
int64 bits, including nondyadic inputs. Independent dyadic Python reconstruction
checks every amax/vmax in both orientations, unequal sides, tile tails1/2/3
and a single-row case. Stale summaries, negative/nonfinite values and invalid
shape/coverage/normalization are rejected before result output. Focused3PASS
1.645s. Scalar3PASS0.001s: all16signed factor-error corners for a signed dot,
all16sum-square error corners, nondyadic/underflow and huge-loose-max control,
invalid/excessive operation counts and nonfinite errors.

These components do not yet produce a material enclosure. Next requires a
fresh full-study driver/owner/readback and exact-source CI/prospective bounded
pilot, instrumentation of actual factor/normalization errors, covariance/Y
formation and full orientations, together with old C/imperfect inverse errors.
No run or cap increase admitted here. Full root/current/4K/1% grid/reference/
public-cold-start gates remain open.

Final local gate: python3.13 research/macos_research_checks_v2.py
PASS890tests167.921s including native build fixtures;641researchPythonfiles
compiled via py_compile(doraise=True), moment_refinement.py and git diff --check
PASS. No separate typecheck configured. Costs additional; no native study run.
