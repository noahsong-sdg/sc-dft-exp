# What does the nonlocal calculation add?

**Decision, 10 December 2026: revise the publication thesis.** The large-kappa local approximation misses most of the observed scattering suppression, but a stronger, impurity-adjusted GL extrapolation already captures almost all of it. The existing low-temperature suppression curve alone does not establish a substantial new mechanism. This comparison is complete as a feasibility test; global stability, continuum qualification, the temperature/mechanism inquiry and original coating goal remain unfinished.

## Matched result

Fixed T/Tc=.2, Bc0=200mT, clean xi0 units and nonmagnetic Gamma=0 or pi/2 (ell/xi0=1). Nonlocal intrinsic kappa0=.73109236. No fitted calibration or extra impurity rescaling is applied to that solver.

| Treatment | Clean field (mT) | ell/xi0=1 field (mT) | Suppression (mT) |
|---|---:|---:|---:|
| Existing nonlocal 64-cell uniform-fold estimates | 275.093 | 242.129 | 32.964 |
| Homogeneous large-kappa Born threshold | 159.037 | 158.121 | 0.916 |
| Impurity-adjusted GL uniform fold, extrapolated to low T | 265.777 | 232.370 | 33.407 |

The local comparison solves the homogeneous self-consistent gap/Born equations, searches the first sampled current maximum and uses [Lin–Gurevich Eqs34–35](https://arxiv.org/html/1202.5513). An independent Maxwell current integral checks the field. This established large-kappa approximation is being **extrapolated** to the Nb regime; its failure here does not refute its published validity range. The known clean finite-kappa enhancement already explains much of the absolute offset.

The stronger comparator uses the independent GL free-energy solver, kappa_GL=.700000/1.284991 from the previously derived Born gradient coefficients, and the actual microscopic Bc(T). GL is a near-Tc theory: this is an explicitly defined low-T extrapolation, not an independently valid low-T benchmark. Its absolute fields undershoot the nonlocal estimates by9.315/9.759mT, but its scattering contrast differs by only **0.443mT**. That small contrast discrepancy does not support a new mechanism claim. Existing GL finite-wave splitting at the scattered kappa is about20ppm; resolving that tiny split cannot rescue the impact thesis.

## Evidence and sensitivity

- Nonlocal clean/scattered values are reused from `nb_matched_width_comparison.json`; no expensive equilibrium or wave check was repeated. The32->64-cell contrast shift is+.223621mT. Latest angular and wave controls retain their existing scopes.
- GL192->384 cells changes the contrast by-.000947mT and individual fields by-.00626/-.00532mT. Only uniform GL folds were newly computed; these are not continuous-wave global minima.
- Increasing local exact Matsubara prefix8->16, cutoff8192->16384 and Maxwell integration order24->48 changes the two low-T fields by-.000475/-.000412mT. All12 refined local cases at T/Tc=.2,.6,.9 and Gamma=0,pi/20,pi/6,pi/2 complete. These additional temperatures are **local references only**, not new nonlocal results.
- Maximum refined local field-identity versus Maxwell discrepancy is1.07e-8mT. The new tests check the clean near-Tc large-kappa GL limit and agreement with the existing dirty-bracket implementation.

These are observed sensitivities and implementation/limit controls, **not justified continuum error bounds**. The0.443mT GL contrast mismatch is only about twice the observed nonlocal contrast grid shift. Unsearched waves, domains, model assumptions and the unresolved clean published figure/abstract discrepancy preclude a physical discovery or1% accuracy claim.

## Focused numerical fix

The broader local run initially failed at T/Tc=.6, Gamma=pi/20. The analytic self-energy solve subtracted frequencies around34426 while demanding an absolute residual below2.4e-12. Its stalled3.2e-12 residual was below one floating-point step there (7.3e-12). In simple terms, it was asking the computer to resolve digits it could not represent. The fix adds four spacings of the positive frequency self-energy to that equation's stopping tolerance; the gap equation retains its original tolerance. This addresses the demonstrated cancellation without changing the physical equations, introducing a fallback, loosening all frequencies or increasing iteration limits. A regression reproduces the failing high-frequency case. The flat current maximum also makes its optimizer interval narrower than meaningful momentum accuracy; output now calls it a search interval, not a certified root bracket. Field comparisons carry the decision.

## Next decisive work

Do not spend the allocation on finer low-T Qs scans or a mechanism map yet. First qualify the clean-reference normalization and decisive finite-kappa fields. Then compute a matched clean/ell1 nonlocal pair at T/Tc=.6, including competing waves and independently reconverged backgrounds. Compare absolute fields and the scattering contrast against the same impurity-adjusted GL comparator. Continue to a small temperature study only if that reveals a consequential resolved deviation or mechanism difference. If it merely reproduces GL with a largely common temperature correction, narrow the deliverable to a missing-regime numerical benchmark and explicitly reassess whether that meets the project's impact bar. No publishability promise follows from an unsolved temperature point.

Raw inputs/hashes and computed differences: `inquiry_approximation_comparison.json`. Local results: `inquiry_local_born{,_controls,_controls_retry}.json`; the failed partial remains marked unresolved. GL results and exact embedded replay protocol: `inquiry_gl_comparison.json`. Public references: [Kubo2026 Table I](https://arxiv.org/html/2606.10420v3), [Lin–Gurevich2012](https://arxiv.org/html/1202.5513), and the coefficient sources in `nb_scattering_gl_coefficients.json`. The targeted audit supports a missing-regime candidate, not guaranteed novelty.

All four scientific attempts, including the failure, total52.77seconds of guarded numerical wall time, with sampled group RSS at most30.63MiB and individual peak RSS47.98MiB. Two-minute normal-pressure admissions are separate. Existing environment/setup sufficed; no dependency, native solver change or heavyweight sweep. Guard SHA remains unchanged after its archival relocation. Final required168 active SRF regressions (including native fixtures) and moment replay passed and are recorded in `inquiry_comparison_verification.json`; the allocation includes their guarded cost. Brave and unrelated workloads were untouched. New replay:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python research/srf/local_born_comparison.py \
  --ratios .2 .6 .9 --gammas 0 .15707963267948966 .5235987755982988 1.5707963267948966 \
  --first 16 --cutoff 16384 --integral-order 48 --output /tmp/local-born-replay.json
```

This direct replay has no host guard; unattended Mac runs require the existing normal-pressure/owned-group guard. The initial full verification failure and corrected flat-maximum comparison tolerance are preserved in the verification records; the final suite passes. New files total approximately160KiB, with no external dataset or dependency setup. Output paths must be fresh. No worker is promised after this campaign returns.
