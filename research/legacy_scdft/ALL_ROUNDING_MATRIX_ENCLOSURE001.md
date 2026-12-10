# Archived small matrix: all-rounding enclosure001

## Root cause and scope

The archived block-resolvent producer did not record its runtime rounding mode.
Its source/build closure identifies binary64 CD formation, strict reference
DGEMM NN with alpha=-1/beta=0 and ascending multiply/add reductions, followed by
one diagonal+1. Prior STORED M RIGHT bounds explicitly required nearest/gradual
arithmetic; a later runtime check cannot establish an earlier environment.
In plain terms, the saved answers exist but one premise of their earlier error
bar was never observed. Existing conditional reports remain frozen.

A separate all_rounding_matrix_enclosure.matrix_interval uses a wider arithmetic
model covering all FOUR standard IEEE directions and FTZ/DAZ partial sums.
It does not assert which mode ran, change the native solver, assume an inverse
or infer U=AQ. It still requires the proven strict binary64 operation sequence,
no reassociation/FMA, actual complete factor extrema and finite intermediates.
Unsupported arithmetic is not magically certified by this broader bound.

## Derivation

Set eps=2^-52 (full binary64 spacing), tau=2^-1022 (least positive NORMAL).
For normal results, any standard IEEE direction differs from the real result
by at most eps*abs(real result). For subnormal/flush results, absolute allowance
tau suffices. A possibly subnormal running sum treated as zero by DAZ adds at
most tau; subsequent rounding adds at most eps*tau+tau. Thus the conservative
operation model is

    fl(op)=op*(1+delta)+epsilon, |delta|<=eps, |epsilon|<=3*tau.

This is a first-principles spacing/triangle bound, not a claim that an unobserved
runtime was nearest. Inputs C,D,U must be zero or normal; their exact nonzero
minimum magnitudes must prove minC*minD>=4*tau and minC*minD*minU>=8*tau.
Consequently rounded CD and its product with U remain normal under every
standard direction. DAZ cannot alter those operands; only the running sum
needs the extra underflow allowance. These premises are checked from ALL actual
factor values, not samples. All-zero contractions are exact but finite CD
formation is still required even if U is zero.

For a row/column containing n states, let c,d,u bound factor magnitudes.
With eta=3*tau, rounded CD satisfies

    eCD=eps*c*d+eta,
    maxCD=c*d+eCD.

A two-operation-per-term gamma bound gives

    q=2*n, gamma=q*eps/(1-q*eps),
    dot_error=gamma*(n*maxCD*u)+q*eta/(1-q*eps).

Adding n*eCD*u encloses the discrepancy from exact stored C*D*U. On a diagonal,
saved m=fl(s+1) needs an additional (eps*abs(m)+eta)/(1-eps), by solving the
forward bound using abs(s+1)<=abs(m)+error. Off-diagonal has no such addition.
Final endpoints are exact rational center plus/minus the total, rounded outward.
The same gamma bound also proves a conservative finite range for every product
and partial sum; CD formation gets a separate overflow check. Count budgets,
normal products, minima/maxima consistency and output finiteness must pass.

The bounds permit standard mode changes between operations, since each step has
the same uniform inequality. FTZ/DAZ is allowed only as just described, not an
arbitrary replacement of normal values. Source/runtime histories are not rewritten.

## Checks and next actual application

Two focused tests PASS0.004s. Independent Fraction-directed rounding simulates
nearest/up/down/toward-zero and optional FTZ/DAZ on signed/cancelling ordinary
and near-normal-underflow fixtures, with/without diagonal addition:48archived
paths. Exact target contraction lies inside every returned interval. Zero case,
missing/nonfinite/bool/invalid extrema, unproved normal products, excessive
intermediate CD/dot magnitudes reject, including CD overflow when U is allzero.
These finite checks support implementation; the spacing/gamma argument establishes
the general result. Full source gate is recorded below.

Next stream actual saved C/D/U minima/maxima for BOTH blocks, check the archived
producer/reference-BLAS/build identities, and enclose all archived M entries.
Then form N_s=I+W_s*(I-M_s) by exact signed interval arithmetic with the chosen
STORED W_s; do not assume W_s*M_s=I. This could avoid a native replay while
retaining a rigorous broader arithmetic model. No material norm/K/root or
physical claim is made by source publication alone. No native study admitted.

Final local gate:968tests PASS170.337s via macos_research_checks_v2.py,
682research Python files compile, moment_refinement.py and git diff --check
PASS. Native build fixtures included; no separate typecheck configured.
No material application or native launch claimed by this source gate.
