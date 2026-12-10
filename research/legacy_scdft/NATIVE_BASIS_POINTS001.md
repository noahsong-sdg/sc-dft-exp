# Explicit formation error for native basis factors

The demonstrated projection uncertainty comes from applying the late transform
S to independently enclosed old G=U^T A sums. Direct U*S formation restores tight
selected projections, but its outputs are intervals. A native producer consumes
binary64 point factors. Replacing each interval with a point and declaring zero
formation error would change the mathematical target and discard uncertainty.
No existing accepted producer is changed or newly accused of doing this.

In plain terms, a point is a convenient input for native matrix multiplication,
but it is not the entire interval it represents. Its distance from either end
must remain in the error budget. A half-subnormal example makes the requirement
concrete: [0,tiny] rounds at its midpoint to0, while tiny times a large finite
native entry is far larger than the dot-product underflow allowance.

native_basis_points.point_tile converts a directions-by-states interval tile
into point rows, row point maxima and explicit row formation-error maxima. It
forms each midpoint using exact rational arithmetic before rounding, then
bounds the distance to BOTH endpoints. Each row error is rounded upward. Finite
exact binary64 endpoints, ordered pairs and the existing64direction/256state
protocol are required. Nonfinite/ragged/stale/over-limit inputs are rejected.
Signed zeros/subnormals are valid; midpoint formation never adds endpoints in
binary64, so two largest finite endpoints do not overflow.

The existing joint_summary_tile_enclosure.coefficients already propagates
nonzero factor errors. For one row its error budget is alpha*Amax+beta*Aerror+c,
with alpha including count*factor_error and beta including
count*(point_maximum+factor_error). The tests connect the new output to this
actual owning arithmetic path and compare against exact original U*S targets
and perturbed native A entries. Original U's zero-error declaration remains
correct for its existing exact stored-point target.

This is the smallest preparation for the demonstrated direct-projection route:
one pure bounded arithmetic helper plus tests. It does not alter the frozen
formation helper, native protocol or historical factor semantics. Supplying
intervals directly would require changing the native producer and dot-product
proof; silently dropping interval widths would fail the explicit invariant.
There is no IO, global maxima aggregation, fallback basis, inverse fitting or
material adoption in this helper. A future full producer must accumulate maxima
and errors over EVERY output state, bind source/state/kernel contexts, qualify
native arithmetic and persist complete coverage before using these enclosures.

Four focused regressions PASS (0.056s): midpoint-to-zero formation error,
original exact-factor/dot-envelope integration, finite-extreme/subnormal/
adjacent-endpoint coverage, and invalid/stale protocol including exact64x256
boundary. Existing native fixtures, full local suite, Python compilation,
moment replay and exact public source CI are required final gates; publication
of this source alone does not qualify a material run.

No new physical kernels, guarded run, budget increase or system changes are
admitted here. The current346receipts/41616.82373191463s/cap42000 remain unchanged.
Complete full-basis regeneration has not been priced/admitted; the previous
unchanged native pass's991.452s is not a supported forecast inside383.176s
headroom. A new source-qualified producer, representative measured forecast,
scientific-value/resource decision and prospective public manifest must precede
any launch. Even accurate full116 moments could reject that family's Frobenius
certificate; they would not prove a physical response by themselves.

Scientific objective remains active/incomplete. Brave/Docker/OrbStack untouched.

## Source qualification complete

Exact source f1a7db055b2b7d1a9fc74657fb5df558f239305b passed
CI46438834410:1096tests215.047s,10platform skips, all four new tests ran
and passed, moment replay passed. Final local1096tests226.498s/outer226.77s
passed without skips; peak190103552B (~181.30MiB),zero swaps. All739 research
Python files compiled with doraise (0.679158s), moment replay and git diff check
passed. No separate typecheck configured. These checks include native fixtures;
they are additional verification cost, not a new physical kernel/guard receipt.
Read native_basis_points001_local_checks.json and public_ci.json.

Review of the committed execution path confirms row errors enclose every exact
formed value when the parent intervals do; coefficient integration retains
factor error even for zero midpoint; signed zeros do not affect numeric bounds;
finite extreme midpoint formation stays rational until final conversion.
Caller-owned complete state aggregation/provenance/native finite-arithmetic
premises remain necessary. No material maxima, full projections or inverse are
qualified by these source checks.

Next: publish a bounded saved-material conversion pilot at both sides before
forecasting a complete point-factor file. Then bind complete point maxima/error
maxima to all134807states, source and formed parent before a native projection
producer is admitted. Do not infer global maxima from pilot tiles, alter frozen
original U, or increase the native cap without a measured cost/value decision.
