# Spatial bulk limit: evidence and decision

**Continue; finite-kappa/global calibration remains open.** The spatial solver matches the independent current-to-field integral within0.22% on the initial grid, improves with depth refinement, and exhibits the expected screening-dependent instability. This supports the calculation, not a validated global Bsh or multilayer enhancement.

The subsequent [actual-parameter critical-wave/joint control](CRITICAL_WAVE.md) finds a480mT sign reversal under joint resolution; the matched-limit trend here does not certify that threshold.

## Matched evidence

Execution: `spatial_bulk_limit.py` → `Background.solve/assemble` → `born_cell.evaluate`; `finite_wave_matrix` supplies the work-conjugate spectrum. Production equations are unchanged. The bulk Maxwell coefficient exactly matches the earlier stack-to-local-coordinate conversion.

Hold T/Tc=1.85/18, Gamma=6.190642638333088, frequency rule, specular boundaries and microscopic units fixed. Multiply clean kappa=16.66910372 by4 or16; use C=sqrt(6)/(pi*kappa²), scaling the far domain with screening length. This is a formal parameter test, not an independently tunable real-Nb3Sn material prediction. Fields are B/Bc0, Bc0=.54T. The independent route reconverges the homogeneous gap and integrates analytic angular Born current at the **same surface q**. Its qualified depairing threshold is **0.813933974 Bc0**; [Lin–Gurevich](https://arxiv.org/html/1202.5513) supplies this large-kappa reference, not a matching finite-kappa target.

| Screening multiplier | Cells/angles | q | Spatial B/Bc0 | Independent B/Bc0 | k*xi0 | Eigenvalue |
|---|---|---:|---:|---:|---:|---:|
|4|32 /12x24|1.68|.856245188|.858094091|.3|+.02885958|
|4|same|1.68|same|same|.45|+.01143214|
|4|same|1.68|same|same|.65|+.00571902|
|16|32 /12x24|1.68|.856187070|.858094091|.3|−.00741823|
|16|32 /12x24|1.62|.831724642|.833577358|.3|+.06042565|
|16, depth|40 /12x24|1.68|.856878680|.858094091|.3|−.01442986|
|16, angular|32 /16x32|1.68|.856187070|.858094091|.3|−.00741823|

At16x, the **selected** k=.3 crossing is between449.13 and462.34mT, closer to the homogeneous439.52mT than the earlier physical-parameter coating candidate475–485mT. One positive wave does not bound global Bsh from below. No continuous-wave minimum or infinite-kappa extrapolation is established. The same-q/same-wave sign change is the direct screening-dependence evidence.

The negative sign survives both isolated controls. Depth refinement reduces the field discrepancy from0.222% to0.142%; angular refinement changes the eigenvalue by1.10e−12. Compare signs across depth grids, not coordinate-dependent eigenvalue sizes. At the older475mT state's q=1.73901076, the independent integral gives475.86mT, arguing against a large field-conversion error. These observations are not certified error bounds. Far fields remain~.004Bc0; the negative mode's last-quarter gap/momentum amplitudes are below4.7e−8/3.7e−7 of their maxima. Localization does not replace a domain control.

## Failure, fix and verification

The first pilot solved equilibrium but its independent comparison failed: the inherited .3*bulk lower gap trial drives analytic Newton outside positive self-energies above depairing. The experiment now uses a .6*bulk bracket and verifies both residual signs. It reproduces the qualified depairing field within2.6e−11. No production reference, tolerance or physical equation changed.

A second bug lost the completed profile: Python evaluated the failing reference inside `dict.update` before storing equilibrium. Simply put, a failed comparison erased good evidence. Saving equilibrium **before** comparison fixes this while retaining unresolved status on failure. This is preferable to swallowing the failure or falsely declaring completion. The original failed protocol/cost are preserved. Its persistence regression fails before and passes after the fix; both focused tests pass. Completed waves pass gap/Ward/work-symmetry/eigen-residual checks. Final-commit native fixtures, full regressions and moment replay are tracked in the public PR.

## Cost, replay and next gate

Guarded science, including failure: **1627.61/1800s (27.13min)**; peak group **277.13MiB**, zero timed-child process swaps. Admission required120s normal pressure. Prior ledgers are unchanged; Brave/unrelated workloads were untouched. Existing Python/NumPy sufficed; generated inputs/results require~156KiB before the note/tests. The [receipt](spatial_bulk_limit_receipt.json) records exact commands, hashes, distinct failed/corrected protocols and verification costs. Raw outputs embed profiles and eigenvectors. Example:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python research/srf/spatial_bulk_limit.py --factor 4 --qs 1.68 --waves .3 .45 .65 --output /tmp/spatial-four.json
```

**Next:** resolve the matched spatial bulk critical mode with joint depth/angle and wave controls, then the clean-Nb reference. An independent finite-kappa reference or stronger asymptotic convergence remains needed. Do not expand the map or promote this limit test to physical/global acceptance.
