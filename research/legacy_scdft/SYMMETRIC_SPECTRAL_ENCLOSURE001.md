# Exact small symmetric spectral enclosure001

The accepted projected pilot has a selected covariance spectral-square upper
0.42241791322743893 versus trace lower0.39683400695966653. Its frozen producer
uses Gershgorin: each absolute off-diagonal entry contributes to a row sum.
This discards correlations, so a positive projected improvement is not shown.
In plain terms, bounding every coupling separately can exaggerate their joint
largest effect. It does not prove the true covariance has an unfavorable spectrum.

New separate symmetric_spectral_enclosure.py bounds lambda_max(A) for every real
symmetric A in supplied intervals; no physical or complete-material norm is
adopted. Frozen producers, results and public behavior are unchanged. The helper
intersects transpose intervals (contradictions reject), takes the EXACT rational
midpoint M, and computes delta=max_i sum_j interval_radius_ij. Symmetry implies
||A-M||2<=delta, hence lambda_max(A)<=lambda_max(M)+delta.

For a rational candidate u, uI-M positive definite implies lambda_max(M)<u.
A Sylvester test uses exact symmetric fraction-free Bareiss elimination after
common-denominator scaling. All pivots must be positive; nonpositive/singular
shifts are rejected, without tolerances or regularization. Exact divisions are
checked. A strictly diagonally dominant initial shift supplies a proved upper;
max diagonal supplies a Rayleigh lower. Bisection tightens the upper only on a
successful exact test. The final minimum of that upper+delta and the original
Gershgorin upper rounds outward. There is no PSD trace shortcut or approximate
orthogonality assumption. Negative/indefinite matrices remain supported.

This choice retains correlations while keeping a bounded matrix (1..64 rows,
1..64 bisections, default40), O(n^2) storage and no external eigensolver/library.
Exact integer elimination avoids rational intermediate denominator proliferation.
Floating eigenvalues alone would not prove the bound; changing a frozen accepted
producer would invalidate its provenance. This additive helper is the smallest
reviewable mathematical slice. It does not make material input enclosures valid.

Seven focused tests cover an eight-dimensional Walsh rotation with known exact
spectrum and loose Gershgorin; every independent endpoint of a symmetric3x3
interval matrix checked by all exact principal minors;2x2 exact corner tests;
fractional SPD/indefinite/singular/zero pivots; permutations;64-row domain;
underflow, zero, negative/repeated spectra and1/40/64steps; malformed/nonfinite/
contradictory symmetry and invalid iteration counts. The first drafted4x4 fixture
had a tight Gershgorin bound and failed its intended looseness assertion; replacing
it with the proved Walsh fixture corrected the test premise, not the algorithm.
No material data has been evaluated with this new helper yet.

Before material use: full local gate, exact successful public source CI, immutable
accepted pilot covariance lineage, public prospective recipe/admission and fresh
bounded guard with complete accounting. Then compare the sharper selected upper
with the accepted trace; this remains partial coverage. Only subsequent measured
value/budget/source/CI/admission can authorize a complete projected pass. Kernel
construction, eta/root, physical current and all campaign gates remain open.
