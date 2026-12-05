# Spatial GL pilot on the Mac

## Decision

The 256-cell run recovers GL's qualitative sign pattern: the uniform mode is positive while the tested finite-wave mode is negative. The 192-cell positive finite-wave verdict does not survive refinement. This resolves the immediate sampled-grid question, not quantitative spatial convergence, global Bsh, or the low-temperature wavelength crossover.

The next useful qualification belongs at the scientific target temperature: test transport-scale resolution on the existing strongly scattered Nb point before extending the physical curve. Do not make another single matched GL momentum or the approximately .002% GL field window the campaign's completion criterion.

## Fixed-input comparison

The unchanged path is `nb_near_tc.py` -> `born_cell.evaluate` (conserving Born self-consistency and exact tangent) -> `cell_stack.Background` -> zero/finite-wave stability. All new states use T/Tc=.98, Gamma=pi/2, clean intrinsic kappa=.73109236, 68 Matsubara nodes, the same specular boundaries, GL surface momentum and tested k*lambda_GL=.5. B/Bc uses the full BCS Bc(T), not Bc(0). Batching changes storage, not angular weights or impurity feedback.

| Cells / polar / azimuths | B/Bc(T) | Excess over GL | Uniform mode | Finite-wave mode |
|---|---:|---:|---:|---:|
|128 / 4 / 8|1.221824888|.61708%|1.95481e-5|1.50258e-5|
|192 / 4 / 8|1.218482186|.34181%|5.89105e-6|1.07999e-6|
|256 / 4 / 8|1.217187364|.23518%|2.34815e-6|-1.79938e-6|
|128 / 8 / 8|1.221804770|.61542%|1.95077e-5|1.49661e-5|

The GL field is 1.214331537. The 128->192 field step is -.27358%; the 192->256 step is -.10627%. Doubling only polar resolution at 128 cells shifts the field by -.00165% and the finite-wave value by -5.97e-8, versus -2.88e-6 for the latest depth step. These are sensitivities, not rigorous error bounds. The latest uniform/finite mode steps are 1.51/1.60 times their 256-cell distances from zero: the signs are not quantitatively converged. Work-weighted microscopic eigenvalue magnitudes are not directly compared with GL's differently normalized variables.

The historical 32-cell/.999 field was 18.50% above GL; its maximum normalized gap-profile discrepancy was .20140, versus .002002 at 256 cells/.98. That historical comparison changes temperature, angles and mesh together. The new 128/192/256 comparison isolates mesh at fixed temperature and angles. Gap-profile agreement improves; normalized momentum discrepancies remain small but nonmonotonic (.001218 at 192 cells, .001404 at 256). Profiles are compared at common normalized cell centers using GL interpolation, not treated as continuum-error certificates.

## Cause, verification and limits

Independent Fourier/Bloch controls diagnosed normal-gradient bias from piecewise-constant characteristic cells. In plain terms, accurate solution of a coarse spatial approximation did not make that approximation accurate. No coefficients were fitted or rescaled, and no production physics changed here. Angular streaming permits refinement in modest memory; moving to .98 shortens the required domain to 39.62xi0. At 256 cells the first-cell width is about .0486xi0. Resolving the physical transport scale is more informative than blindly repeating the old coarse mesh.

The 256-cell background residual is 5.17e-13, finite-wave Ward defect 1.08e-15 and eigenpair residual at most 6.08e-15. Source/input hashes and finite numeric values were checked. These establish algebraic closure. Finite-temperature corrections to leading GL, azimuthal/frequency/domain sensitivity and quantitative spatial error remain distinct open qualifications. A matching sign pattern on one fine grid does not prove a converged critical-wave transition or 1% physical accuracy.

## Cost and next scientific gate

The 256-cell run plus profile comparison took 32.141 minutes, peaking at 313.4 MiB sampled process-group RSS. It fit the authorized 50-minute cap, leaving 17.859 minutes. The earlier hour's 7.595-minute remainder and original four-hour remainder of 38.010 seconds are unchanged. All owned workers finished under normal memory pressure; Brave and unrelated workloads were untouched. The earlier three full controls cost 52.405 minutes with peak 184 MiB. Runtime estimates now have an end-to-end measurement, not just a small-kernel timing.

Next qualify the existing low-temperature ell/xi0=1 point by doubling the refined depth cells from 32 to 64 while retaining its 10xi0 domain and angular/frequency rules; reuse its profile only as a seed and reconverge. Time a representative fixed-input computation before committing to threshold or wave sweeps. Existing joint low-temperature controls took 29–31 minutes for two states and selected waves, but neither that number nor the near-Tc timing tightly predicts this finer finite-current run. Its actual cost needs measurement. Only then refine the matched clean anchor/thresholds needed to test whether the exploratory roughly 32.7mT suppression survives. The recovered qualitative GL control does not establish a physical wavelength claim or justify a broad map.

Raw states and original receipts remain intact. `nb_near_tc_256.json`, `nb_near_tc_256_comparison.json` and `nb_near_tc_256_receipt.json` add the new state, executable comparison protocol, hashes, costs and acceptance limits. The corresponding allocation file records authorization without resetting prior balances. This numerical milestone does not complete the novel, publishable scattering-curve goal.
