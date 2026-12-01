# Milestone 2 — constrained spectra and conditioned continuation

**Status: sampled finite-wave matching supported; full stability acceptance open.** This builds on the Gauss–Legendre PR. No dirty-coating prediction, energy-eigenvalue interpretation or archival is claimed.

## Root cause and focused implementation

Determinant parity loses multiplicity/crossing order. The raw gap/Maxwell matrix also mixes equation units with boundary constraints; it is not a verified energy Hessian. `constrained_eigenmodes(J,M,boundary_rows)` eliminates those constraints before solving Jv=λMv, retaining complex modes, backward errors and singular-value diagnostics. Half-space mass normalization fixes a continuation convention; exact zeros are invariant, nonzero eigenvalue magnitudes are not physical energy bounds. Film methods reject unqualified two-surface use.

`branch_tangent` differentiates the fixed-Qs nonlinear equations to obtain dB/dQs. Separately reconverged central differences agree within2.3×10⁻⁹. At local field maxima, that tangent becomes the fixed-field k=0 zero mode:

|μ|Local-maximum Qs|B/Bc(0)|Closest eigenvalue|
|---|---:|---:|---:|
|16|1.5196906622|1.3750248851|+1.62×10⁻¹⁰|
|24|1.5172274913|1.3755880234|−4.95×10⁻¹⁰|

Mode/tangent alignment is unity to roundoff. The0.04095% field spread is observed sensitivity, not an angular error bound. Selected near-Tc zero-mode changes also agree with the independent GL Hessian at.98/.99 Tc; neither test establishes global stability.

## Conditioned matching

Near-parallel right eigenvectors make simple overlap labels unreliable. Optional duals use the complete reduced right frame R: Lᴴ=R⁻¹, so LᴴR=I in free coordinates. They are duals of the reduced operator, not assumed equal to right vectors or a thermodynamic metric. `biorthogonal_match` uses √| (l_oldᴴr_new)(l_newᴴr_old) |, invariant to eigenvector scaling/phase. It reports contrast and unresolved eigenvalue clusters instead of assigning a qualified individual label at a degeneracy.

Tests caught a missing case: unchanged vectors can disguise an exact degeneracy. The corrected admission explicitly checks both endpoint eigenvalue clusters. Contrast≥.001 and eigenvalue separation beyond1e-8(1+|λ|) are pilot criteria, not uncertainty bounds. A defective frame remains reported as ill-conditioned; no symmetrization or imaginary-part truncation occurs.

## Scientific pilot and limits

At the retained μ=24 maximum (φ=32,64 cells/64 frequencies), the finite-wave anchor is the smallest-absolute eigenvalue at the first wave:

|kxi0|Tracked eigenvalue|Frame condition|Match contrast|
|---|---:|---:|---:|
|.03125|.000269914|690|anchor|
|.0625|.001066975|520|.956|
|.125|.003887936|749|.701|

Biorthogonality errors stay below5.1×10⁻¹⁴. Both matches survive the corrected cluster check. Earlier μ=16 controls at the same waves are also positive. This supports the sampled finite-wave path; **connection to k=0, intermediate crossings, first-instability order and global wave minimization remain unproved**. Other complex modes are retained.

## Verification and reproduction

34 focused tests pass in8.951s: generalized/constraint spectra, even roots, nonnormal duals, phase/rescaling invariance, defective frames, rotated and unchanged degeneracies, native derivatives and stale receipts. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46589233489) at `3f67cdb` passes1,212 tests in216.981s (10 skipped), native compiler checks and moment replay; byte compilation/diff checks pass. No separate typecheck target exists.

The native pilot cost77.07s/178.56MiB peak RSS,zero swaps. `mode_continuation.json` was produced at67f18be with source pins verified before the admission correction. `mode_continuation_admission.json` rechecks its saved scores and full eigenvalues with corrected source pins; no native recomputation is needed. Reproduce with single-threaded `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/mode_continuation.py`, then `--audit`, deliberately relocating existing outputs first. Use the producing commit for exact historical source replay. Parent deadline30minutes; outputs are atomic and overwrite-protected.

Next: adaptive parameter steps with step-halving/cluster checks, connect the finite-wave anchor to the k=0 tangent, then locate first zeros versus Qs and minimize over k. Numerical/model gates remain open; parked pre-SRF files stay untouched.
