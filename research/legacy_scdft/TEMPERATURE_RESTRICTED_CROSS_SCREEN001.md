# Saved first64 LEFT-input / complete RIGHT-output screen

The complete transformed cross operator is unavailable and another full kernel
pass lacks a qualified cost margin. The accepted combined saved-tile result
contains useful complete columns: its LEFT output columns of H/G are
RIGHT-output, LEFT-input projections, summed over ALL67940 RIGHT output states.
Its RIGHT columns are incomplete across LEFT inputs and cannot be used the same
way. Relabeling the partial orientation as complete would be a coverage error.

For RIGHT side R and visited LEFT input set S={1,...,64}, use saved

    H_RS = C_R D_R A_RS,     G_RS = U_R^T A_RS,
    M_R = stored I-C_R D_R U_R,       W_R = stored small inverse,
    R_R = I-W_R M_R,
    L_RS = W_R(H_RS+C_S) + R_R C_S.

The last term retains imperfect-small-inverse residual algebra instead of
silently treating W as exact. For this stored-small-system POINT approximation,
F_RS=(A_RS+U_R L_RS)D_S. The signed Frobenius expansion uses the saved raw
RIGHT-output square sum, G_RS and Gram K_R=U_R^T U_R. The existing unit-scaled
U factor SVD gives an ordinary binary64 Gram reconstruction V diag(s²)V^T.
No new dense A, U factorization, native executable or kernels are required.

## Execution and independent checks

restricted_cross_screen.py validates shapes/finiteness/D>=0/raw>=0, constructs
R and L with fsum and evaluates raw+cross+quadratic. It preserves the signed
terms and rejects a negative final square; it never clamps it to zero.
An exact Fraction rank2 dyadic fixture independently forms T(A+UC)D and matches
its squared norm, with deliberately imperfect W and a zero D. Omitting R C
fails this fixture. Cancellation and malformed/nonfinite/overflow cases covered.

The matched loader requires accepted combined terminal receipt, exact input/
source/output closure, independently persisted parent recheck and successful
parent source CI. It replays the parent factor chain back through resolvent
and spectrum; C,U,state/counts/rank must match, unit spectrum scaling must be
identically1. H/G/C prefix reads respect rank-by-state storage and the original
U retains state-by-rank storage. All requested factors must already be pinned.
No substituted basis or U=AQ assertion is allowed.

Nine Gram entries spanning first/middle/last ranks are recomputed from ALL
original RIGHT U entries. For input columns1,32,64, the original complete
RIGHT-output kernel column is reconstructed from plane2 with input w and
output1+Z. Its low-rank correction uses ORIGINAL U across every RIGHT output
state and fsum. Independently summed squared column norms must match their
raw/G/Gram expansion. This can detect indexing/orientation/normalization errors
without forming all64 corrected dense columns. Selected checks are not proof
that every unsampled SVD/Gram entry is accurate.

The report supplies source identities, closure count, wall time/peak RSS and
explicit false full-norm/certification/physical flags. This is read-only saved
postprocessing; no guarded native-study time is added. Its measured processing
cost remains additional and must be published rather than treated as free.
No existing raw output, input or historical source is modified.

## Interpretation and limits

A true restricted-block Frobenius norm is a LOWER bound on the full cross-block
Frobenius norm. If a well-controlled value exceeds1, the full-Frobenius<1
sufficient route is numerically excluded. It does NOT reject operator2norm<1,
which can be much smaller, physical existence or other error-transport routes.
A value below1 is inconclusive; do not scale these64 columns to missing states.

This implementation treats the stored small M as its point input. It does NOT
enclose M formation error relative to exact C D U, U SVD/Gram errors, H/G/raw
formation, old C error or physical kernel uncertainty. Nine Gram checks and
three full-column controls are diagnostic evidence, not outward enclosures.
The previously tested interval oracle is not invoked with point inputs to
manufacture a certificate. Same-side residual blocks and missing opposite
orientation are not computed here. A successful screen neither qualifies the
full error operator nor adopts a corrected inverse.

Native ledger remains35859.99018979058s/cap36500; headroom640.00981020942s.
No new material admission. Physical current/normalization,4K, reference,grids1%
and public cold start remain independently open. Goal incomplete.

Source gate: focused6 tests PASS0.002s; full
`python3.13 research/macos_research_checks_v2.py` PASS866 tests138.226s.
Final627 top-level research Python files compiled with py_compile(doraise=True);
moment_refinement.py and git diff --check PASS. No separate build/typecheck is
configured for this Python-only change; native build fixtures are in the full
suite. Exact-source CI is required before the matched material screen is run.
