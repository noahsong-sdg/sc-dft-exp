# Milestone 2 — constrained spectra and conditioned continuation

**Status: local finite-wave zero bracketed; full stability acceptance open.** This builds on the Gauss–Legendre PR. No dirty-coating prediction, energy-eigenvalue interpretation or archival is claimed.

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

Adaptive Qs steps now compare the direct label with the label obtained through a midpoint, halving on ambiguity or disagreement. Synthetic tests exercise label disagreement, an even root and unresolved degeneracy. This checks sampled consistency, not absence of missed roots.

At kxi0=.0625, four refinements bracket a real zero at **Qs=1.518464530–1.518559686**, with eigenvalues **+1.4713×10⁻⁵/−6.6873×10⁻⁵**. All direct/midpoint labels agree (minimum contrast.9616); new-frame conditions≤272, duality errors≤1.45×10⁻¹⁴ and backward errors≤4.25×10⁻¹⁶. Endpoint fields are1.375586431/1.375586177 Bc(0). These are observed numerical diagnostics, not physical error bounds.

Crucially, this zero is **beyond the retained k=0 field maximum** at Qs=1.517227491. Applied field decreases along this post-fold branch; its slightly lower field does not establish an earlier physically accessible instability. This resolves a local label/crossing ambiguity, not the first instability.

## Verification and reproduction

38 focused tests pass in11.208s. Driver regressions first reproduced two failures: a saved anchor stores its field outside the nested profile, and a sampled exact zero has no strict sign-change pair. The fixes retain that outer field and record an exact-zero bracket directly. Both avoid changing nonlinear/spectral calculations or historical data; no schema migration or arbitrary zero tolerance is needed. Byte compilation and diff checks pass. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46591548770) at17f7530 passes1,216 tests in255.896s (10 skipped), native compiler checks and moment replay. No separate typecheck target exists.

The adaptive pilot used399.86s/181.42MiB peak RSS, zero swaps and five native evaluations, reusing the endpoint profile. `adaptive_continuation.json` input hashes and all producer source hashes were verified against commit4b17bf7. The later driver edge-case corrections do not affect this run: its bracket never retained the initial anchor and no sampled eigenvalue was exactly zero. Previous finite-wave pilot:77.07s/178.56MiB.

Reproduce with single-threaded `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/adaptive_continuation.py`, deliberately relocating the existing output first. Use4b17bf7 for exact historical source replay; corrected source handles the regression cases. Parent deadline30minutes, native-evaluation cap10, atomic overwrite-protected outputs.

Next: connect the finite-wave anchor toward the k=0 tangent and test the increasing-field branch before further local post-fold refinement, then establish first zeros and minimize over k. Numerical/model gates remain open; parked pre-SRF files stay untouched.
