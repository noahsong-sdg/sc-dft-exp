# Bounded complete joint projections and covariance

## Problem and traced cause

The accepted full stored-kernel calculation gives a Frobenius operator upper
bound6.233281031966923. That sufficient bound cannot establish contraction.
joint_proof_stream.engine calls joint_column_tile_proof.columns, which combines
the signed same-side/cross-side expressions correctly but returns only column
squared norms. Their sum loses correlations between input columns. In simple
terms, several large columns need not reinforce the same vector direction.
This is a limitation of that bound, not a demonstrated error in its calculation.

## New arithmetic path

joint_projected_tile.projected_columns retains the two signed Z_s expressions
from the frozen columns helper and evaluates

    Y_s = S_s^T [indicator(s != input_side) G D + Gram_s Z_s].

It stacks BOTH output sides for each input tile. All W/N/Gram/H/G/rawP/C D0/
Q D0/derivative intervals retain their original meanings. Exact stored S points
are checked for finite binary64 representation. There is no U=AQ, D=D0,
perfect inverse or exact orthogonality assumption. Transform widths are1..32
per side, rank1..64, input tile1..256; no full-coverage inference is made.

The new tile_covariance evaluates the complete stacked Y Y^T, INCLUDING
cross-output-side covariance. It splits the input width into pieces≤64 to obey
the qualified native interval-product inner dimension. Piece endpoint sums use
exact Fraction arithmetic; final endpoints round outward. It retains at most
64projected rows by256columns and a64-by64 small matrix. These are structural
bounds, not a measured material RAM/runtime result.

covariance_norms uses the existing exact symmetry-intersection/Gershgorin helper
with an identity transform to bound the spectral square above and diagonal
trace below. A true covariance is PSD even for rank-deficient Y: zero is a
valid trace lower bound when interval lower trace is negative. Negative upper
diagonals/spectral upper or disjoint transpose intervals reject the supplied
context. The helper is conditional on genuinely enclosed covariance inputs;
it does not establish positivity of an arbitrary supplied interval matrix.

The result supplies Y norm inputs to projected_error_bound.operator_bound,
which additionally requires the COMPLETE original E Frobenius bound and
independently justified positive basis-Gram eigenvalue endpoints. Omitted
basis directions remain in the full remainder. See the all-block proof in
JOINT_PROJECTED_BOUND_DESIGN001.md. A selected basis cannot silently truncate
the original operator; an inconsistent negative final square is rejected.

## Why this implementation

A separate90-line module preserves historical source bytes and accepted pinned
parents. Reusing the existing strict native endpoint product gives explicit
formation/accumulation enclosures without assuming a new ordinary-float
covariance producer is exact. Exact small endpoint sums avoid a large resident
projected matrix. Inverting the full original-U Gram is unsuitable given the
saved~1e14 singular ratios; a stable selected basis retains the full-space
remainder instead. Gershgorin can still be conservative, and interval dependency
can widen these bounds. No unmeasured improvement or runtime is claimed.

## Independent tests and adjacent boundaries

Six focused tests pass. An unequal2+3state/rank2fixture independently constructs
Bnew=T B0 and E densely with exact rationals, arbitrary noninverse W0/Ws,
Q different from U, D different from D0 and nonorthogonal transforms of unequal
widths. Every projected entry and full covariance entry encloses that separate
dense result, including nonzero cross-side entries. All principal minors of
q²I-E^T E are checked nonnegative exactly, establishing the final spectral
inequality for this small fixture without trusting an eigensolver.

A complete diagonal fixture has full Frobenius>1 while the enclosed covariance
supports a projected operator bound<1. This is evidence of method capability,
not a niobium contraction result. Additional controls enumerate all64signed
corners of six independently varied projection inputs; exercise137columns
(native pieces64+64+9) with signed intervals; hit maximum64stacked rows and
256columns; reject invalid shapes, transforms, inexact integer points,
nonfinite data, inconsistent symmetry and negative covariance upper bounds;
and retain a PSD zero trace lower bound when justified.

This module owns neither material loading/provenance nor missing/stale parent
checks, coverage persistence or global adoption. Those belong to a future
explicit owner and must be tested there. No new material job, kernel call,
full projected norm, root, physical response or extra-budget admission occurs
in this slice. The next material pilot must cover BOTH input orientations with
matched accepted proof/Gram/transform provenance and measure interval width,
runtime and memory before a complete pass is considered. Exact successful
public source CI and a prospective budget/value admission remain prerequisites.


## Local verification before publication

Final focused6testsPASS0.316s (earlier5-test iterationPASS0.502s). Full
`python3.13 research/macos_research_checks_v2.py` PASS1031tests232.648s;
outer232.96s,196853760B (~187.73MiB) maximum resident set. All706top-level
researchPython files compiled with py_compile(doraise=True); moment_refinement.py
and git diff --check PASS. The full suite includes native build fixtures;
no separate typecheck is configured. Public source CI is pending this publication
and must be verified before material admission. Exact source/test/log identities
are in joint_projected_tile001_local_checks.json. No frozen source changed.
Guarded native ledger38824.70178312296s/cap41000 unchanged; tests/preparation/
model/publication additional. No material job is active; goal incomplete.
