# One-pass transformed-error bound: exact algebra, not an enclosure

The saved projection benchmarks improve contraction cost but do not qualify a
full-space norm. A second kernel sweep just to assemble that norm would consume
additional whole-study time. The following sufficient bound can use aggregates
collected alongside H in one sweep. It is not yet a runnable material protocol.

Start with the accepted finite identity E=(A+UC)D, with A zero on same-side
blocks. For each output side s and opposite input side t, set

    M_s = I-C_s D_s U_s,       W_s = the ACTUALLY stored small inverse,
    H_st = C_s D_s A_st,       L_st = W_s(H_st+C_t),
    G_st = U_s^T A_st,         K_s = U_s^T U_s,
    F_st = (A_st+U_s L_st)D_t.

For arbitrary real input weights v_j (v=D_t for the error bound), exact algebra
expands the squared Frobenius norm into

    ||(A_st+U_s L_st)diag(v)||F^2
      = sum_ij (A_st[i,j] v_j)^2
        + 2 sum_kj v_j^2 L_st[k,j] G_st[k,j]
        + sum_jkl v_j^2 L_st[k,j] K_s[k,l] L_st[l,j].

H and G require two rank58 projections per orientation. The first term requires
only weighted scalar square sums. K is a saved-factor Gram matrix. Each kernel
tile can therefore contribute to all quantities without keeping a dense A or
performing another kernel construction sweep. Computing two projections is
additional contraction work: the 2.15x saved-H speed result is NOT a forecast
for this combined protocol or proof it fits the remaining632.02837079312s.

## The stored small inverse is not exact

Using the ideal formula with zero diagonal error would drop a real residual.
Define R_s=I-W_s M_s and stack V_s=U_s R_s vertically. With
T_s=I+U_s W_s C_s D_s, direct multiplication gives the FULL identity

    I-diag(T_s)(I-E) = offdiag(F_LEFT,RIGHT, F_RIGHT,LEFT) + V C D.

This holds for arbitrary U,C; it needs no U=AQ assumption, reciprocity or exact
inverse. Hence a sufficient real-arithmetic bound is

    ||Enew||2 <= max(||F_LEFT,RIGHT||F, ||F_RIGHT,LEFT||F)
                  + ||V||F ||C D||F.

The off-diagonal operator2norm equals the maximum of its two block2norms even
for unequal side sizes. The Frobenius replacement is an upper bound; a bound
above1 is inconclusive and does NOT reject the operator2norm criterion.

## Exact independent controls and what they do not establish

block_frobenius_algebra.py constructs an exact Fraction rank2,3+4-state,
nonsymmetric example with nonidentity D and arbitrary U,C. Direct dense
I-T(I-E) equals the reconstructed cross blocks plus V C D entry by entry.
Tests cover exact and deliberately imperfect small inverses. Dropping V C D
fails the latter fixture and loses nonzero same-side blocks. Separate fixtures
have a negative cross term, exact cancellation to zero, and zero input weight.
These check the algebra without floating tolerances or material kernels.

A numerical implementation needs outward enclosures for ALL three terms,
including signed cancellation, and for R_s, K_s and factor products. Never
clamp a negative rounded squared norm to zero. A positive computed square is
also not an enclosure. Stored C inherits error in the previous projection and
matrix products; the algebra above treats C as exact and does not enclose its
difference from the physical operator representation. Kernel arithmetic and
nonlinear residual transport require their own error bounds. These are load
bearing gates before a successful value could become a conditioned root proof.

## Reviewable next split and cost decision

First implement and test scalar/low-rank rounding enclosures on these adversarial
fixtures, including cancellation and deliberately inexact inverses. Then specify
a NEW streamed H/G/squared-sum fingerprint/checkpoint/owner, independent
original-factor controls and interruption replay. Existing historical projections
and source remain frozen. An exact-source-qualified saved-tile benchmark and
prospective small native pilot must measure the combined cost before any full
pass admission. A full pass must fit its whole guard and leave a credible path
to readback/conditioning; do not silently increase the36500s cap.

No material norm, inverse adoption, new kernels or physical response is claimed.
Native remains35827.97162920688s/36500; no owned job or watcher is live.
4K, physical current, matched reference, grid1% and public cold start remain open.

Verification: focused four exact-algebra tests PASS0.007s; full
`python3.13 research/macos_research_checks_v2.py` PASS847 tests264.474s.
All616 top-level research Python files compiled with py_compile(doraise=True);
`python3.13 research/moment_refinement.py` and `git diff --check` PASS.
No separate build/typecheck is configured for this Python-only algebra change;
the full suite includes the repository's native build fixtures. These test and
publication costs are additional to the unchanged native-study ledger.
