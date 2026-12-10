**10 December update:** [the stronger approximation comparison](APPROXIMATION_COMPARISON.md) shows impurity-adjusted GL already captures almost all the low-T scattering contrast. The suppression curve alone does not establish the intended novel mechanism; follow the revised value gate before expanding a map.

Active execution now follows the [end-to-end inquiry plan](../INQUIRY_PLAN.md). This file records the existing low-temperature curve and its limited controls; it is not the complete temperature/mechanism or coating result.

# Low-temperature Nb scattering crossover: first microscopic curve

Question: at fixed intrinsic clean kappa0=0.73109236 and T/Tc=0.2, how does uniform nonmagnetic scattering change the ideal Meissner stability limit? This isolates the low-kappa, intermediate-mean-free-path regime left open in Table I of [Kubo, PRAB29 L111201, 17 November2026](https://journals.aps.org/prab/abstract/10.1103/2hv4-v8wf). It does not optimize a coating or predict an RF quench field.

Follow-up: [matched64-cell controls](MATCHED_WIDTH_CONTROLS.md) retain the uniform-fold suppression:32.964mT versus32.740mT at32cells, with both lower states positive at the matched kxi0=.125 probe. This is an observed spatial sensitivity, not continuum/global-Bsh qualification. The [GL control](SPATIAL_GL_PILOT.md) remains qualitatively recovered but quantitatively unconverged.

## Observed first curve

| ell/xi0 | ell (nm) | Sampled uniform-crossing Qs interval | Interpolated field fold (mT) | Relative to clean |
|---|---:|---:|---:|---:|
| Clean | Infinite | 1.525–1.530 | 275.38 | — |
| 10 | 418.9 | 1.540–1.546 | 270.68 | −1.71% |
| 3 | 125.7 | 1.596–1.603 | 261.28 | −5.12% |
| 1 | 41.9 | 1.780–1.820 | 242.88 | −11.80% |

These are the24-cell baseline estimates, not accepted global thresholds. Every lower state has positive uniform and all eight sampled finite-wave modes; every upper state has a negative uniform mode. No finite-wave preemption was observed in those sampled states. This supports suppression across the three selected scattering rates; it does not establish monotonicity at all rates or exclude a weak-disorder maximum between the clean limit and ell/xi0=10. The two decimal places aid reproducibility and do not assert0.01mT accuracy.

![Exploratory field-fold curve](nb_scattering_curve.png)

Raw records: `nb_scattering_{clean,ell10,ell3,ell1}.json` for broad pilots and `nb_scattering_crossing_{clean,ell10,ell3,ell1}.json` for the near-crossing wave checks. `nb_scattering_summary.json` hashes the input records and records the exact interpolation results. Completed controls and the cost/value decision follow below.

Narrowing the surface-momentum intervals changes the Hermite field estimates by0.0030,0.0058,0.0161 and0.0011mT in absolute value for clean,ell10,ell3,ell1 respectively (`nb_scattering_interpolation_audit.json`). These observed interpolation sensitivities are much smaller than the4.70–32.50mT sampled suppression. They are not upper error bounds and do not test angular, spatial, frequency or remote-boundary effects.

## Completed controls and decision

**Continue.** Joint controls use 32 cells over 10xi0 and 24x48 angles, versus the baseline 24 cells over 8xi0 and 16x32 angles. The refined estimates are 275.42976mT (clean), 270.63024mT (ell10), and 242.68977mT (ell1): changes of +0.0490, -0.0480 and -0.1865mT respectively. Matched refined suppression is **4.79952mT and 32.73999mT**. Three selected lower-state waves (1/256,.125,.5) remain positive in each joint control; upper uniform modes remain negative. The first-cell width improves only about7%, so this is a joint sensitivity test rather than full spatial convergence.

The ell1 frequency control increases the exact prefix from8 to16 and cutoff8192 to16384 (68 to76 compressed nodes). Its fold estimate changes by **+0.000245mT** and retains the sign pair and checked .125 wave. All these changes are observed sensitivities, not error bounds. The scattering signal survives; the critical wavelength is unresolved.

Twelve scientific runs completed in **167.67minutes**, with peak owned-process-group RSS **615.5MiB**, no process swaps and no guard abort. Existing dependencies sufficed; Brave and unrelated workloads were untouched. All scientific workers have finished. The original four-hour allowance, including inherited work, leaves16.07minutes unused; it was not reset. Representative two-state baseline wave checks took11–12minutes; joint controls took29–31minutes. See `nb_scattering_campaign_receipt.json` for commands, source/seed verification, timings and resource receipts. This supports focused one-dimensional work on the Mac, not a publication delivery estimate.

## Calculation and interpretation

`nb_scattering.py` configures the existing `born_cell.evaluate` -> conserving spatial Born solution/exact impurity tangent -> one-layer `cell_stack.Background` -> work-weighted uniform and finite-wave eigensystems. The production transport and stability equations are unchanged. The older bulk experiment CLIs hardcode coating parameters/older spectral paths; explicitly configuring Nb avoids mislabelling those experiments. A small experiment driver reuses qualified components instead of changing their behavior or constructing a second solver. Saved profiles are interpolated in physical depth and used only as initial guesses; every new background and response is recomputed and source-pinned.

Lengths and waves use clean xi0=41.89185973nm, Bc0=0.2T. Gamma=pi/(2 ell/xi0); the three rates are0.1570796,0.5235988,1.5707963. Neither intrinsic kappa nor penetration depth is manually rescaled: the Born transport generates impurity screening. The weak-coupling isotropic, specular, static model omits real Nb anisotropy, strong coupling, surface defects, heating and impurity gradients. A uniform-disorder result cannot prescribe a surface treatment; a graded layer can behave differently.

The baseline has24 nonuniform cells over8xi0,16 Gauss polar nodes and32 periodic azimuths, and68 compressed Matsubara nodes with8 exact leading terms and cutoff8192. At each requested surface momentum, the equilibrium residual must be below2e-8. Exact branch tangents give dB/dQs. Work-conjugacy, eigen-residual and finite-wave current-conservation checks must pass. Positive lower states receive eight wave probes, kxi0=1/256,1/8,1/4,1/2,1,2,4,8; a negative uniform upper state terminates the experiment.

Two endpoints with opposite uniform eigenvalue signs and opposite field slopes identify a sampled uniform crossing/field fold in surface momentum. `nb_scattering_summary.py` estimates its field with cubic Hermite interpolation of the computed fields and exact slopes. **The interpolated maximum is not a solved critical equilibrium, rigorous interval, error bar or global Bsh.** A post-fold negative state's lower field does not provide an upper field bound. Positive sampled waves cannot exclude a narrow unsampled minimum or another branch.

## Independent reference and boundary caveat

The published clean Figure2(a) uses Bsh(T)/Bc(T). Independent real-energy and Matsubara free energies give Bc(T)/Bc0=0.956800108 and0.956800111. A recorded visual digitization gives approximately1.4366Bc(T), about274.9mT, with an assigned read-off allowance of0.002Bc(T). See `nb_scattering_reference_audit.json` for primary PDF/render hashes and calibration. This is approximate figure agreement, not author-provided numerical data or a validation bound. The abstract's rounded~290mT is not an interchangeable exact target; that difference is not fully reconciled by the figure read-off. The paper's rounded kappa0=.732 also differs slightly from ours.

The remote finite-domain conditions differ: the background/uniform perturbation uses a far Q=0 ghost, whereas finite-wave perturbations use zero remote magnetic field. Their half-space limits should agree, but they need not coincide at depth8. At ell/xi0=1,Qs=1.78, the kxi0=1/256 eigenvalue is lower than uniform by1.45e-7. The removed far-boundary rank-one term has a6.06e-7 Rayleigh contribution on that mode, large enough to matter at this scale. This is a boundary-sensitivity diagnostic, not an error bound or evidence of a finite-wave mechanism. A longer domain is included in the focused joint control; a wavelength transition cannot be assigned from tiny endpoint offsets.

## Route to a publishable result

The first deliverable is the microscopic crossover, not another ideal multilayer optimum. [Lin–Gurevich](https://arxiv.org/html/1202.5513) assumes large kappa, [Kubo's diffusive calculation](https://arxiv.org/html/2006.12003v1) assumes the dirty regime, and [Pathirana–Gurevich](https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full) uses GL near Tc. None supplies a directly matched low-temperature finite-kappa intermediate-scattering reference. The targeted literature audit supports this candidate gap, not guaranteed novelty or journal acceptance.

A fresh 4 December search also checked [Redondo Herrero et al., September2026, arXiv:2609.06236v1](https://arxiv.org/html/2609.06236). SectionII discusses dropping the transport gradient in the extreme-type-II limit; SectionIII computes local impurity/gap/current solutions coupled through Maxwell, and SectionIV.3 identifies a maximum-current criterion. This is closely related recent work on impurity profiles, but it does not supply the full nonlocal finite-kappa eigenvalue crossover targeted here. Do not present a generic impurity/London comparison as new, or describe our different regime as a refutation of their restricted calculation. Its code citation currently promises a future GitHub release rather than linking a reproducible implementation.

A publishable version must resolve threshold fields and competing wave minima, compare with near-Tc GL extrapolation using independently derived impurity-dependent coefficients, and demonstrate the relevant clean/near-Tc/dirty limits with their scopes stated. Only add rates needed to characterize curvature or a critical-wave change; the first three rates cannot rule out a weak-disorder maximum at longer mean free paths. A numerical reference can be useful without an enhancement, but a monotonic pilot curve alone is not a substantial finished paper. The near-term compute decision depends on whether the measured signal survives focused controls, rather than on demanding a surprising sign.

The coefficient comparison now gives a sharper next question. Linearizing the conserving Born response near Tc gives chi=8/[7zeta(3)] sum[1/((2n+1)^2(2n+1+rho))], rho=Gamma/exp(EulerGamma), and kappa_GL=.7/chi. The resulting clean/ell10/ell3/ell1 values are0.700,0.759,0.897,1.285 (`nb_scattering_gl_coefficients.json`; coefficient corroboration: [Werner et al., PRB25 4510, Eqs2–4](https://ischuller.ucsd.edu/pdfs/Paper%20List/Paper%2024.pdf)). The last lies above the published near-Tc [GL wave bifurcation at1.1495](https://sethna.lassp.cornell.edu/pubPDF/SuperheatingGL.pdf). Thus **does GL extrapolation misidentify the first unstable wavelength near2K?** is a concrete discriminating test. Our sampled low-temperature waves do not yet answer it: refine the competing threshold near ell1 and check the matched finite-Gamma near-Tc limit before claiming a shift. These GL coefficients are a comparator, not an extra renormalization applied to the microscopic solver.

## Replay

Use the repository research Python environment with single BLAS threads. On this Mac run through the existing owned-process/normal-pressure guard, one experiment at a time. Each raw JSON embeds the exact command, driver, source hashes, seed hash, settings, backgrounds and spectra. No external DFT inputs or proprietary material data are needed. The copyrighted reference PDF is not redistributed.

For example, the ell/xi0=1 near-crossing replay is:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python research/srf/nb_scattering.py --ell 1 --qs 1.78 1.82 \
  --waves .00390625 .125 .25 .5 1 2 4 8 \
  --seed research/srf/nb_scattering_ell1.json --output /tmp/nb-ell1-replay.json
```

The driver refuses to overwrite existing outputs. This direct command has no host resource guard; use the established guard for an unattended laptop run. Summary/figure replay is a cheap analysis of already-computed records, not a fresh scientific campaign.
