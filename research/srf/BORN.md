# Milestone 3 — Born coating on nonlocal clean Nb

[Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4). **The local ~0.545 T candidate survives isolated coating angular/depth controls; the precise coating–Nb coincidence at 185.4 nm is not depth-converged.** Next confirm coating depth sensitivity before retuning that intersection or widening thickness/disorder coverage. Global Bsh, enhancement and the optimum remain unvalidated. Milestone 2 stays frozen at `78d90bd`, acceptance open; no archival or new continuation/classification framework.

**Resolution experiment.** Keep thickness 185.40344 nm, ell=2.71 nm, T=1.85 K, the frequency rule and Nb μ/φ/cells 16/32/64 fixed. Reuse Nb interface q=1.519770731 at kxiNb=.015625. Refine each coating discretization separately, evaluate the original background and reconverge when necessary, then check the original coating wave and its neighbors. Interpolation only initializes the depth solve.

|Coating μ/φ/cells|External field(T)|Coating h at kxiCoat=.4476087|
|---|---:|---:|
|8/16/32 baseline|.544757503|+5.55962e-9|
|12/16/32 polar|.544757503|+5.55969e-9|
|8/32/32 azimuth|.544757503|+5.55858e-9|
|8/16/48 depth|.544858534|−1.38384e-5|

[Polar](born_coating_resolution_polar.json) and [azimuth](born_coating_resolution_azimuth.json) matched-wave changes are 7.1e-14/−1.04e-12. Their initial profiles already satisfy the original solver tolerance; identical stored fields do not establish exact angular invariance. Original residuals<3.4e-10 and neighboring waves retain their lower-field h sign.

The [48-cell background](born_coating_resolution_depth.json) converges to residual 2.86e-11, with independent Nb-profile difference 4.7e-15. The same Nb operator/reference therefore persists while external field shifts by **+.10103 mT(.01855%)**. All four coating samples have negative h: .38761/−2.380e-5, .44761/−1.384e-5, .50761/−1.161e-5 and the fitted-wave prediction .49492/−1.164e-5. The coating has moved away from marginality at this thickness. The local Nb-limited candidate survives these samples; the accurately tuned two-sector intersection does not. Neither a new intersection nor a global first-loss field was solved.

Across the controls, retained perturbation rows<2.9e-13; normalization conditions≤7.42e6. Original smallest singular values are recorded, not interpreted as energies. Wide wave-triplet fits are predictors: their actual reevaluations are retained, and fitted waves are not claimed as converged minimizers. No transfer of the old bulk/grid error or an invented numerical bound.

**Physical criterion.** The old `Jv=lambda Mv` scanner adds artificial sources away from zero; its eigenvalue signs cannot rank energies. Retain original equations, normalize outer-surface V and measure omitted magnetic h=Vprime−kW, keeping the film's inner magnetic equation. A zero identifies an original-equation null only with invertible normalization and nonzero surface V. Off-root h is not susceptibility. Surface-zero modes, unsampled roots/poles and intermediate waves remain limitations; no parity, filtering or symmetrization.

**Prior evidence.** The [32-cell intersection and correction](born_coincident_coating_null_corrected.json) gave 185.40344 nm/.54475750 T with coating/Nb h=5.56e-9/4.75e-9 at distinct physical wavelengths. The first thickness prediction overshot; its receipt remains preserved. The [40-cell bulk-coating local wave minimum](born_bulk_local_wave_minimum.json) is .47379768 T at kxiCoat=.4866286, original h=−1.74e-9, .79944 mT below the former fixed-wave point. The observed ~71 mT separation is **not demonstrated Bsh enhancement**, a global minimum or optimized thickness. The selected Nb finite-wave reference lies slightly after its isolated zero-wave turning point. Earlier 168-nm substrate controls span .20875 mT(.04125%); that is not a bound transferable to 185 nm.

**Decision.** Continue with a further coating depth check, then retune the two-sector thickness at the better resolved grid. Reusing the Nb reference avoids another expensive Nb root search: only the auxiliary field row of `Stack.assemble(...,fixed_field=True)` is replaced, retaining every physical row and exact constraint Jacobian. Global mode selection, joint refinement, frequency/domain and weak-coupling material uncertainty remain open before an accepted sweep/comparison.

**Cost and verification.** New phase 916.74 s (15.3 minutes), peak reported RSS 246.0 MiB, zero swaps; one worker/single-thread BLAS, normal observed memory pressure, no dependencies or unrelated workload changes. Azimuth/depth exceeded estimates; all finished within 1200 s per-case deadlines. [Frozen protocols with positional arguments, source/input hashes and measured costs](born_null_controls.json) preserve reproduction. Production/tests are unchanged from [passing CI at 5ad6830](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46779475466):1,248 tests,10 skips, native builds and required replay. Three new strict native builds, all receipt/producer hashes, new input/source hashes, finite-value, residual/profile/tangent and diff checks pass. No separate typecheck target. Goal remains unfinished.
