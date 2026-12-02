# Milestone 3 — Born coating on nonlocal clean Nb

[Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4). **The fixed-thickness local Nb-limited candidate persists through 64 coating cells; a locally corrected 64-cell coating crossing is measured below. The critical wave/optimum is not depth-converged.** No global Bsh or enhancement is accepted. Milestone 2 stays frozen at `78d90bd`, acceptance open; no archival or continuation/classification framework.

**Matched depth control.** Keep thickness 185.40344 nm, T=1.85 K, ell=2.71 nm, coating μ/φ=8/16 and frequency rule fixed; Nb μ/φ/cells=16/32/64 and interface q=1.519770731 at kxiNb=.015625 are unchanged. Interpolation supplies seeds; original equations are reevaluated/reconverged.

|Coating cells|External field(T)|h at coating kxi=.4476087|
|---|---:|---:|
|32|.544757503|+5.55962e-9|
|48|.544858534|−1.38384e-5|
|64|.544894298|−3.02022e-5|

The field increment drops from +.10103 to +.03576 mT, supporting background convergence without a bound. The [64-cell background](born_coating_resolution_depth64.json) has original residual 2.65e-11, independent Nb-profile difference 9.4e-15 and tangent residual 2.0e-11. All four coating samples are negative, including the reevaluated fitted wave .55517/−2.233e-5; retained perturbation rows<6.9e-13. The fitted wave shifts from ≈.448/≈.495 to ≈.555 across 32/48/64 cells. Fit widths differ; these are local predictors, not converged minimizing waves. Steady background fields do not qualify the stability operator.

**Local retune and recorded stop.** [Two fixed thickness predictions](born_coating_depth64_retuned.json) reuse the Nb reference and 64-cell states. The old 32-cell slope is only an initial predictor; the next secant uses actual 64-cell residuals. The background at 186.7587 nm and .54777871 T converges, but the coating peak moves outside the final narrow wave interval. The protocol stops without accepting a candidate. [Two extra operator evaluations](born_coating_depth64_wave_bracket.json) extend that bracket on the same saved background; no background is repeated. The measured local peak remains slightly past zero.

[One residual correction](born_coating_depth64_corrected.json) interpolates between the two converged states only for initialization, reconverges original equations and reevaluates the bracket-selected fixed coating wave:

|Quantity|Measured 64-cell point|
|---|---:|
|Thickness|186.710991 nm|
|External field|0.547677465 T|
|Coating kxi / original h|0.5192313 / -4.712e-08|
|Original smallest singular value|5.262e-09|

Original background residual=8.92e-11, retained perturbation residual=1.14e-13; original singular value and normalization condition are retained. This is a sampled-wave near-crossing, not exact coincidence, a new wave optimization or global/first-loss Bsh. The unchanged Nb profile preserves its original finite-wave reference; the two sectors have different physical wavelengths. The residual correction does not remove depth, frequency, domain or material uncertainty.

**Physical criterion and limits.** The old `Jv=lambda Mv` scanner adds artificial sources away from zero; its signs are not energies. Keep original equations, normalize outer V, retain the inner magnetic equation and measure omitted outer h=Vprime−kW. A zero requires invertible normalization and nonzero surface V. Off-root h is not susceptibility; surface-zero modes, poles and unsampled roots remain open. No determinant parity, filtering or symmetrization.

Prior angular controls agree within 1.1e-12 at the matched wave. The [bulk-coating local point](born_bulk_local_wave_minimum.json) remains .47379768 T; separation from it is not established enhancement. The sampled Nb finite-wave reference is slightly after its isolated zero-wave turning point. Existing [Born benchmark tests](../test_srf_born.py) cover homogeneous finite-current transport and zero-current finite-wave gap response, but not an independent full finite-current spatial stability benchmark.

**Decision and cost.** Prioritize that independent finite-current response control before broadening the sweep; mode movement remains unresolved and another uniform-grid loop alone would not qualify the result. New phase 2807.46 s (46.8 min), peak reported RSS 247.0 MiB, zero swaps, one worker/single-thread BLAS, normal observed memory pressure. [Frozen protocols, hashes, positional arguments, the stopped run and all measured costs](born_null_controls.json) preserve reproduction; no dependencies or unrelated-workload changes. Production/tests remain unchanged from [passing CI at 5ad6830](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46779475466). Four new strict native builds and focused finite-value, residual/profile, hash and diff checks pass. No full suite repeated for data/docs, separate typecheck target or full-sweep estimate. The validated goal remains unfinished.
