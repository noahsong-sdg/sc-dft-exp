# Milestone 2 — constrained spectra and mode connection

**Status: sampled connection to the zero-wave mode supported; global stability acceptance open.** This builds on the Gauss–Legendre PR. No dirty-coating prediction, energy-eigenvalue interpretation or archival is claimed.

## Root cause and formulation

Determinant parity loses multiplicity and crossing order. The gap/Maxwell matrix also mixes equation units with boundary constraints; it is not a verified energy Hessian. `constrained_eigenmodes` eliminates homogeneous constraints before solving Jv=λMv, retaining complex modes, backward errors and singular-value diagnostics. Mass normalization fixes a continuation convention: exact zeros are invariant, nonzero magnitudes are not energy bounds. Film methods reject unqualified two-surface use.

`branch_tangent` differentiates the nonlinear fixed-Qs equations; reconverged field differences agree within 2.3×10⁻⁹. At μ=16/24 local field maxima, B/Bc(0)=1.375024885/1.375588023 and the k=0 zero mode aligns with the tangent. The 0.04095% spread is sensitivity, not an error bound. Selected near-Tc zero-mode changes agree with independent GL controls.

Near-parallel right modes defeat overlap-only labels. Complete reduced-frame duals, endpoint cluster checks and direct/midpoint consistency support sampled continuation without assuming symmetry. Ambiguous steps are halved; unsampled roots remain possible.

The μ=24 kxi0=.0625 local zero at Qs=1.518464530–1.518559686 is beyond the k=0 maximum. Its lower field on the descending branch is not an earlier accessible instability. At kxi0=.0078125 the projected mode aligns with the k=0 tangent (overlap .999999999841). At Qs=1.5125, dB/dQs=.009851>0 and the tracked eigenvalue .004098 approaches the positive k=0 value .004079. Its sorted index changes 0→27: other positive branches require classification.

## Depth control and decision

At Qs=1.5125 and kxi0=.015625, the 96-cell control holds the domain, grading, temperature, angles and frequencies fixed. The saved 64-cell profile is interpolated only as a seed, then reconverged to residual 8.56×10⁻¹³ before the spectrum is computed.

|Quantity|64 cells|96 cells|
|---|---:|---:|
|B/Bc(0)|1.375564748|1.375046971|
|Smallest real eigenvalue|.0001098402|.0001079294|
|Lowest-mode normal fraction|.8803|.9753|
|Normal roughness|.99698|.99942|
|Normal sign changes|63|95|
|Smooth candidate eigenvalue|.004154821|.003815137|

Roughness is sum|u[i+1]−u[i]|²/(4 sum|u[i]|²); alternating patterns approach1. Fractions use a nodal Euclidean norm, not energy. The lowest mode becomes more mesh-alternating, while its sorted eigenvalue changes only −1.74%. Its normal cell-average/nodal norm ratio is .02454/.02109. This is evidence of mesh-scale structure, **not proof that the mode is spurious or may be discarded**.

The smooth coarse candidate (least normal component among the retained low modes, index27) projects most strongly onto fine index49; its next coefficient is only3.16% of the largest. That candidate shifts −8.18%, while the field shifts −.03764%. These are fixed-Qs sensitivities, not threshold error bounds. One-way interpolation coefficients support a correspondence but do not certify identity. The prolonged coarse soft mode does not simply become the fine lowest mode (coefficient .00211); both ranks cannot be assumed to identify one converged function.

Earlier kxi0=.25/.5 checks at the retained maximum found no negative-real modes, but included complex pairs. Neither those samples nor the current positive spectrum prove thermodynamic/global stability.

**Recommendation: revise acceptance around zero locations, not sorted eigenvalue magnitudes.** Compare 64/96-cell zero-mode thresholds for the smooth branch, with the lower family retained and inspected. This tests the scientific field threshold directly; another finer-grid minimum or tighter post-fold bracket would not settle it. A changed normal-component discretization would need a separate reviewable implementation/control split, rather than an unqualified filter. Global k minimization and physical/model gates remain open.

## Verification, provenance and reproduction

The optional mesh-coefficient product emitted divide/overflow/invalid warnings on this Mac despite bounded finite inputs/results. A bounded orthogonal-frame regression reproduced the failure with floating-point warnings treated as errors. Replacing BLAS-backed `@` with explicit `einsum` fixes that path; it does not alter the physical operator. Independent contraction of the saved64 retained coefficients agrees within1.12×10⁻¹⁶. No nonlinear rerun is justified by this diagnostic correction.

40 focused tests pass in11.620s, including graded-coordinate seed interpolation, endpoint omission, one reconvergence/one spectrum, stale outputs and the warning regression. Byte compilation/diff checks pass. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46598622112) at corrected source6ba4599 passes1,218 tests in304.048s (10 skipped), native compiler checks and moment replay; no separate typecheck target exists.

`mode_refinement.json` input/source pins match producerd2eaaac. Native cost238.07s/183.84MiB peak RSS, zero swaps; frame condition248, duality error3.31×10⁻¹⁴, backward error4.60×10⁻¹⁶. The file retains the refined profile, full eigenvalues,64 right/dual pairs and projection scores (1,876,181bytes). Later source6ba4599 fixes the optional contraction only; historical warnings and raw coefficients are preserved.

Reproduce with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/branch_connection.py --refine`, first relocating its overwrite-protected output. Parent deadline30minutes; one profile/spectrum planned, inherited spectrum cap8. No scientific worker remains; parked pre-SRF files stay untouched.
