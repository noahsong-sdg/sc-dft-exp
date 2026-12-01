# Milestone 1 — angular quadrature and independent controls

**Status: implementation verified; scientific acceptance pending.** This replaces the uniform-μ checkpoint campaign. The old clean-film enhancement and determinant signs remain historical exploratory observations, not a publishable Nb3Sn prediction.

## Problem, cause and fix

`Transport.evaluate` calls the native response for both the nonlinear profile and its tangent. `response.f90` previously sampled μ uniformly with equal weights; changing `angles` also changed φ. Thus the old angular comparisons confounded two resolutions. Uniform μ sampling poorly resolves grazing trajectories, but its role in the observed sign oscillation is a hypothesis to test, not an established sole cause.

The kernel now uses Gauss–Legendre nodes and weights on μ∈(0,1), computed once per response call. The shifted periodic trapezoid rule in φ is unchanged. `Transport(..., azimuths=32)` permits a μ-only comparison; omitted `azimuths` preserves the existing node-count convention. This is a small change to the actual averaging path, with no new solver or scattering model. It is preferable to indiscriminately increasing both angular grids because it improves polynomial integration and separates the two convergence questions.

## Verification and evidence

- Native nodes/weights agree with independent NumPy `leggauss`; positive weights and moments through degree 2nμ−1 pass for nμ=1,2,12,16,24.
- The independent 2,000-step RK4 cell/tangent check passes for both directions and harmonic rotations. Profile finite-difference tangents, film reflection, zero-gap current, bulk and interface invariants pass.
- The focused stability/GL suite passes 17 tests. Two numerical background snapshots were deliberately updated for the new quadrature; they are regression baselines, not independent acceptance evidence.
- `quadrature_validation.py` reconverges bare Nb at T/Tc=.2, Qs=1.51875, 64 cells, 64 frequencies, nμ=12/16/24, **fixed nφ=32**. Old profiles are initialization only. It also compares matched near-Tc nonlinear fields with the independent GL free-energy solver at .98/.99 Tc. Results and source hashes are retained in `quadrature_validation.json` after the run.

This driver never calls determinant parity. It refuses to overwrite an existing receipt, persists completed profiles atomically, compiles with strict warnings, and runs one single-threaded worker under an external parent deadline. Reproduce from repository root with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/quadrature_validation.py` after deliberately relocating the existing output. No new dependency or proprietary input is required.

## Acceptance boundary and next milestones

A field comparison is not an instability calculation. Whether the former −,+,− sequence disappears must be checked with milestone 2's qualified eigenvalue continuation; it is deliberately not answered using more parity signs. Near-Tc **threshold** agreement must likewise be re-established with that formulation. Milestone 1 remains open until those stability controls pass.

Milestone 2 must derive a physical quadratic form or generalized metric, eliminate boundary/gauge constraints, and track low eigenbranches and crossing multiplicity over (Qs,k). The current collocation matrix mixes boundary rows and differently scaled equations; it is not a symmetric free-energy Hessian. Neither `eigvalsh((J+J.T)/2)` nor the smallest real eigenvalue of arbitrary raw J is justified. Verification must include known symmetric/generalized problems, even crossings, branch ordering, independent GL thresholds, and resolution in k; sampled points alone do not prove a global minimum.

Milestone 3 then adds self-consistent impurity scattering to the coating, keeping the clean limit as a check and qualifying a dirty-limit reference before a thickness/mean-free-path study against both bulk materials. No relaxation-time patch without the corresponding self-energy and tangent is authorized as a substitute. Each milestone gets its own PR, note, code and tests. Parked pre-SRF files stay in place until milestones 1–2 pass; their archive must preserve history and references.
