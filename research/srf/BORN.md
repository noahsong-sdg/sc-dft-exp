# Milestone 3 — Born coating on nonlocal clean Nb

[Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4). Milestone 2 stays frozen at `78d90bd`, acceptance open. **Continue targeted physical-threshold calculations before a full thickness/disorder sweep.** The validated Bsh goal is unfinished; no archival or new continuation/classification framework.

**Why the criterion changed.** `HalfSpace.eigenmodes` solves the non-variational pencil `Jv=lambda Mv`. Nonzero lambda adds sources to the physical equations, so its sign is not an energy sign or growth rate. [Negative values at zero field](born_calibrated_bulk_zero.json) exposed that acceptance error. No kernel modification is justified by those signs. The existing full sweep's minimum-real scanner is superseded as an acceptance method; the fixed-state pilot remains usable.

**Original-equation test.** [Kubo 2026, Eqs. 8–9](https://journals.aps.org/prab/pdf/10.1103/2hv4-v8wf) uses `h=Vprime−kW` and fixed-field `h(0)=0`. Replace that row by normalization `V(0)=1`, solve the remaining equations, then measure the omitted magnetic residual. Its zero is an original-equation null if the normalized matrix is nonsingular and the mode has nonzero surface V. Off-root this is an auxiliary residual, not a driven susceptibility. It avoids the arbitrary eigenvalue mass without changing the kernel. It is not a global stability certificate.

|Matched bulk near-null, kxi0=.4|32 cells|40 cells|
|---|---:|---:|
|q|1.3219676|1.3285455|
|Background field (T)|.4734006|.4745971|
|Magnetic boundary residual|−1.04e-8|−8.14e-10|
|Other perturbation residuals|<5.1e-13|<1.9e-12|
|Original smallest singular value|1.22e-9|8.18e-11|

[32-cell state](born_boundary_root32.json); [40-cell prediction](born_boundary_root40.json) and [corrected state](born_boundary_null40.json). All inputs except depth resolution and matched q are held fixed; backgrounds fully reconverge. The observed near-null field shift is **+.25275%**, not an uncertainty bound. A fixed-q background comparison alone had shifted −.1374%, illustrating why the null itself needed checking. The normalized condition numbers are 4.65e6/9.00e6; sampled conditioning does not exclude unsampled poles or roots. No first-instability or global-minimum claim.

**Coating comparison.** At 1.85 K, [calibrated](born_material_calibration_si.json) d≈168 nm, ell=2.71 nm and Gamma=3.09532, the [saved coating state](born_critical_seeded.json) reaches **.4946416 T**. For its two-surface problem, replace both magnetic rows by independent surface V amplitudes. Two RHS solves give the omitted 2×2 boundary map H. A null requires Hc=0 when the normalized interior solve is invertible; modes with zero V on both surfaces require separate assessment.

[Zero-field and q=9 control](born_coating_boundary.json), plus [wave controls](born_coating_wave_controls.json) and [long-wave controls](born_coating_longwave_controls.json), give:

|Coating kxi0|Smallest boundary singular value at zero field|At .4946416 T|
|---|---:|---:|
|.05|9.89306e-3|7.17495e-3|
|.1|4.15422e-3|2.41402e-3|
|.2|1.29474e-3|5.68558e-4|
|.4|6.69390e-4|2.56303e-4|
|.8|5.77282e-4|2.29058e-4|

These maps are nonsingular at the sampled points; retained-equation residuals are <9.3e-14. Background gap/interior-Maxwell residuals are <1.1e-13. Full matrices are preserved without symmetrization; outward-map asymmetry reaches 2.84% at finite current, not a field error bound. Their singular values are not energies or comparable across arbitrary normalizations. The coating background is **20.04 mT above** the matched bulk near-null, but no stable-path, minimizing-wave or Bsh enhancement claim follows from these samples.

**Independent controls and cost.** The clean finite-wave angular-integral test checks both induced current components: >3× error reduction per 16→32→64-cell doubling, finest absolute error <5e-4. [Finite-Gamma homogeneous reference](born_uniform_crosscheck.json) separately matches current/gap tangent within 8.2e-10 relative. Original conserving Born, clean/Usadel/static-Nam controls remain tested; full AC Nam conductivity is absent. Material/strong-coupling uncertainty remains separate from numerical sensitivity.

The two new 40-cell runs took 340.74/191.01 s; ten coating state/wave evaluations took 375.04 s. New phase total **906.79 s (15.1 minutes)**, each experiment <247 MiB reported peak RSS, zero swaps; one scientific worker/single-thread BLAS. [Exact protocols, hashes, costs and prior failures](born_null_controls.json) support reproduction in a temporary repository copy. No new setup dependency or paid compute.

**Next decisive test:** check the original-equation boundaries through the saved increasing-current states, then try q=9.5 from the q=9 seed. Check coupled and isolated-substrate zero-wave slopes plus both finite-wave sectors; bracket a candidate loss without assuming the earlier path is stable. Then resolve wave, depth, angular and domain sensitivity against both bulk controls. A new full-goal time estimate is unsupported; current pilots establish minutes per state, while prior failed initialization remains relevant.

**Verification:** [CI at `5ad6830`](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46779475466): 1,248 tests/309.751 s, 10 skipped, strict native builds and required replay passed. Production/test code is unchanged from that gate; native builds in all new experiments, source/input pins, background/residual and diff checks pass. No separate typecheck target.
