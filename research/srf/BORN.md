# Milestone 3 — Born coating on nonlocal clean Nb

[Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4). Milestone 2 stays frozen at `78d90bd`, acceptance open. No continuation/classification framework or archival. **Full Bsh comparison unfinished; revise before a full sweep.**

**Root fix.** Cell-averaged impurity self-energies conflicted with nodal closure. The first repair retained clean-reference forcing: an artificial scattering source, giving 32% uniform current/phase conservation error at Gamma=80/32 cells. In simple terms, exact agreement with the old discretization preserved the wrong constraint. Removing only that forcing gives ~2e-13. Physical nodal Riccati equations and full implicit six-channel tangent `(I−Gamma K)deltaSigma=Gamma P` replace forcing/reference-tangent machinery. This removes the source directly, without fitted compensation or relaxed tolerances. Zero-rate dispatch is unchanged; positive-rate clean convergence is checked under refinement.

**Controls.** `Gamma=hbar/(2 tau_imp Delta0)=pi xi0/(2ell)`; `D_x delta j_x−k delta j_y=(2sqrt(6)/pi)Delta delta R_phase`; `B²=−(2pi/sqrt(6))integral j dq`. [Nonuniform conservation](born_conservation.json) improves .58%→.030% across 8→32 cells. Tests cover reconverged tangents, Anderson invariance, clean/Usadel limits, static Nam stiffness and coating/substrate assembly. Reflecting-film zero-gap screening vanishes. Full AC Nam conductivity is absent.

[Positive Matsubara compression](born_matsubara_validation.json) preserves the same discrete sum: 68 nodes match all six direct 8,192-frequency finite-current outputs/tangents within 1.72e-9. Measured .09978 versus 10.37908 s is a 104× **uniform-component** speedup.

|Dirty bulk control, Qs=4.05, kxi0=.4|B/Bc(0)|Sampled real mode|Wall / peak RSS|
|---|---:|---:|---|
|[32 cells, cutoff8192/order6](born_bulk_conserving_tail.json)|.808553515|+6.26368e-5|489.77 s /243 MiB (two states)|
|[32 cells, cutoff16384/order8](born_bulk_tail_control.json)|.808553948|+6.25813e-5|229.69 s /248 MiB|
|[48 cells, cutoff8192/order6](born_bulk_conserving_tail48.json)|.806842630|+7.16599e-5|567.05 s /250 MiB|

Zero swaps. Frequency/depth field shifts +.000054%/−.212% are observations, **not threshold bounds**. Earlier nonconserving brackets/maps are superseded. [Independent Usadel reference](dirty_bulk_cutoff_reference.json): .794223 Bc at 512 frequencies, not a finite-Gamma/kappa bound.

**Material correction.** Scattering acts on clean-limit lambda; the old 120-nm input predicts 176/409/713-nm screening for ell/xi=1/.1/.03. [Keckert Table I/Sec.IV.A](https://lss.fnal.gov/archive/2018/pub/fermilab-pub-18-778-td.pdf) distinguish intrinsic lambda_L=65–89 nm from measured 160.0(3.9) nm. [Kubo 2026](https://journals.aps.org/prab/pdf/10.1103/2hv4-v8wf) defines clean lambda0. [SI calibration](born_material_calibration_si.json) enforces `Bc0 lambda0 xi0=sqrt(3/2)hbar/(pi e)`; independently fixing Nb kappa, 32 nm and .2 T violated this by 9.2%. Keep kappa/.2 T, derive lambda_Nb=30.63 nm. Coating lambda_L=89 nm/Bc=.54 T gives xi0=5.34 nm; matching 160-nm screening gives Gamma=3.09532/ell=2.71 nm, verified natively. This fits one sample’s screening, not all material physics; old nominal receipts remain superseded for SI mapping.

**Pilot.** [Unanchored d=3/Qs=8](born_calibrated_pilot.json) failed to converge before stopping at 838.07 s/~242 MiB, not proof of nonexistence. [Anchored d=4 xi_Nb (~168 nm)](born_calibrated_anchored.json), 1.85 K, ell=2.71 nm: Qs=4/6/8 converge to .229700/.341458/.447304 T, residuals 8.03e-12/9.90e-9/5.71e-10. Final minimum coating/Nb gaps .90096/.91202. London screening is only the initial guess. The 1,800.12-s deadline stopped the final mode batch; peak249 MiB/zero swaps.

Saved-profile tests: [film kxi0=.2](born_calibrated_single_mode.json) minimum real +.143664, **14 complex modes**, 126.54 s/243 MiB; [Nb kxi0=.25](born_calibrated_substrate_mode.json) +.027730, closest magnitude .011751, **38 complex modes**, 18.16 s/247 MiB. Algebraic backward errors <4e-15 validate pencil solves, not physical stability. These backgrounds are not accepted Bsh values.

**Next decisive test:** mixed gap/current variational reciprocity on smooth perturbations under depth refinement. Exact differentiation/conservation do not establish energy reciprocity; complex modes alone do not prove instability. Then resolve a physical zero and matched bulk thresholds before thickness/ell sweeps. A coating tangent costs ~2 minutes; refinement, implementation and full-goal costs remain unmeasured. Angular/wave/depth convergence and strong-coupling uncertainty remain open. No enhancement claimed.

Reproduce backgrounds: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/born_sweep.py --pilot --output <new-receipt.json>` (existing outputs protected). Bulk matching uses `--gamma`/`--lambda-ratio`.

**Verification:** [CI at `6bd41db`](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46735762485): 1,244 tests/377.620 s, 10 skipped, strict native builds and moment replay. Normal/calibration checks: 2 pass/4.179 s; receipt/geometry/SI/native checks: 3 pass/4.130 s. A 140-character declaration is split; native tests enforce 132 columns. Python compilation/diff and receipt/source hashes pass; no separate typecheck target.

Conventions: [Kubo 2022](https://doi.org/10.1103/PhysRevApplied.17.014018); dirty reference: [Kubo 2021](https://doi.org/10.1088/1361-6668/abdedd).
