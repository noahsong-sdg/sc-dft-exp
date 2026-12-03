# Three thicknesses, two scattering rates at a common applied field

This experiment screens survival at **539.596211 mT and 1.85 K**. It does not measure Bsh(d,ell), establish a continuous-wave minimum, or predict real RF performance. The qualified 186.710991 nm baseline is reused without recomputing its response band. Gamma=3.095321319 corresponds to ell/xi=.507474399; doubled Gamma halves that mean free path.

The initial 16/32-cell, 8x16-angle screen found both 250 nm points positive in the uniform sector, both layer k→0+ sectors, and three finite probes. Both 150 nm backgrounds reached their 600-second point budgets without qualification. The doubled-rate 186.710991 nm background failed its Newton line search. These three cases are **unresolved**, not evidence of physical instability. The baseline retains its previously qualified 24/48-cell,16x32-angle uniform/endpoints/16-wave result.

|Thickness, nm|Gamma, ell/xi=.5075|2Gamma, ell/xi=.2537|
|---|---|---|
|150|Unresolved: 600 s budget|Unresolved: 600 s budget|
|186.711|Reused qualified baseline: positive full sampled band|Unresolved: Newton line search|
|250|Positive coarse screen|Positive coarse screen; partial fine controls positive|

The minimum among the coarse tested sectors is +.012258259 at250nm/Gamma and +.005565782 at250nm/2Gamma, both coupled uniform modes. Refinement of250nm/2Gamma to24/48cells and16x32angles gives background residual2.65e-12, uniform+.003869139, coating endpoint+.125139192, Nb endpoint+.005719492. Six Nb finite-wave probes from.00390625 through2 remain positive (smallest+.005719869); the last Nb wave4 and **all refined coating finite waves remain uncomputed**. These eigenvalue shifts are observed discretization sensitivity, not error bounds. Interface field273.444122mT is **1.409353mT below** the existing negative Nb bulk witness274.853475mT, a tested-state comparison, not a bulk threshold margin.

**Decision: continue focused validation at250nm/2Gamma before expanding the map.** Thicker coating is a promising way to retain survival at stronger scattering; no optimal thickness or robust disorder trend is established because three cells remain unresolved. First finish its remaining ten finite waves from the saved qualified profile, then check angular sensitivity and the matching doubled-rate bulk coating. A negative coating mode, angular sign reversal or earlier continuous-wave instability could overturn the candidate. Do not rerun the baseline or interpret nonlinear failures as a phase boundary. The second250nm refinement and angular control were not started.

**Cost and interruption.** The complete screen used1690.82s including supervision; focused refinement used923.23s before the macOS warning-pressure guard terminated its owned process group. Total charged43.57min of the new120min phase, leaving76.43min; historical phase costs remain separate. Sampled group peaks101.62MiB and644.58MiB respectively. Fine-run CPU/swap totals are unavailable after termination; do not substitute wall time. Both monitors, exact data hashes and plot source are in `exploratory_receipt.json`. No scientific process remains running. Brave, VMs and unrelated workloads were untouched. No new environment setup was needed; output artifacts total well below1MiB. Memory pressure remains the immediate blocker; resume only after normal-pressure admission.

At observed approximately90s per refined Nb wave and approximately48s per zero-wave coating evaluation, the remaining band should be an order of10–20minutes if rates persist. Finite-wave coating costs and angular-background convergence are not yet measured here, so this is a planning estimate, not a certified runtime. Full validated Bsh(d,ell) completion cost remains unknown.

![Exploratory fixed-field map](exploratory_map.png)

## Method and interpretation

The old momentum-controlled route required repeated background solves to match a field. Here the outer field is imposed directly by eliminating Qs from the existing boundary equation. Its analytic Jacobian includes that boundary dependence; the original potential Jacobian is retained for physical stability and branch tangents. A regression compares the original background, surface field, all Jacobian columns, uniform matrix and branch tangent. Equations, Born self-consistency, current, gap and tolerances are unchanged. Only coating thickness and its impurity rate vary; the Nb domain, material constants, pair-blocking interface and 68-node compressed Matsubara rule through index8192 are shared.

Seed interpolation is local to each material and scales fractional coating depth. A seed is not a qualified state. Every new point solves a fresh background. Positive coarse points receive 24/48 cells,16x32 angles and the full 16-wave band. Additional angular controls are reserved for survivors. Smallest eigenvalues are reported with their sector and discretization; their magnitudes are not physical error bars or directly comparable across differently sized matrices. Nonconvergence never becomes a negative stability sign.

The spectral diagnostic now uses the established einsum contraction and rejects nonfinite values explicitly. NaN comparisons previously bypassed magnitude guards; the new regression covers nonfinite eigenvalues and asymmetry. All qualified coarse diagnostics were checked finite, and the exact original screen source is embedded and hash-verified, so this diagnostic correction does not erase or silently rewrite those results.

## Reproduction and limits

Run `exploratory_map.py` from this directory's parent checkout with one BLAS thread; `--resolution screen`, `fine` or `angular` selects the recorded protocol. Existing output files are deliberately not overwritten. Artifacts embed the exact driver source, dependency hashes, profiles, residuals, modes, failures, wall time and peak process RSS. The two finer cases are selected by `--points d250_g2 d250_g1`. Run only under the repository resource policy; the driver point limits are supplemented by an external process-group memory/pressure guard.

This screen cannot establish stronger-disorder enhancement over bulk from the old baseline-rate bulk witness. A matching doubled-rate bulk control, continuous-wave first loss, frequency/domain convergence and physical-model qualification remain necessary. Previous near-crossing angular/depth sign reversals remain evidence against treating coarse positivity as a publication result.

## Verification

`OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest research.test_srf_cell_stack research.test_srf_born_cell -q`: **34 passed in5.430s**. Embedded screen protocol hash and every completed spectral diagnostic verified; `git diff --check` passed. Final remote native-build/full-regression/moment-replay gate is recorded on the PR. No numerical error bound follows from these software checks.
