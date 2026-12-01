# Milestone 3 — Born coating on nonlocal clean Nb

[Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4). Milestone 2 stays frozen at `78d90bd`, acceptance open. No new continuation/classification framework or archival. **The full Bsh comparison is unfinished.**

**Problem and root fix (`2b261a7`).** The first impurity kernel mixed cell-averaged self-energies with nodal closure. Its replacement preserved exact coarse-grid clean agreement through clean-reference forcing. That forcing introduces an artificial source into the scattering equations: at Gamma=80, the uniform current/phase conservation residual was 32% on 32 cells. In simple terms, reproducing the old discretization was preserving the wrong constraint. Removing only the forcing reduces the same residual to ~2e-13.

Solve the physical nodal Riccati streaming/collision equations and their full implicit tangent, without forcing or obsolete clean-reference tangent maps. This directly removes the source; no fitted correction, tolerance relaxation or Usadel substitution. Zero-rate clean dispatch is unchanged; positive-rate clean convergence is checked under depth refinement. The collision tangent retains all six Nambu/Fourier channels: `(I−Gamma K)deltaSigma=Gamma P`, with `Gamma=hbar/(2 tau_imp Delta0)=pi xi0/(2ell)`.

**Physical controls.** In these conventions, `D_x delta j_x − k delta j_y = (2 sqrt(6)/pi) Delta delta R_phase` and `B²=−(2pi/sqrt(6)) integral j dq`. [Conservation evidence](born_conservation.json) includes controlled isolation and nonuniform refinement: residual 0.58%→0.030% across 8→32 cells. Tests independently cover reconverged tangents, Anderson invariance, clean convergence, approach to Usadel, static Nam stiffness and dirty-film/clean-substrate assembly. Zero-gap reflecting-film screening vanishes; a half-space with an imposed superconducting reservoir is not called a normal state. Full AC Nam conductivity is not implemented.

**Frequency and depth evidence (ideal dirty bulk, T/Tc=.102778).** Positive Gaussian rules compress dyadic blocks of the same discrete Matsubara sum, keeping low frequencies exact. [Direct validation](born_matsubara_validation.json): 68 nodes match all six 8,192-frequency finite-current outputs/tangents to 1.72e-9 max absolute difference, in .09978 versus 10.37908 s. The 104× speedup applies only to that uniform component.

|Spatial control at Qs=4.05, kxi0=.4|B/Bc(0)|Sampled real mode|Wall / peak RSS|
|---|---:|---:|---|
|[32 cells, cutoff 8192/order 6](born_bulk_conserving_tail.json)|.808553515|+6.26368e-5|489.77 s /243 MiB (two states)|
|[32 cells, cutoff 16384/order 8](born_bulk_tail_control.json)|.808553948|+6.25813e-5|229.69 s /248 MiB|
|[48 cells, cutoff 8192/order 6](born_bulk_conserving_tail48.json)|.806842630|+7.16599e-5|567.05 s /250 MiB|

All runs used one worker and zero swaps. The sign survives these controls; field sensitivities are +.000054% for frequency and −.212% for depth. These are fixed-state observations, **not threshold bounds**. All earlier nonconserving Born brackets/maps are superseded; historical receipts remain failure evidence. [Independent Usadel cutoff reference](dirty_bulk_cutoff_reference.json): .794223 Bc at 512 frequencies, not a finite-Gamma/kappa bound.

**Material correction.** The model applies scattering to a *clean-limit* lambda input. The old 120 nm input therefore predicts 176/409/713 nm screening for ell/xi=1/.1/.03. [Keckert et al., Table I/Sec. IV.A](https://lss.fnal.gov/archive/2018/pub/fermilab-pub-18-778-td.pdf) distinguish intrinsic lambda_L=65–89 nm from measured lambda(0)=160.0(3.9) nm. [Kubo 2026](https://journals.aps.org/prab/pdf/10.1103/2hv4-v8wf) likewise uses clean-limit lambda0. [Screening calibration](born_material_calibration.json): lambda_L=89 nm and Bc=.54 T imply model xi0=5.83 nm; matching 160 nm gives Gamma=3.09532, ell/xi0=.50747, ell=2.96 nm. Native static response agrees at 160 nm to five decimals. This calibrates one sample's screening, not all material physics.

**Execution and decision.** A two-fixed-state pilot at d=3 xi_Nb (~131 nm), Qs=8/8.5, T=1.85 K is running with 32 coating/64 substrate cells. London screening supplies only its initial guess. Reproduce with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/born_sweep.py --pilot --output research/srf/born_calibrated_pilot.json`; existing outputs are protected. The bulk runner exposes matching `--gamma`/`--lambda-ratio` controls. Continue the calibrated pilot; revise the original material grid before expansion. Matched bulk thresholds, angular/wave/depth sensitivity, complex-pencil/energy qualification and strong-coupling assumptions remain open. No validated enhancement or physical discovery is claimed.

**Checks.** Two new physical-limit tests pass in 4.179 s. [Final application-source CI at `4e2a85d`](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46732589691): 1,242 tests pass in 266.942 s (10 skipped), strict native builds and required moment replay. No separate typecheck target. Linux's 132-character declaration failure is fixed by continuation; both native test builds explicitly enforce that limit. Python compilation and diff checks pass.

Born conventions: [Kubo 2022](https://doi.org/10.1103/PhysRevApplied.17.014018). Dirty reference: [Kubo 2021](https://doi.org/10.1088/1361-6668/abdedd).
