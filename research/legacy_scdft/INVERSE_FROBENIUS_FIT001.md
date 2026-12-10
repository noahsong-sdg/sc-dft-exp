# Different low-rank inverse: exact moment fit001

The fixed Bnew certificate has a verified norm obstruction. A different inverse is required if that Euclidean one-step route is retained. The new exact small-moment helper implements a specific alternative: minimize the full Frobenius defect within B(K)=I+Z K Z^T, with a fixed selected output basis Z. This changes the inverse, not the tolerance or the already failed bound. No material fit or new run is admitted by this document.

## Trace and distinction from previous work

`joint_column_tile_proof.columns` and `joint_projected_tile.projected_columns` use the already chosen Bnew=Tblock*B0. Tightening its projection cannot overcome its actual norm>1.9. `joint_summary_tile_enclosure.enclose` already encloses the full native G=U^T A, column squares and normalization errors. The selected block-diagonal Z=blockdiag(U_s S_s) is bound by the accepted original factors and exact stored transforms. These saved quantities support fitting a new inverse without assuming U=AQ, reciprocal kernels or an exact original inverse.

In plain terms, the failed calculation measured an inverse that was already fixed. The proposed fit chooses different correction coefficients against the actual complete defect. Its optimality is restricted to the declared family and Frobenius objective; it is not a claim of the best physical solver or smallest operator norm.

## Derivation

Write L=AD, J=I-L and use Z with p<=32 independent columns. Define

    V = Z^T L
    H = Z^T Z
    T = V Z
    C = V V^T
    R = ||L||F^2
    W = V-Z^T
    S = W W^T = C-T-T^T+H
    N = W L^T Z = C-T^T.

For B(K)=I+Z K Z^T,

    I-B(K)J = L+Z K W,
    f(K) = ||I-B(K)J||F^2
         = R+2 tr(K N)+tr(H K S K^T).

When H and S are positive definite, its unique minimizer solves

    H K S = -N^T,
    K* = -H^-1 (C-T) S^-1.

For any perturbation Dk,

    f(K*+Dk)-f(K*) = tr(H Dk S Dk^T) >= 0.

The exact rational helper `inverse_frobenius_fit.fit` checks matching finite square moments, rank1..32, symmetry of H/C, positive pivots of H/S and nonnegative raw/result squares. It performs two small SPD solves and returns the rational K and minimum. It does not silently regularize, choose a pseudoinverse or substitute an orthogonal basis when these premises fail. Positive-definite H/S are conditions for this unique fit; their failure is not proof that J is singular or every inverse fails.

The helper treats supplied binary64 values as exact rationals. Its exact arithmetic does NOT turn rounded material moments into exact physical moments. Caller provenance remains mandatory, and `material_norm_certified` is always false. The exact minimizer can be used for small controls or to select a candidate from midpoint moments; it is not an interval inversion algorithm.

## Material path that remains to implement and qualify

Use the existing pinned native G, raw column-square summaries, enclosed derivative D and original U/selected transforms. Each input column has V_s=S_s^T G_s D on the opposite output side and zero on the same side. Accumulate C=VV^T, T=VZ and R from ALL input columns, retaining outward roundoff/normalization and derivative enclosures. H comes from the original Gram, not assumed whitening. Streaming tiles avoid a dense state-square matrix.

An early information gate is available from the same moments. With P=Z H^-1 Z^T, every inverse in this family obeys (I-P)(I-BJ)=(I-P)L. Hence f(K)>=R-tr(H^-1 C). If a qualified lower bound on this irreducible Frobenius square is already>=1, stop this family's Frobenius certificate attempt before fitting K. This excludes that certificate route, not a spectral norm<1 or another basis/inverse. The bound requires outward treatment of the actual Gram inverse; assuming H=I is invalid. It is a proposed acceptance gate, not a measured material result.

The fitting candidate may come from midpoint moments, rounded to a declared stored matrix. Independently evaluate f for THAT FIXED K with all moment enclosures; do not use the point minimum as an upper bound. This is essential because cancellation in f can magnify moment uncertainty. If an outward f upper is below1, it gives a full stored-model operator upper sqrt(f); if f>=1, that Frobenius argument is insufficient, not a proof of a failed operator norm. Fit exactness and norm certification are separate gates.

Even a successful bound requires newly qualified eta=||B F(g0)||, a nonlinear remainder for the new B, a common validated neighborhood and response-error transport. Previous eta/K proxies cannot be imported unchanged. Kernel-construction error and current/functional assumptions also remain open. No physical response, equilibrium root or1% uncertainty is accepted here.

## Why this next method

It addresses the demonstrated inverse defect using complete saved contractions. It neither repeats the fixed inverse nor assumes the disproved diagonal self-adjointness. A general dense state-space inverse is unnecessary for this candidate, and no new interaction evaluation is inherently required. This is a testable opportunity, not a claim that its measured benefit or cost is established. The raw AD squared Frobenius point proxy is84.78013613281156 (stored D0/native squares, planning only); that is not a candidate result or an enclosure.

No budget increase, full scan, staging or kernel run is admitted. The guarded total remains40315.22365270648s/cap41000 (684.7763472935185s remaining), with historical11357.646588291973s separate. Future material assembly needs qualified source, complete input/provenance controls, a bounded saved-data pilot and a measured cost/value decision first. Tests, planning reads and publication are additional cost.

## Verification

Four focused tests pass: an exact nonsymmetric3x3 operator with nonorthogonal3x2 Z matches a directly formed dense defect; arbitrary perturbations obey the exact global-minimum identity; scalar inversion/zero action pass; singular/nonfinite/mismatched/inconsistent moments reject. These are algebra controls, not material evidence. Required final source gate and public CI are recorded separately before any material use.

Final local gate:1054tests PASS220.664s (outer220.95s,212140032B maximum RSS);715Python files compiled with doraise=True; moment_refinement.py and git diff --check PASS. No separate typecheck is configured. Qualification JSON pins the new helper and tests. No material calculation has used this source. Public source CI must also pass before material staging.

Exact public source8f04eafa9cdc427d264f87460b839ecca87e990f passed [CI46389750396](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46389750396):1054tests257.614s,9platform skips, all four new tests ran/passed; moment replay passed. Local1054tests had no skips. Public helper/test/report/qualification bytes matched the checkout. Independent exact nonorthogonal2x1-basis/nonsymmetric2x2 control verifies the additional irreducible-floor identity (17/250) and fitted minimum>=floor. This later documentation addition changes no numerical source. No material allocation is admitted.
