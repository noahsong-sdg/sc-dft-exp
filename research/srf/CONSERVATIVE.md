> **Superseded sequencing, 3 December:** the user authorized the small map. Its executed coarse results and pressure-interrupted focused refinement are recorded in [EXPLORATORY_MAP.md](EXPLORATORY_MAP.md). The single-point-before-map recommendation below is historical.

# Conservative-field comparison: signal survives, disorder contrast unresolved

**Decision: continue the scientific comparison; do not start a thickness/disorder map.** At 1.85 K and fixed 186.710991 nm thickness, the baseline stack survives the complete sampled response envelope. The doubled-rate calculation remains unqualified. Neither a global Bsh nor a validated material enhancement is claimed.

|Computed state|Field, mT|Observed stability|
|---|---:|---|
|Coupled multilayer|539.596211|Uniform mode, both long-wave endpoints and all 16 finite-wave probes positive|
|Bulk coating, reused source-pinned control|504.017687|Negative kxi=.648813 mode|
|Clean bulk Nb, fresh refined control|274.853475|Negative uniform and kxi=.00390625 modes|

**What was calculated.** Same baseline Gamma=3.095321319, ell/xi=.507474399, ideal pair-blocking interface and clean Nb; 24/48 depth cells, 16x32 angles, existing 68-node compressed Matsubara rule through index8192. Nine coating waves span .03125–4 and seven Nb waves .00390625–4. Both k→0+ interface sectors are also tested; these are distinct from the physical coupled uniform mode. Exact wave lists, full modes and profiles are in `cell_conservative.json`.

The fresh background residual is 9.02e-10, uniform eigenvalue +.004965424, and layer endpoints +.112569245 / +.007422227. Maximum work asymmetry is 3.31e-16, eigen residual 4.08e-12 and Ward defect 2.68e-13; all computed eigenvalues are real. The current/field convention uses transport KAPPA=.731092363, corresponding to GL kappa=.7; reconstructing the surface field agrees to 1e-12 T. The interface field is **272.577244 mT**, near the bare-Nb control scale, making screening sensitivity consequential.

**Interpretation.** The **35.578524 mT tested-state separation** survives this refined sampled envelope. Negative bulk witnesses are not converged first-loss thresholds or global upper bounds. Previous angular/depth controls still show that the approximately548 mT crossing is grid-sensitive. No new angular, frequency, domain or continuous-wave error bound follows from positive samples. Independent energy/kernel controls retain their stated scope; this is a finite-domain weak-coupling model, not RF or real-material performance.

**Actual blocker and focused fix.** The doubled-Gamma attempt failed inside the Born solve during an outer Newton trial. The outer line search previously aborted instead of reducing that trial. A typed `BornConvergenceError` now rejects only such trial states; initial failures, unrelated exceptions and exhausted trials still fail explicitly. This preserves the equations and tolerances, preferable to loosening convergence or promoting a stale profile. All **31 focused regressions pass**, including recovery, invalid-seed/error propagation and all-trial failure cases. An identical-input retry passed the formerly failing coating trial, then warning memory pressure stopped the owned job before equilibrium converged. **No doubled-rate field, mode or physical sign is inferred.**

**Cost and next step.** Three attempts charge **67.56 minutes** on the monotonic phase counter, within the90-minute cap; 22.44minutes remain, without resetting historical budgets. The completed main process recorded **6.95hours wall / 49.94minutes CPU**, peak **700.66MiB**, zero swaps; CPU/swap totals for the two signal-interrupted attempts are unknown. Existing M5/32GiB Mac, Python3.9.6/NumPy2.0.2; no setup changes, Brave/VM/unrelated work untouched. No study remains running. Finish one qualified doubled-rate contrast when normal resource admission permits; do not repeat the baseline band. Its completion cost and the original fully validated Bsh(d,ell) schedule remain unbounded by current evidence.

**Public replay.** Raw executed protocols and source pins are embedded in `cell_conservative_interrupted.json`, `cell_conservative.json` and `cell_scattering_retry.json`; the first two use pre-fix source commit `f1c9d68`, while the retry pins the corrected sources. The former plan is explicitly marked executed/partially uncomputed. `cell_conservative_receipt.json` records checks, costs and plotting code. Extract `protocol_python` and run from the pinned checkout with single BLAS threads, after resource admission; a failed/partial replay is not a qualified state. The PR records the final Linux gate.

![Measured sampled spectra](cell_conservative_spectra.png)
