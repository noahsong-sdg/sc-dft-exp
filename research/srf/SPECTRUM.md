# Milestone 2 — constrained spectra and mode connection

**Status: sampled connection to the zero-wave mode supported; global stability acceptance open.** This builds on the Gauss–Legendre PR. No dirty-coating prediction, energy-eigenvalue interpretation or archival is claimed.

## Root cause and formulation

Determinant parity loses multiplicity and crossing order. The gap/Maxwell matrix also mixes equation units with boundary constraints; it is not a verified energy Hessian. `constrained_eigenmodes` eliminates homogeneous constraints before solving Jv=λMv, retaining complex modes, backward errors and singular-value diagnostics. Mass normalization fixes a continuation convention: exact zeros are invariant, nonzero magnitudes are not energy bounds. Film methods reject unqualified two-surface use.

`branch_tangent` differentiates the nonlinear fixed-Qs equations; reconverged field differences agree within 2.3×10⁻⁹. At μ=16/24 local field maxima, B/Bc(0)=1.375024885/1.375588023 and the k=0 zero mode aligns with the tangent. The 0.04095% spread is sensitivity, not an error bound. Selected near-Tc zero-mode changes agree with independent GL controls.

Near-parallel right modes defeat overlap-only labels. Complete reduced-frame duals, endpoint cluster checks and direct/midpoint consistency support sampled continuation without assuming symmetry. Ambiguous steps are halved; unsampled roots remain possible.

The μ=24 kxi0=.0625 local zero at Qs=1.518464530–1.518559686 is beyond the k=0 maximum. Its lower field on the descending branch is not an earlier accessible instability. At kxi0=.0078125 the projected mode aligns with the k=0 tangent (overlap .999999999841). At Qs=1.5125, dB/dQs=.009851>0 and the tracked eigenvalue .004098 approaches the positive k=0 value .004079. Its sorted index changes 0→27: other positive branches require classification.

## Low-mode classification and decision

The four-spectrum classification pilot reuses the saved increasing-field and maximum profiles; no nonlinear solves or full kernel sweep are needed. At Qs=1.5125:

|kxi0|Smallest real eigenvalue|Normal-component fraction|Normal roughness|
|---|---:|---:|---:|
|.015625|.0001098402|.8803|.99698|
|.0625|.0016477557|.1919|.68131|

Fractions use the chosen Euclidean nodal norm, not energy. Roughness is sum|u[i+1]−u[i]|²/(4 sum|u[i]|²); an alternating constant-amplitude sequence approaches1. Gap/tangential roughness of the first row is below.00067/.00048. The lowest normal component overlaps the weakest cell-averaging direction by.97687; its cell-average/nodal norm ratio is.02454. For bulk-normal boundary value0, the exact averaging matrix is C=(I+superdiag(1))/2; its smallest singular value at64 cells is.0121764. These quantities are reproducible from the retained vectors using ordinary NumPy SVD.

The soft family occupies a nearly alternating direction weakly seen by endpoint averages. **This does not prove it is spurious or may be discarded**: Maxwell coupling and continuum high-frequency behavior still matter. A penalty or filter would be premature.

At the retained maximum, kxi0=.25/.5 have minimum real parts.00952853/.01979839 and minimum absolute eigenvalues.00953937/.01986803. They include34/50 complex modes; positive real parts of this non-Hermitian pencil are not a thermodynamic stability theorem. No sampled zero or negative-real mode was found in these two larger-wave checks, and no unsampled interval is excluded.

**Recommendation: revise the next numerical step.** Before expanding the wave search, perform a finer-grid control of the soft family at fixed Qs/wave, checking its spatial pattern, cell-average suppression and relation to the smooth connected mode. Then decide whether the present nodal representation is adequate or needs a reviewable discretization change. This is more informative than refining another post-fold zero. Global k minimization, first-instability order, numerical convergence and dirty-coating/model gates remain open.

## Verification and reproduction

40 focused tests pass in13.306s, including classification without nonlinear solves, component/retained-frame layout, stale-output preservation and previous spectrum controls. [Full CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46595038804) at 06ceecb passes 1,218 tests in 295.080s (10 skipped), native compiler checks and moment replay. Byte compilation and diff checks pass; no separate typecheck target exists.

`mode_classification.json` has verified source/input hashes at06ceecb. Four native spectra took123.70s/182.25MiB peak RSS, zero swaps; frame conditions≤336, duality errors≤2.38×10⁻¹⁴ and backward errors≤7.10×10⁻¹⁶. It stores all eigenvalues/component metrics and the lowest32 right/dual pairs per wave, avoiding native reruns for offline classification (2,997,078bytes). Earlier sampled connection:309.68s/183.27MiB atf6ff8a9; its full CI passed1,218 tests,10 skipped.

Reproduce with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/branch_connection.py --classify`, first relocating the overwrite-protected output. Parent deadline30minutes; inherited cap8 spectra, four planned. No scientific worker remains; parked pre-SRF files stay untouched.
