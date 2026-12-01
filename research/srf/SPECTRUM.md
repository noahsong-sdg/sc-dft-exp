# Milestone 2 — constrained spectra and field turning points

**Status: k=0 zero-mode locator supported; full stability acceptance open.** This PR builds on Gauss–Legendre quadrature. No determinant-parity acceptance run, dirty-coating prediction or archival is claimed.

## Problem and focused changes

The old signature path reduced a mixed gap/Maxwell/boundary matrix to one parity bit, losing mode multiplicity and crossing order. Boundary constraints and residual equation units also make the raw matrix unsuitable for a Hermitian eigensolver. In simple terms, the old output could hide two instabilities, and boundary conditions must constrain modes rather than become modes themselves.

`constrained_eigenmodes(J,M,boundary_rows)` explicitly solves Jv=λMv. Boundary mass rows vanish; solving C_boundary v_boundary=−C_free v_free eliminates the constraints before the finite generalized eigenproblem. Full complex eigenpairs, backward errors, boundary residuals, reduced mass condition and the original smallest singular value are retained. Both J and M transform when residual units change. No symmetrization or imaginary-part truncation occurs.

`HalfSpace.eigenmodes` uses gap mass 1 and Maxwell mass ±12/(π²κ²), negative for the k=0 Q″ residual. This fixes a continuation convention, **not a thermodynamic energy metric**: exact zeros/multiplicity are invariant, nonzero eigenvalue magnitudes are not. A coarse weak-field test exposes complex modes; their smallest real part is not presented as an energy criterion. Film methods reject unqualified two-surface use explicitly.

`branch_tangent` independently differentiates the fixed-Qs nonlinear equations: J_Qs u′=−∂R/∂Qs. Its magnetic surface derivative gives dB/dQs. At a field turning point, that tangent satisfies the fixed-field boundary condition and must become a k=0 zero mode. Central differences from separately reconverged field values test this implementation without spectral-sign assumptions. These approaches share transport/discretization, so this is not an independent physical-model validation.

## Evidence

Fixed φ=32, 64 cells, 64 frequencies, T/Tc=.2, depth8/gradation2:

| μ | Local field-maximum Qs | B/Bc(0) | Closest eigenvalue |
|---|---:|---:|---:|
|16|1.5196906622|1.3750248851|+1.62×10⁻¹⁰|
|24|1.5172274913|1.3755880234|−4.95×10⁻¹⁰|

Both eigenvectors align with the nonlinear branch tangent to roundoff. Original smallest singular values are 8.44×10⁻¹¹/2.57×10⁻¹⁰. Analytic and central-difference field slopes at Qs=1.51875 agree within 2.3×10⁻⁹; measured curvature is negative. Thus the earlier +,+,− angular observation corresponds to shifted local field turning points. The **0.04095% field spread is observed sensitivity, not a bound** or proof of angular convergence.

Earlier finite-k microscopic/independent GL selected zero-mode changes agree across matched momentum pairs at .98/.99 Tc. Neither those sampled points nor these local maxima establish the first instability or global minimum over k.

## Small finite-wave control at the retained maxima

No profile solve is repeated. At fixed φ=32, the lowest eigenvalues of the chosen pencil are real and positive:

|kxi0|μ=16|μ=24|
|---|---:|---:|
|.03125|.000219832|.000269914|
|.0625|.000827462|.001066975|
|.125|.003045094|.003887936|

All six original spectra/vectors are in `fold_wave_validation.json`; source pins match, maximum backward/constraint errors are6.62×10⁻¹⁶/1.07×10⁻¹⁴. Other complex modes are retained. This is consistent with local k=0 control at sampled waves, not proof of first crossing or a global minimum. Several low right vectors are almost parallel; right-overlap matching alone is not qualified. Next continuation must use left/right conditioning or invariant subspaces through close crossings.

## Verification, reproduction and limits

The six targeted spectrum/CLI tests pass in0.330s (including stale fold-output preservation); 28 prior focused tests pass in10.496s; the expanded negative/zero/positive-field tangent test passes in1.938s. Tests cover generalized symmetric spectra, even roots, covariance, complex modes, boundary elimination, independent field differences, bulk/interface derivatives and stale receipts. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46587507884) at `fd70b0f` passes 1,206 tests in216.891s (10 skipped), native compilation and moment replay. Byte compilation/diff checks pass; no separate typecheck target exists.

`turning_validation.json` retains profiles, slopes, corrections and source pins; all executed hashes match. Turning control cost505.46s/181.50MiB; six-wave control115.82s/179.45MiB, both zero swaps. Reproduce single-threaded with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/turning_validation.py` (or `spectral_validation.py --folds` for the retained maxima) after deliberately relocating its existing output. Each worker has a parent-enforced30-minute deadline and atomic partial output.

Next: qualify finite-k branch/subspace continuation at these retained maxima, resolve crossing order, then minimize over k with separate angular/depth controls. A physical energy interpretation still needs a justified quadratic form/metric. Milestones1–2 remain open; coating scattering and archival wait for their required gates.
