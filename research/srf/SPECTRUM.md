# Milestone 2 — constrained spectra and mode connection

**Status: sampled connection to the zero-wave mode supported; global stability acceptance open.** This builds on the Gauss–Legendre PR. No dirty-coating prediction, energy-eigenvalue interpretation or archival is claimed.

## Root cause and formulation

Determinant parity loses multiplicity and crossing order. The gap/Maxwell matrix also mixes equation units with boundary constraints; it is not a verified energy Hessian. `constrained_eigenmodes` eliminates homogeneous constraints before solving Jv=λMv, retaining complex modes, backward errors and singular-value diagnostics. Mass normalization fixes a continuation convention: exact zeros are invariant, nonzero magnitudes are not energy bounds. Film methods reject unqualified two-surface use.

`branch_tangent` differentiates the nonlinear fixed-Qs equations. Reconverged field differences agree with dB/dQs within2.3×10⁻⁹. At local field maxima the tangent becomes the fixed-field k=0 zero mode:

|μ|Maximum Qs|B/Bc(0)|Closest eigenvalue|
|---|---:|---:|---:|
|16|1.5196906622|1.3750248851|+1.62×10⁻¹⁰|
|24|1.5172274913|1.3755880234|−4.95×10⁻¹⁰|

Mode/tangent alignment is unity to roundoff. The0.04095% field spread is sensitivity, not an angular error bound. Selected near-Tc zero-mode changes agree with independent GL controls at.98/.99 Tc.

## Continuation and scientific result

Near-parallel right modes defeat overlap-only matching. Complete reduced-frame duals satisfy LᴴR=I; symmetric dual/right scores are phase/scaling invariant. Endpoint eigenvalue clusters and match contrast reject unresolved labels. Direct-versus-midpoint label disagreement triggers step halving. These operational checks do not exclude unsampled roots or give energy bounds.

At μ=24, φ=32,64 cells/64 frequencies, the kxi0=.0625 mode crosses locally at Qs=1.518464530–1.518559686 (λ=+1.4713×10⁻⁵/−6.6873×10⁻⁵). This is **beyond the k=0 field maximum**; a lower applied field on the descending branch does not establish an earlier accessible instability.

The new control follows the saved kxi0=.03125 anchor toward smaller waves and decreasing Qs. The finite-k matrix includes a normal component absent at k=0, so direct cross-dimensional label matching would be invalid. Projecting gap/tangential components allows a separate endpoint comparison without altering either operator:

|Qs|kxi0|Tracked λ|Reference|
|---|---:|---:|---|
|1.517227491|.01953125|.000104756|field maximum|
|1.517227491|.0078125|.000016113|overlap.999999999841 with k=0 tangent|
|1.5125|.03125|.004381579|continued from maximum|
|1.5125|.0078125|.004098264|overlap.999999999865 with k=0 mode|
|1.5125|0|.004079442|positive zero-wave control|

At Qs=1.5125, B=1.375564748 Bc(0) and dB/dQs=.0098510>0. The omitted normal-component fractions are.00393/.00419 in the chosen Euclidean normalization, not energy fractions. All direct/midpoint labels agree (contrast≥.665). The tracked mode changes sorted index0→27: other positive branches lie below it. Thus a lowest-eigenvalue label alone can silently switch branches. The current fix uses existing biorthogonal matching plus component comparison; it avoids imposing unjustified symmetry or equating different-dimensional frames. Sampled connection is supported, not mathematically proved for all parameters.

## Verification, cost and next decision

40 focused tests pass in9.359s, covering projection/component ordering, saved-anchor reuse, mismatched persisted profile rejection, stale outputs and prior spectrum controls. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46592669645) atf6ff8a9 passes1,218 tests in214.670s (10 skipped), native compiler checks and moment replay. Byte compilation and diff checks pass; no separate typecheck target exists.

`branch_connection.json` has verified input/source hashes atf6ff8a9. Seven native spectra took309.68s/183.27MiB peak RSS, zero swaps; profile residuals≤5.19×10⁻¹⁰, duality errors≤1.91×10⁻¹³, frame conditions≤1,525. Earlier local-zero pilot:399.86s/181.42MiB, producer4b17bf7. Later anchor-field/exact-zero driver fixes preserve that historical run.

Reproduce with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/branch_connection.py`, first relocating its overwrite-protected output. Parent deadline30minutes, cap8 spectra; output75,239bytes. Generated inputs require no external dataset/setup beyond the existing environment and native compiler.

Next: classify the additional low branches and search finite waves on the increasing-field branch before further post-fold refinement. First-instability order, global k minimization, angular/depth/frequency convergence and physical/model gates remain open. No scientific worker remains; parked pre-SRF files stay untouched.
