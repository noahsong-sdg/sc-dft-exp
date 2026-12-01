# Milestone 2 — constrained spectral formulation

**Status: algebra verified; physical stability acceptance remains open.** This PR builds on the Gauss–Legendre PR. No determinant-parity acceptance run is used, no clean-stack enhancement is promoted, and parked SCDFT files remain untouched.

## Root cause and implementation

`HalfSpace.stability` assembles linearized gap/Maxwell residuals, replacing surface rows with fixed-field and phase constraints. `Transport.signature` reduces that entire matrix to one parity bit. That loses mode multiplicity and cannot establish crossing order. Calling a Hermitian eigensolver on the same matrix would also be invalid: these are collocation residuals with mixed equation signs/units and boundary rows, not a verified energy Hessian.

The new `constrained_eigenmodes(J,M,boundary_rows)` solves a specified pencil Jv=λMv. Boundary mass rows are zero. Partitioning constrained/free variables gives v_boundary=−C_boundary⁻¹C_free v_free; substitution eliminates constraints exactly before the generalized eigenproblem. Full complex eigenvalues/vectors, normwise backward errors, constraint residual, reduced mass condition and the original operator's smallest singular value are retained. No symmetrization, real-part truncation or determinant-based root count occurs. Singular constraint pivots/mass matrices fail explicitly.

`HalfSpace.eigenmodes` supplies gap mass 1 and Maxwell mass ±12/(π²κ²), negative for the k=0 Q″ residual and positive for finite-k −curl-curl residual. This is an explicit continuation convention, **not a derived thermodynamic mass**. Positive scaling changes nonzero eigenvalues but not exact zero locations/multiplicity. Both J and M must transform when residual equation units change; the covariance test enforces this. The film's distinct two-surface pencil is explicitly unqualified and cannot silently inherit the half-space boundary elimination.

This is the smallest coherent spectral extension: it preserves existing profile/kernel behavior and the historical signature API, adds no dependency, and avoids claiming a physical eigenvalue from arbitrary residual units. Full spectra distinguish even roots and multiple zero modes; sampled spectra alone are not a continuation algorithm or a globally minimized threshold.

## Verification and current evidence

Analytic generalized symmetric spectra, boundary elimination, residual-unit covariance, even roots/multiplicity, complex pairs, singular constraints, native zero-field residuals and stale-output protection are tested. A first native test incorrectly assumed Hermitian weak-field spectra; it failed with a coarse-mesh imaginary part 0.00851. The test now checks the actual contract (complex modes retained and equations satisfied), without manufacturing a real Hessian. This is an observed qualification limitation, not a reason to discard imaginary parts.

`spectral_validation.py` reuses the converged μ=12/16/24, φ=32 profiles at Qs=1.51875 and unchanged native kernel. For k=0 the lowest real eigenvalues are +0.00792273, +0.000670826 and −0.00129957; at kxi0=.0625 they are +0.00164578, +0.00144214 and −0.000230188. These selected modes are real. Thus **angular stability convergence is unresolved** despite the small field spread; Gauss–Legendre alone has not qualified the old reference point. No physical conclusion is inferred from these unqualified signed pencil values.

The same driver compares finite-k near-Tc zero-mode behavior to the independently discretized GL energy Hessian, retaining spectra and profile residuals. Execute single-threaded from repository root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/spectral_validation.py`; deliberately relocate the existing output first. One worker has a parent-enforced 30-minute deadline and atomic partial results. Completion evidence, cost and final CI are recorded below after the run.

## Next acceptance work

Establish the physical quadratic form/generalized metric or qualify a singular-subspace zero-mode continuation against GL and the independent k=0 branch-turning condition. Track branches/subspaces through crossings, including even roots, and locate the first zero along the weak-field-connected branch before minimizing over k. Resolve angular and depth sensitivity separately. Complex modes prohibit treating the smallest real part as an energy eigenvalue. Until these checks pass, milestones 1–2 remain open; dirty coating and archival are not represented as completed.
