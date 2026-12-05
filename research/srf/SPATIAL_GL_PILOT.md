# Spatial GL pilot on the Mac

## Decision

Continue spatial qualification, not the physical scattering sweep. The large near-Tc field/profile mismatch shrinks substantially on a much finer surface mesh, and the calculation fits comfortably in laptop memory. The near-threshold mode signs remain depth-sensitive; neither the GL stability benchmark nor the low-temperature wavelength crossover is accepted.

## Comparison and controls

The unchanged `nb_near_tc.py` follows `born_cell.evaluate` through the conserving Born self-consistency and exact tangent, then `cell_stack.Background`, its zero-wave response and `finite_wave_matrix`. All new states use T/Tc=.98, Gamma=pi/2, intrinsic clean kappa=.73109236, the same 68-node Matsubara rule, specular boundary conditions, GL surface momentum and k*lambda_GL=.5. The field is normalized by the full BCS Bc(T), not Bc(0). Angular batching changes storage, not the quadrature or impurity vertex.

| Cells / polar / azimuths | B/Bc(T) | Excess over GL | Uniform mode | Finite-wave mode |
|---|---:|---:|---:|---:|
|128 / 4 / 8|1.221824888|.61708%|1.95481e-5|1.50258e-5|
|192 / 4 / 8|1.218482186|.34181%|5.89105e-6|1.07999e-6|
|128 / 8 / 8|1.221804770|.61542%|1.95077e-5|1.49661e-5|

The GL field is 1.214331537. Increasing depth resolution lowers the field by 0.27358%; doubling the polar rule changes it by only .00165%. These are observed sensitivities, not rigorous error bounds. Azimuthal, Matsubara and domain parameters were held fixed, not independently requalified here. The finite-wave eigenvalues are the recorded work-weighted values; their signs and residuals, rather than unconverted magnitudes relative to GL's distinct variables, are the comparison.

The historical 32-cell T/Tc=.999 result was 1.439027526,18.50% above GL. Its maximum cell-center gap-profile discrepancy was .20140 of the bulk gap; the 192-cell/.98 result is .003148. Maximum normalized momentum discrepancy falls from .04826 to .001218. This historical comparison changes temperature, angles and mesh together: it supports the diagnosed resolution problem but does not isolate its effect. The new128/192 comparison does isolate the mesh at fixed temperature/angles. Momentum-profile discrepancies are small but nonmonotonic across those two grids. The profile receipt compares cell values with interpolated GL values at common normalized cell centers; it is not a continuum-error certificate.

## Why this route

Independent Fourier/Bloch controls identified the root cause: piecewise-constant characteristic cells distort the normal-gradient response on the old long mesh. A small Newton residual or Ward defect does not remove that bias. In plain terms, the earlier calculation solved an inadequately resolved spatial model very accurately.

No production physics changed in this batch. The prior exact angular-streaming fix makes refinement possible without retaining all angular tangents at once. Moving the pilot to T/Tc=.98 shortens the domain from 177.19 to 39.62xi0; 192 cells give first-cell width .06494xi0. This is cheaper than blindly refining the old near-Tc domain, and the same-temperature mesh control avoids attributing every improvement to resolution. It also leaves genuine finite-temperature corrections to leading GL, which must not be called discretization error.

All backgrounds meet the 2e-11 residual threshold. The completed finite-wave checks meet the existing 1e-8 conservation threshold with defects below 1e-15; eigenpair residuals are about 3e-15. These verify algebraic closure, not physical accuracy. GL at this state has positive uniform and negative finite-wave modes; none of these three microscopic grids reproduces that sign pattern. GL's finite-wave/uniform threshold separation is only about .002%, much smaller than the measured field sensitivity. Matching its narrow sign window is not established by these runs.

## Cost and next decisive test

The192-cell pilot took 19.08min at 183.6MiB sampled group peak; the 128-cell mesh control took 11.51min at 112.7MiB, and its doubled-polar control 21.81min at 105.8MiB maximum individual descendant RSS. Guarded computation plus profile postprocessing totals 52.405min of the separately authorized 60min; 7.595min remains. The inherited four-hour remainder stays 38.010s, unchanged. Admission waiting is separate from scientific computation. All guard runs exited0 under normal memory pressure; Brave and unrelated workloads were untouched. Retained outputs, note and receipts are under 200KiB. No full-run runtime was inferred from a single small kernel.

Next use one 256-cell state at the same T/Tc, 4x8 angular rule, surface momentum and frequency rule. It directly tests the depth-sensitive signs and field trend; do not retune material parameters or start another map. A rough 30–50minute estimate follows from the measured per-evaluation128/192 costs and three/four background evaluations, not a tight runtime guarantee. Require the usual pressure admission, modest memory and a bounded worker. A changed mode sign would resolve the present sampled-grid verdict, not certify a GL critical-wave transition: finite-temperature effects and quantitative spatial convergence still need separation. The tiny GL threshold window is unsuitable as a first accuracy target.

Raw states: `nb_near_tc_resolved.json`, `nb_near_tc_resolved_mesh.json`, `nb_near_tc_resolved_angular.json`. Profile comparison: `nb_near_tc_resolved_profiles.json`. Source/data hashes, guard outcomes, exact costs and preserved allocations: `nb_near_tc_resolved_receipt.json` and `nb_near_tc_resolved_allocation.json`. No new physical discovery or accepted Bsh is claimed.
