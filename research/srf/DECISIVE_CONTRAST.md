# Decisive contrast: does the microscopic stack change a design prediction?

> Follow-up completed: [matched nonlinear screening and stop/revise decision](NONLINEAR_SCREENING.md). This note preserves the preceding London comparison.

## Frozen question and spending decision

At 1.85 K and Gamma=6.190642638333088, does a 300 or 350 nm coating retain the 539.596211 mT state that a bulk-calibrated London model rejects? Reuse the 250 nm candidate, its completed sampled waves and bulk controls. This is a targeted falsification of the baseline, not a new map or a publication claim.

The first allocation is at most 14,400 seconds of new scientific computation. Individual guarded runs remain below one hour; one worker and one BLAS thread, normal-pressure admission and the existing memory guard. All failed/aborted attempts count. Do not spend the cap merely because it exists. No unrelated workloads are changed.

## Why this comparison comes first

Kubo 2021 Eqs.21-23 give the London coating-current gain and substrate field attenuation. Use the shared zero-current Born stiffness for penetration depths and the existing numerical bulk candidates as caps. This replaces the paper's fully diffusive bulk constants, so it is an explicitly bulk-calibrated baseline rather than a reproduction of its microscopic calculation. The 475-480 mT coating interval is selected-mode evidence, not a global bound or an uncertainty bar.

At 250 nm the baseline predicts 541.12-546.82 mT, overlapping the observed selected crossing at 544.8-545.1 mT. Its preferred thickness is 241.5-243.3 nm, with maximum 547.26-551.59 mT. Thus the headline enhancement is already approximately explained without solving the coupled nonlocal stack.

At 300 nm the prediction is 514.59-520.01 mT; at 350 nm it is 498.96-504.21 mT, coating-limited. These are the discriminating points at fixed 539.596211 mT. Compute fresh equilibria and the existing uniform/endpoints/finite-wave band. Negative witnesses can reject sampled survival cheaply; positive samples cannot prove global stability.

A homogeneous clean-BCS substrate replacement was considered and rejected before implementation: it also loses the already-known low-kappa bulk Nb limit, confounding a new multilayer effect with established bulk physics. The London contrast likewise does not isolate nonlocality: nonlinear screening, coating finite-kappa effects and coupling can contribute. Any observed difference needs mechanism attribution before claiming a new nonlocal effect.

## Branching decision

- If the baseline predicts both failure mechanism and sampled survival pattern, stop threshold polishing as the primary campaign. The present enhancement is not sufficient novelty.
- If either thicker film survives the sampled band, test the weakest relevant sectors under joint depth/angular refinement, then compare nonlinear local screening/current profiles to identify the cause. Existing published work already explains generic nonlinear shifts of optimum thickness; such a shift alone is insufficient novelty.
- If a genuine new instability or robust changed ranking appears, concentrate subsequent precision and physical validation on that conclusion. Do not broaden the map first.
- Nonconvergence is missing data, not physical instability. A failed numerical gate is not automatically a useful scientific negative result.

## Provenance and failures

`london_comparison.py` implements the published formula and homogeneous stiffness; its JSON pins inputs and protocols. The existing `exploratory_map.py` receives explicit thicknesses, a qualified seed and a fresh output path, preserving its previous defaults and equations.

A launch-order error started the first 300 nm attempt before the 120-second observation was complete. Only its owned process group was stopped after 13.288896 seconds; partial output is preserved as `contrast_d300_admission_interrupted.json`. No equilibrium or scientific sign is inferred from it. The admitted retry starts only after the observation records at least 120 seconds.

Sources: https://arxiv.org/html/2006.12003v1 (Eqs.21-23 and nonlinear-screening discussion); https://journals.aps.org/prab/abstract/10.1103/2hv4-v8wf (clean low-kappa substrate and proposed multilayer extension).

## Executed result and recommendation

**Revise the thesis; stop threshold polishing and map expansion.** The 250 nm selected crossing is approximately predicted by bulk-calibrated London screening. The 300 nm point exposes a real *sampled* disagreement with that approximation, but no demonstrated peak-field gain or novel nonlocal mechanism follows.

|Case|London prediction, mT|Microscopic observation|
|---|---:|---|
|250 nm, reused|541.12-546.82|Selected crossing 544.8-545.1 mT, Nb sector|
|300 nm, fresh|514.59-520.01|At 539.596211 mT, uniform, both endpoints and all 16 sampled waves positive|
|300 nm, fresh higher field|Same predicted limit|At 560 mT, coating kxi=1 eigenvalue -0.01463601424; uniform/endpoints positive|

The smallest tested 300 nm coating eigenvalue at 539.596 mT is +0.002520853887 at kxi=1. No continuous-wave or joint-resolution certification is claimed. At 560 mT the negative witness stops the run: later requested waves were not evaluated. Neither observation proves global stability, the maximum field or the optimum thickness. In particular, these data do not establish that 300 nm beats 250 nm in peak field. The 350 nm point was replaced, before the higher-field outcome, by the more informative 560 mT performance test. No further bisection was run.

**Mechanism check.** An independent homogeneous Born current evaluated at the saved coating gap/momentum agrees with the spatial current to 0.183% and 0.257% in weighted relative L2 at the two fields. Actual surface coating currents are only 60.8% and 54.3% of their zero-flow linear estimates. The analogous Nb current differences are 12.4% and 13.4%. These are descriptive profile comparisons, not error bounds or a self-consistent nonlinear-local equilibrium/stability calculation. The local gap residual is nonzero. Thus the London discrepancy cannot be assigned to substrate nonlocality: large nonlinear screening is a plausible contributor, and its generic effect on preferred thickness is already prior art (Kubo 2021 discussion following Eqs.21-23; finite-kappa coupled GL prior art: https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full).

**Next decisive work, if pursued:** compare against a self-consistent nonlinear screening approximation that retains the matching finite-scattering coating current and respects the clean-Nb bulk reference. A homogeneous clean-Nb depairing replacement is not a fair isolation because it changes the known low-kappa bulk physics. Require a changed design ranking, a missed instability or a consequential performance difference beyond the known nonlinear effect before investing in precision. Do not claim an independent novelty result from a London mismatch. We have not demonstrated that this more demanding comparator can be implemented at negligible cost; the saved-current analysis is evidence for a simplification to test, not a validated substitute. There is no supported schedule to a publishable result yet.

![Comparative design gate](decisive_contrast.png)

## Software, cost and verification

The existing experiment, rather than a second physical solver, now accepts explicit thickness, field, seed and layer/wave probes. It still freshly equilibrates and uses the same Born/Maxwell/stability equations. Qualified single-case saved backgrounds can initialize a new run; stale/unqualified/ambiguous seeds are rejected. Defaults retain the old numerical workflow.

A metadata bug appeared with the new field option: `reused_baseline.field_tesla` inherited the requested field, incorrectly relabelling the historical 539.596 mT baseline as 560 mT. In plain terms, the new target was copied onto an old reference. The fix reads the immutable baseline's actual field instead. A regression tests both values using the old saved baseline and a 560 mT target. This is preferable to rerunning science or discarding the useful baseline: computed fields, profiles and modes were unaffected. The new 560 mT JSON explicitly records the correction and original output hash; reversing only that documented label correction reconstructs the original output exactly. The embedded executed protocol remains unchanged.

Guarded computation: **2338.41 seconds (38.97 minutes)** against the separate 14,400-second allocation, peak **652.47 MiB**. Both completed timed children report zero swaps; interrupted child CPU/swap totals are unknown. Prior campaign budgets remain unchanged. The subsecond profile analysis initially emitted macOS BLAS floating-status warnings; equivalent explicit contractions reproduced the values with warnings treated as errors and matched an independent flux-difference current reconstruction. No production equation changed.

Focused formula/material tests, qualified-seed/probe/old-baseline tests and existing cell-stack regressions pass; module compilation and whitespace checks pass. The final-commit native/full regression and moment-replay gate is tracked in the public PR. Exact checks, resource receipts, source/input hashes, failed admission attempt and figure protocol are in [the receipt](decisive_contrast_receipt.json). Raw outputs embed executed protocols, profiles and eigenvectors. No scientific study remains running. The original validated goal and a substantial novel scientific answer remain open.

