# Interval correction including the stored inverse residual

## Traced problem and scope

restricted_cross_screen.screen already includes the stored inverse residual in
its ordinary-binary64 point result. block_frobenius_enclosure.projected_square
requires independently enclosed L as an input, leaving the construction of L
unqualified. Joining the point screen to that function with degenerate point
intervals would silently discard formation uncertainty. Assuming W M=I would
also change the actual operator. In simple terms, the inverse is approximate,
and the proof must follow the calculation actually performed.

corrected_cross_enclosure.corrected_square closes this small algebraic join.
Every input is a mandatory finite ordered binary64 interval. It uses exact
rational endpoint arithmetic to compute

    R = I-W M
    L = W(H+C_input) + R C_input
    square = raw + 2 sum D_input² L G + sum D_input² L^T K L.

Only the L endpoints are rounded outward before passing to the existing signed
square oracle. No floating-point small-matrix product is assumed exact. Rank
is1..64 as in the native operator; dimensions must match, derivative intervals
must be nonnegative, and no missing uncertainty defaults to zero. Negative
signed squares remain visible rather than being clamped to a norm certificate.
Interval dependency can widen the result; no claim of tightness or completeness.

The exact identity is for T(A+U C_input)D_input, with
T=I+U W C_output D_output, M=I-C_output D_output U,
H=C_output D_output A, G=U^T A and K=U^T U.
Those identities and each input's enclosure require independent evidence.
The caller cannot substitute an unrelated stored small matrix or a sampled
partial contraction for a full operator. This includes the imperfect-inverse
term in the cross block; the full corrected operator still has same-side
residual blocks that require separate bounds.

This is chosen over another kernel pass because all these quantities are
small-system/saved-factor quantities. It is a reference interval calculation,
not a new material producer or a bulk-performance optimization. Historical
point and enclosure sources, pinned artifacts and public behavior are unchanged.

## Independent checks and remaining scientific work

Four focused tests PASS0.017s. A rectangular3x2 dense exact-rational operator
with rank2 factors and deliberately imperfect W is multiplied directly; its
squared norm lies inside the interval result and differs from the ideal-inverse
shortcut. All2187 endpoint/midpoint combinations of seven scalar uncertainties
are enclosed, checking both L and the signed square. Negative signed results,
nonfinite/reversed intervals, stale/wrong shapes, negative derivatives and
missing mandatory arguments are tested. These are arithmetic fixtures, not Nb.

No actual material norm is certified. H/G/raw arithmetic recurrence bounds,
C D and normalized A formation errors, original-kernel and derivative errors,
consistent M construction, actual projected-Y/covariance enclosures, nonlinear
error transport and all physical-response gates remain required. No native
study run or budget change is admitted. Saved first64 columns are insufficient
for a full-space conclusion. The actual reliable-response goal remains active.

## Corrected cross interval algebra qualified locally

New corrected_cross_enclosure.py traces L=W(H+C)+(I-W M)C using mandatory
input intervals and exact rational small-matrix endpoint operations. Feeds
outward L to existing signed Frobenius oracle; includes imperfect W residual,
no missing-error defaults or negative-square clamping. Full same-side residual
blocks still require separate bounds. Dense exact rectangular control and2187
uncertainty combinations/invalid-stale inputs:4PASS0.017s. Full python3.13
research/macos_research_checks_v2.py PASS909tests154.467s including native build
fixtures;650Pythonfiles compiled(doraise=True), moment_refinement.py and
git diff --check PASS. No separate typecheck configured. SourceCI pending.
See research/CORRECTED_CROSS_ENCLOSURE001.md. No material norm certified.
Native35917.76106216558s/cap36500 unchanged; tests/preparation additional.
No owned study/watcher, no new admission/cap change. Goal incomplete.
Next actual saved-input H/G/raw and CD/A/M formation enclosures; cannot pass
point values as error-free intervals or extrapolate64columns to full space.
