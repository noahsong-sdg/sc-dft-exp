# Bare-Nb isolated refinement 013 — partial controls

## Decision

Continue targeted reference qualification; do not start thickness optimization or claim a certified enhancement. At the old lower endpoint, both isolated refinements preserve the three sampled positive determinant signs. Spatial field sensitivity exceeds angular sensitivity in these tests. The refined crossing itself remains unbracketed because the upper-state solve timed out. The original validated goal remains unfinished.

## Observations

Same T/Tc=.2, kappa0=.7310923628, length8 xi0, grading2,64 Matsubara terms and Qs1.5125 throughout. Baseline checkpoint011:64cells,16×16angles, field1.375911761646 Bc(0)=1.438034706276 Bc(T). Each new nonlinear profile was self-consistently re-solved using interpolation only as the initial guess. All other physical/model settings are shared.

| Control | Cells | Angles | Field/Bc(0) | Field/Bc(T) | Field shift vs baseline | Signs kxi0=0,.125,.5 |
|---|---:|---|---:|---:|---:|---|
| spatial | 96 | 16×16 | 1.375394065275 | 1.437493635714 | -0.037626% | +,+,+ |
| angular | 64 | 24×24 | 1.375907017929 | 1.438029748378 | -0.000345% | +,+,+ |

Final nonlinear max residuals: spatial6.36e-13, angular2.36e-13. Raw profiles, state vectors, nonlinear histories, source/seed hashes, mode signatures and costs are retained in nb_refinement_013.json. There was no successful upper-endpoint solve or new crossing bracket. The last receipt state is complete even though the runner exits nonzero on timeout.

These shifts are observed differences, not justified threshold error bounds. Positive determinant parity at isolated field/wave samples does not prove positive definiteness, exclude missed/even crossings, or establish a globally minimizing wave. Checkpoint012's matched zero-field baseline signs apply to its original discretization; new zero-field baselines were not recomputed here. Raw positive signs on the refined operators therefore support consistency but do not independently qualify their mode orientation or entire spectrum. The two refinements are separate, not a joint finest-grid calculation. Bc(T)/Bc(0)=.956800107564 is inherited from checkpoint011; the reference plot has not been newly digitized or assigned an accuracy tolerance.

## Execution path and choice

nb_refinement_013.py loads the hashed checkpoint011 lower state, constructs each HalfSpace mesh/Transport quadrature, interpolates a Newton seed, calls HalfSpace.solve and then HalfSpace.stability → native response → LAPACK signature. After both lower-state controls it attempts the old upper endpoint. This ordering prioritizes learning both sensitivities over spending the budget narrowing only one root. Existing qualified kernels are unchanged; no bug fix or new proof machinery was needed. Output overwrite is rejected before seed/native work; the regression includes stale output with missing seed files. Successful states and each mode are saved incrementally. The first upper solve timed out without returning a converged state; no upper result is inferred.

## Reproduction, costs and checks

From repository root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_refinement_013.py`. Existing Python/NumPy and gfortran/BLAS setup; temporary native compilation is included. To replay, deliberately relocate the tracked output receipt first; default refuses overwrite. All inputs are project-generated states with unchanged rights/privacy scope.

Science283.44481125s, external wall283.60s, peak RSS193,052,672bytes (~184.11MiB), zero swaps. The280-second soft alarm was delivered3.445s late while a native call was active; the entire overrun is charged. With16s development/check allowance and upward rounding, charge300/300s. Prior7s and5s remain separate; cumulative native charge46092.9638246228s. One scientific job at a time, no scientific process running; Brave, Docker and unrelated workloads untouched. No installation or large download; receipt storage is modest.

Local focused check: `python -m unittest research.test_srf_matched_grid -v` with single-thread BLAS:1test passed in2.393s,19runner subcases. Python byte compilation, source/seed hash verification and git diff --check passed. Required full public CI is recorded after completion below. No separate typecheck target.

## Cheapest next decisive test

The retained refined lower states avoid repeating these nonlinear solves. First finish the refined upper zero-wave endpoint at Qs1.51875 for each resolution, checking whether the inherited crossing bracket survives. If not, locate the shifted crossing before interpreting wave ordering. Then test the small-k neighborhood with matched zero-field baselines on whichever refinement moves the threshold most. A refined signature now costs~18–19s, more than twice checkpoint012's~8s; nonlinear solves add several such evaluations. These observations make a several-minute targeted next pilot plausible, but do not tightly bound full validated-goal cost. No stack calculation was repeated and its earlier ~11.60% selected-point separation remains provisional.

Final source verification: [CI46545741192](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46545741192) passed at af1a993: 1194 tests in 305.946s. Required native compiler checks and committed moment replay passed. No physical convergence conclusion follows from code regressions.
