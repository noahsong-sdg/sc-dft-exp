# Intermediate-temperature decision test

**Decision, 10 December 2026: do not expand to a broad map.** One matched microscopic clean/ell=xi0 comparison at T/Tc=0.6 tests whether the earlier scattering contrast hides a consequential departure from impurity-adjusted GL. This is a feasibility decision, not a globally qualified superheating-field calculation or a publication claim.

## Fixed conventions and acceptance

Both microscopic cases use intrinsic kappa0=0.73109236, Bc0=200mT, clean xi0=41.89186nm, 32 graded cells over 10xi0, 24 Gauss polar by 48 periodic azimuthal angles and the full 68-node Matsubara rule (prefix8/cutoff8192). Nonmagnetic Born Gamma=0 or pi/2 changes transport and its conserving variational tangent; there is no additional fitted impurity rescaling. Backgrounds must independently reconverge below2e-8. Uniform stability is the fixed-field energy Hessian, distinct from the fixed-surface-momentum background solve.

The prospective campaign cap is90min numerical wall time, one worker and BLAS thread, with unchanged host guard and normal-pressure admission. Existing GL/local references are reused. A broad temperature/scattering map requires a consequential field or mechanism discrepancy; a new temperature point, passing implementation checks or tiny unresolved mode split is insufficient.

## GL length and field convention

The comparator retains independently derived near-Tc kappa_GL=0.700000/1.284991, but uses actual microscopic Bc(T), as in the earlier field comparison. Extending the separate near-Tc length formula away from Tc would assign inconsistent physical wavelengths to that field normalization. Instead the field-unit identity fixes

`xi_GL * lambda_GL = pi*kappa0 / (sqrt(12) * [Bc(T)/Bc0])`,

with `lambda_GL/xi_GL=kappa_GL`; all lengths are in clean xi0. At T/Tc=.6, Bc(T)/Bc0=.6058786913 gives lambda_GL=.87522946/1.18583148. The scattered GL minimum k*lambda_GL≈.5 therefore corresponds to k*xi0≈.42164507. This explicitly defined extrapolation is not a claim that near-Tc GL is physically valid at this temperature.

## Limitations that remain load bearing

Uniform fold fields are cubic Hermite estimates using converged endpoint fields and exact field tangents. Endpoint fields do not bound the fold. Only sign changes at qualified backgrounds establish sampled instability witnesses; comparing positive eigenvalue magnitudes across sectors does not establish crossing order. Selected finite waves do not certify a continuous-k global minimum. Spatial, angular and domain sensitivities from T/Tc=.2 cannot be promoted to error bounds at .6. The original coating question and continuum/global stability qualification remain unfinished.

Clean-reference convention check: [Kubo2026](https://arxiv.org/html/2606.10420v3) explicitly approximates Bc(.2Tc) by Bc0 in the rough290mT conversion; normalized fields and consistently computed Bc(T) are the appropriate comparison. This arithmetic check does not independently validate our finite-kappa solver against the published calculation.

## Qualified uniform brackets and scattered wave result

| Treatment | Clean uniform-fold estimate (mT) | ell=xi0 estimate (mT) | Contrast (mT) |
|---|---:|---:|---:|
| Microscopic, 32 cells |171.475871|150.347685|21.128187|
| GL384 extrapolation, same Bc(T) |168.299403|147.144888|21.154514|

The absolute microscopic corrections are+3.176469/+3.202797mT; the contrast discrepancy is only-0.026328mT. That small difference is not a resolved physical effect. The .2Tc matched32-cell contrast was32.739986mT (GL33.407087mT); the .2Tc32->64-cell shift was+0.223621mT, an observed sensitivity at another temperature, not a .6Tc bound. Hermite estimates use Qs1.15/1.2 (clean) and1.389/1.5 (scattered), with opposite signed uniform eigenvalues and field tangents. All endpoint backgrounds independently converge below3.14e-9. No exact stationary state at the interpolated maximum was computed.

The near-fold wave test reconverged the scattered background at Qs1.389, then probed kxi0=.125,.25,.42164507,.75 with the full Born tangent. Its input is the qualified scattered pilot, reused as a guess only. The clean wave control reuses the qualified Qs1.15 background and independently checks its residual/uniform spectrum before interpreting finite waves. The clean replay completes at Qs1.15, B=171.303084mT: uniform lambda=+2.470224e-3 and four finite eigenvalues+2.894096e-3,+4.104376e-3,+6.715709e-3,+1.236915e-2. Its background residual and uniform eigenvalue reproduce exactly; maximum Ward defect3.34e-15. This control is below the estimated clean fold and does not qualify the remaining interval.

At the qualified scattered Qs1.389 state, B=150.346912mT, uniform lambda=+1.1605734e-4. Finite-wave eigenvalues are+1.1805841e-4,+1.5454166e-4,+3.8718031e-4,+1.7537018e-3 in the wave order above. All are positive. Maximum Ward defect is7.60e-14; background residual3.14e-9, maximum Born residual4.82e-12. This is no sampled finite-wave preemption at this state, not proof that the uniform mode crosses first over all wavelengths or the remaining interval.

The original scattered1.35/1.5 bracket gave150.343578mT; adding the newly solved positive near-fold point changes the Hermite estimate by+0.004107mT. Indeed its150.346912mT field exceeds the earlier interpolated maximum, directly demonstrating why such interpolated maxima are estimates, not bounds. This observed interpolation sensitivity supplies no spatial/domain/continuous-wave bound.

The provisional signal is predominantly a common correction to GL. These data do not establish a substantial new impurity mechanism or a novel publishable result. The missing finite-kappa microscopic benchmark remains a possible narrower contribution, conditional on independent physical validation and a prior-art/usefulness case; it does not meet the original impact goal merely because its parameter point was previously absent. A larger map is not the next authorized default.

## Decision, cost and reproducibility

**Stop the broad mechanism-map expansion; retain a conditional narrower benchmark.** At .2Tc and .6Tc, the strongest comparator captures the scattering contrast closely. Neither the large local-versus-nonlocal difference nor positive sampled modes establishes a new impurity mechanism. The new test supplies no compelling substantial effect to justify a larger map or manuscript now. The finite-kappa missing-regime benchmark may still be useful, but its novelty and practical value must be established independently rather than inferred from a missing table entry.

What could overturn this decision: a demonstrated application-relevant discrepancy or a robust mode preemption with a meaningful field shift. The cheapest next decision is therefore to identify a concrete observable/use case that requires accuracy beyond this GL extrapolation and check its prior art before authorizing more numerics. If the narrower benchmark itself is worth publishing, the first numerical qualification would be a64-cell scattered near-fold background and its most relevant wave, not a full map. A tentative1–3h cost is extrapolated from existing64-cell jobs, with substantial runtime uncertainty; it is not an estimate for reaching the original validated coating goal. There is no evidence-backed total-cost estimate for that still-open goal.

All five scientific commands PASS the unchanged guard:4571.60s=76.19min numerical wall time, peak individual112.67MiB and sampled group114.20MiB. The initial20–40min forecast was too optimistic; the campaign stayed under its90min prospective cap. Admissions, source/convention analysis, documentation, lightweight mocked driver tests and external CI are separate. Existing environment/setup sufficed; no new dependency, input dataset or production code change. Brave and unrelated workloads were untouched. No solver remains running.

[Machine-readable comparison](inquiry_t06_comparison.json) contains raw-input and receipt hashes, exact embedded aggregation protocol, bracket provenance, eigensystem/closure checks and limitations. Clean raw inputs are `inquiry_t06_clean_{pilot,lower,waves}.json`; scattered inputs are `inquiry_t06_ell1_{pilot,nearfold}.json`. Driver outputs embed the scientific source and frequency-rule hashes; the clean replay embeds its exact protocol. Execute the existing driver command recorded in each raw file with a fresh output path and the existing host guard; replaying just the aggregation is not reproducing the numerical transport. All outputs are original model calculations; no restricted input was added.

Focused checks: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -m unittest research.test_srf_nb_scattering -v` passes9 tests (0.039s). The aggregation checks every new source hash, qualified background residual, uniform replay, signed work-conjugate spectrum, eigensystem residual, symmetry and finite-wave Ward defect, and reproduces the field arithmetic. Two analysis-only audit failures are recorded in the aggregate: historical GL metadata predates exact Born reuse, and the two existing output schemas nest their eigenvalue record differently. Both were corrected explicitly without changing numerical data or production code. Full physical-source tests/native fixtures/moment replay already passed at the unchanged source commit; final publication CI is checked separately.
