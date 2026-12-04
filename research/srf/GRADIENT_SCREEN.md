# Quadratic finite-scattering model: prerequisite rejected

**Decision, 4 December 2026:** do not build the proposed quadratic-gradient film solver. Its independent homogeneous material response has the wrong gap-relaxed curvature sign at a wave carried by the saved coating modes. The broader finite-scattering reduced-model question remains open. This is not a film threshold, physical discovery, or novelty claim.

## Question and shortest test

Can a leading small-wave expansion at the actual Gamma=6.190642638333088 reproduce the coating response at T/Tc=1.85/18? Keep the clean nonlocal Nb unchanged. The dirty-limit substitution was already rejected as matched: it changes the homogeneous field scale by2.537%. Before deriving a conserving spatial action, test its necessary homogeneous Fourier response independently.

The four saved states are 250nm at544.8/545.1mT and300nm at539.596211/544.8mT. Existing coating modes select kxi0=0.6488131429 and1 and characteristic normal RMS wave numbers0.230–0.251. These RMS values are not spectral bounds. The250nm upper state has no saved coating mode; no coverage is inferred. No extra film wave calculation is warranted after this prerequisite fails.

`gradient_screen.py` uses the independent analytic Born Fourier reference at existing profile-cell gaps/momenta. Signed waves at1/64 and1/128 determine constant, linear and quadratic coefficients; finite target waves are held out. The selected gap and current rows use the existing Gibbs-energy weights [1,-pi/(2sqrt(6)),-pi/(2sqrt(6))]. Full response matrix errors are below0.8%, but material dispersion errors reach6.9%; coefficient step changes are at most1.4e-5 of dispersion. A small full-matrix norm does not bound a near-zero eigenvalue.

## Decisive control

`gradient_curvature.py` independently solves the homogeneous gap at qxi0=1.60,1.65,1.70,1.75,1.80, then compares the exact response with the expansion at the two saved waves. The gap-relaxed material curvature is Hyy-Hyg Hgy/Hgg, requiring a symmetric material Hessian and positive gap block. It excludes Maxwell energy and film boundaries; neither its sign nor its error is a film stability verdict.

At qxi0=1.65,kxi0=1:

|Control|Independent curvature|Quadratic curvature|
|---|---:|---:|
|64x32 angles, frequency cutoff8192|−0.0008599934025|+0.0025013619053|
|96x64 angles, frequency cutoff16384|−0.0008600420760|+0.0025013153398|

The small-step change is7.15e-7, versus a0.00336136 discrepancy. Refinement changes either result by less than4.9e-8. These are observed sensitivities, not rigorous bounds. The mismatch is well resolved by these controls. Fourier reciprocity and Ward identity are separately regression tested. This evidence rejects using this truncated response to predict the near-zero material curvature in the sampled regime. It does not prove that every gradient action fails, or that a resummed/nonlocal approximation would fail.

## Failure and correction

The first curvature run completed q=1.60/1.65, then failed at1.70: a reused depairing helper tried a low gap outside the positive analytic Born self-energy branch. In plain terms, its search interval included an invalid trial, although the desired root exists. The screen now brackets its prescribed q range between0.6 and1 times the zero-current gap, checks the residual signs, and bisects. This is the smallest fix: production solvers and tolerances are unchanged; no fallback branch was added. A q=1.70 regression exercises the formerly failing case. All corrected roots satisfy the recorded gap residual. The incomplete original run retains its exact executed protocol and original hashes in `gradient_curvature_incomplete.json`; that old driver hash intentionally differs from the corrected source.

## Cost, verification and next decision

All four guarded attempts together used about21.53s wall time, including the failed attempt. Peak individual RSS was40.45MiB, sampled group41.55MiB, and process swaps were zero. Existing normal-pressure admission and one BLAS thread were used; no unrelated workload was changed. Exact per-run costs and commands are in [receipt](gradient_screen_receipt.json). Raw [profile screen](gradient_screen.json), [curvature](gradient_curvature.json) and [refined curvature](gradient_curvature_refined.json) embed protocols and source hashes. Storage is recorded by Git; inputs are existing public repository states.

Focused checks: five new experiment regressions plus independent Fourier Born Ward/reciprocity control, six tests passed; both drivers compile and diff whitespace check passes. The required full native/offline and moment-replay gate runs on the final public commit.

The fastest next defensible direction, if pursued, must retain finite-wave response rather than truncate it at quadratic order, and must supply a conserving action, stationary background and exact tangent with insulating boundaries. A homogeneous kernel alone does not determine nonlinear gradient or boundary terms. Do not automatically launch a rational fit, quartic solver or thickness map. First establish an independently testable derivation and a concrete advantage over the existing full solver. There is no supported time estimate to a novel publishable film result from this failed ansatz; the validated scientific goal remains open.
