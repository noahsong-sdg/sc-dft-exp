# Complete joint-defect projection: exact algebra and next evidence boundary

This is a derivation for the exact chosen stored-factor problem, not a material
norm result, source admission or permission for another run. Proof001 is live;
its sources, inputs and outputs remain untouched. The useful next action depends
on its terminal accepted result. No extra kernel sweep is required by this algebra.

## Traced execution path and missing evidence

joint_proof_stream.engine encloses complete H/G/rawP tiles and calls
joint_column_tile_proof.columns. That helper forms the two signed low-rank
corrections and returns column squared norms, but does not return projected
columns. Complete Frobenius squares discard correlations between input columns.
A Frobenius upper bound above one therefore cannot disprove operator contraction.
In plain terms, adding every column's size can overcount directions that do not
reinforce one another. Saved H/G/rawP contain the information needed to retain
some of those correlations; no kernel recomputation follows from this deficiency.

The old PROJECTED_ERROR_BOUND001.md cross-block expression needs extension to
both output blocks and the imperfect chosen inverse corrections. The following
identity traces precisely the CURRENT columns helper. It neither drops the
same-side block nor identifies mathematical D with stored D0.

## Exact all-block identity

Let the input column belong to block t in {0,1}. For each output block s define
K_s=U_s^T U_s (original-U Gram). All quantities below are real exact objects
whose binary64 inputs and interval enclosures must retain the current proof's
meaning. W0 and Ws are the chosen point matrices; they need not be inverses.
N_s is the certified I+Ws C_s D0_s U_s. Define for this input tile:

    P = W0 rawP
    V = W0 (Q_input D0_input)
    L_s = N_s P + indicator(s != t) Ws H
    Z_s = L_s D - N_s V - indicator(s == t) Ws (C_input D0_input)
    E_s = indicator(s != t) A_s,input D + U_s Z_s.

This is E=Bnew A D-(Bnew-I)=I-Bnew(I-A D), as implemented. G on a cross tile
is U_s^T A_s,input; the same-side A/G block is exactly zero. For any fixed stored
transform S_s, the intended projection is therefore

    Y_s = (U_s S_s)^T E_s
        = S_s^T [indicator(s != t) G D + K_s Z_s].

No U=AQ, exact whitening, symmetry of the chosen W, or perfect inverse is used.
The H/G/rawP and factor-formation/normalization/weight errors must propagate
through EVERY displayed operation. The stored-kernel construction error remains
outside this calculation, as in proof001. A new projected result cannot silently
inherit stronger physical/input claims than its parent.

## One projector for the complete operator

Use Zbasis=diag(U_0 S_0,U_1 S_1), with disjoint output supports, and stack
Y=[Y_0;Y_1] for every input column in LEFT-then-RIGHT order. Its Gram is block
diagonal. Accepted projected_gram_selection001_result.json supplies candidate
S_s and justified original-U Gram bounds; reconstruct and revalidate the chosen
candidate's provenance rather than treating stored singular values as a proof.
If each block's Gram lies in [a_s I,b_s I], use a=min(a_s)>0,b=max(b_s).

With Hbasis=Zbasis^T Zbasis, Qbasis=Zbasis Hbasis^(-1/2) is exactly orthonormal.
Orthogonal decomposition of every E v gives

    ||E||2^2 <= ||Qbasis^T E||2^2 + ||(I-Qbasis Qbasis^T)E||F^2
              = ||Hbasis^(-1/2)Y||2^2 + ||E||F^2
                - ||Hbasis^(-1/2)Y||F^2
              <= Fupper + Yop2upper/a - Yfro2lower/b.

Combine the five supplied endpoint bounds with the existing exact rational
projected_error_bound.operator_bound. Retain min(full Frobenius, projected)
only according to that helper's qualified behavior. Omitted U directions stay
in the full Frobenius remainder. A negative combined square is inconsistent
input evidence and must be rejected, never clamped into a certificate.

Crucially, complete Y Y^T includes cross covariance between output sides.
Two separate output-block spectral bounds do not supply that covariance.
Stack both projected blocks before forming each tile covariance. Both input
orientations must cover their entire counts exactly once.

## Bounded implementation hypothesis, not a runtime claim

The existing strict interval executable can form K_s Z_s and S_s^T times that
plus G D. Point intervals for exact stored S_s are appropriate; point intervals
for computed G or K are not. With16 directions per side, stacked Y has32 rows.
The executable inner dimension is at most64, while a proof tile has at most256
columns. Split each Y tile into at most64-column pieces before computing
Y_piece Y_piece^T; do not violate the native protocol or silently truncate it.
Add the small covariance endpoint matrices using exact rational sums, then
round outward. This retains only bounded tiles and a32-by32 aggregate.

The true covariance is symmetric PSD. Intersect independently valid transpose
intervals; disjoint intervals reject the context. Outward Gershgorin bounds
lambda_max(Y Y^T) from above and the diagonal trace bounds ||Y||F^2 from below.
PSD permits a trace lower bound of zero when an interval lower trace is negative;
a negative upper diagonal/trace contradicts the covariance premise. These are
conditional mathematical rules, not permission to repair inconsistent data.
Direct interval covariance avoids assuming a new floating-point direct-dot
producer's row errors are covered by the older covariance helper. It may still
be too wide or expensive; a bounded matched pilot must measure both first.

## Required independent evidence before adoption

A prospective version must pass exact rational dense fixtures with unequal
block sizes, both input orientations, noninverse W0/Ws, Q different from U,
D different from D0, signed same-side cancellation, and nonorthogonal S. Compute
E densely from its definition and Y independently as Zbasis^T E; check every
interval entry, all cross-side covariance entries and final spectral inequality.
Use a complete small fixture with Frobenius>1 but a valid projected bound<1.
Reject missing/stale parent, swapped block/column order, invalid Gram, omitted
covariance cross terms, truncated/duplicate coverage and partial output.

Before any material pilot/full projected pass: accept and charge proof001,
reconcile actual remaining budget, demonstrate need from its accepted bound,
pin the exact new sources/parents, pass full repository gate and exact public CI,
then publish a fresh measured-value admission/manifest. No automatic retry,
extra guard, cap increase, new kernel pass or root/physical adoption is implied.
Even q0<1 would still require a qualified eta and nonlinear radius inequality,
physical response/current assumptions, other temperatures, grid uncertainty and
rights-cleared public cold start to meet the campaign's actual goal.
