# Exact missing contraction for the block-corrected inverse

The accepted finite algebra is E=I-BJ=(A+UC)D, with zero same-side blocks in A.
For s≠t, define M_s=I-C_s D_s U_s and T_s=(I-U_s C_s D_s)^-1. The saved small
systems are invertible with controlled binary64 identities. Woodbury gives

    T_s U_s=U_s M_s^-1,
    T_s A_st=A_st+U_s M_s^-1 C_s D_s A_st.

Thus the candidate Bnew=diag(T_s)B has zero same-side error in exact arithmetic
and cross-side error

    H_st = C_s D_s A_st,                       [MISSING]
    L_st = M_s^-1 (H_st+C_t),
    Enew_st = (A_st+U_s L_st) D_t.

A single arbitrary-weight projection with test matrix transpose(C)D would
compute both oriented H blocks. This is different from the historical
P=Q^T D A. In the owning streamed_defect_core.f90:accumulate_p path, qd has
shape n×rank; the two explicit dgemm calls accumulate both orientations from
separate kernel planes. A prospective version would use qd(i,k)=C(k,i)*D(i),
not Q(i,k)*D(i). It needs a NEW factor identity, fingerprint, control protocol,
checkpoint/output names, pinned owner and numerical controls. No mutation of
old source/runtime/checkpoint/P is permissible.

The source builds A01 using kernel plane1, input wright and output Zleft; A10
uses plane2, input wleft and output Zright. They are not assumed transpose.
Do not derive one from the other by reciprocity. D appears in the output test
weight for H and later in the input for Enew. Multiplying an extra D into A,
using a gap instead of the normalized occupation or normalizing by Z twice
would change the operator. Original-factor action controls must distinguish
these errors.

## Existing P/U/C do not identify H, even if U=AQ is exact

The independently executed Fraction example block_cross_algebra_example.py
constructs two nonsymmetric4×4 matrices with D=I, rank1 and
Q=(1,0,1,0)^T. Both have exactly the same U=AQ, P=Q^T A, W,C and M_LEFT/M_RIGHT.
Only A_LEFT,RIGHT[2,2] changes from1/10 to7/10. Yet

    H_LEFT,RIGHT = (3/80,-7/40)  versus (3/80,1/8).

The corrected cross blocks differ too. Exact rational checks confirm both
I-T(I-E) and the formula above, with identically zero same-side blocks. This
is an algebraic non-identifiability example, not a physically admissible Nb
kernel perturbation or evidence that its unmeasured entries are arbitrary.
It demonstrates why relabeling P or merely proving U=AQ is insufficient.
No orthogonality premise is needed for this Woodbury identity/example.

## Cost and reviewable next split

The previous complete rank58 projection took713.8353831251152s guard time.
Cumulative counters (including its accepted predecessor) recorded443.021856s
kernel and241.801075s contraction CPU. Current native headroom is709.282259s,
so no new full H pass fits an already qualified forecast, much less subsequent
full norm work. Those old times are evidence of a bottleneck, not a forecast
for C-weighted output. The selected64-row pilot alone cannot complete H: its
RIGHT-output projection is partial across input rows.

First qualify the missing contraction algebra on nonsymmetric/unequal-side
fixtures, then benchmark a prospective contraction implementation against the
pinned reference using saved real kernel control tiles. Optimize only measured
cost; retain the existing precision, state, kernels and numerical tolerances.
Any optimized BLAS path needs distinct source/ABI/library qualification and
independent numerical controls; do not silently swap a vendor library in the
old owner. A credible measured improvement could justify a small prospective
native pilot under the unchanged cap, not an automatic full pass or budget
increase. Kernel regeneration remains a measured cost even if contraction is
accelerated.

After complete H, complete selected rows of Enew can be checked with saved/new
kernel tiles and independent original-factor correction actions. A failure
above1 rejects that sufficient norm criterion cheaply. Passing selected rows
cannot certify missing rows. A full infinity/2norm or observable-specific error
transport route still needs a prospective mathematically justified bound and
explicit measured-cost decision. Merely obtaining H does not qualify a response.
Do not spend another full pass without knowing what acceptance result it buys.

Checks: the exact Fraction example ran successfully; no native kernel or
material result was generated. Native ledger unchanged35790.71774099892s/
cap36500. No new admission/cap increase/inverse adoption. Existing834-test source
CI applies to cross probes, not to this separate mathematical example. Physical
current/normalization, matched reference,4K, grids/1% and public cold start stay
open independently. The scientific goal remains incomplete.
