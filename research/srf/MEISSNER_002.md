# Bare-Nb self-consistency reproduction attempt 002

30 November 2026. **Decision: continue with the linearized stability operator; do not begin a coating or thickness sweep.** The nonlinear half-space calculation is cheap enough for further laptop development. The full instability threshold is not yet reproduced.

## Actual result

At T/Tc=0.2 and kappa_GL=0.7 (kappa0=0.7310923628), a refined nonlinear screening solution at Qs=1.5 has:

- Surface gap: 0.7434340956 Delta(0); independently calibrated bulk gap: 0.9998767694 Delta(0).
- Screening field: **1.3793363632 Bc(0)**, or **1.4416139299 Bc(T)**.
- Maximum discrete gap/Maxwell residual: 2.04e-13. This is solver convergence for one discretized problem, not a physical error bound.

The coarse points Qs=1.2, 1.5, 1.8 produce fields 1.281897, 1.395141, 1.341032 Bc(0), respectively: a turnover is bracketed coarsely. These three points do not locate the maximum or establish the first instability.

## Consequential normalization check

The [reference paper](https://arxiv.org/html/2606.10420v3), Figure 2(a), plots Bsh/Bc(T). Its text/headline also estimates a field using Bc(T) approximately equal to Bc(0). These denominators must not be silently identified for a precise reproduction. Equilibrium weak-coupling thermodynamics here gives:

- Matsubara condensation-energy sum: Bc(T)/Bc(0) = 0.956800111398.
- Independent real-energy free-energy integral: Bc(T)/Bc(0) = 0.956800107564.

Thus the approximate 1.44 plotted field scale corresponds to about 1.378 Bc(0), not a precise 1.44 Bc(0) target. Our fixed-Qs screening point is consistent with that scale. This is not a digitized reference value, a validated maximum, or evidence of a new physical enhancement. For an illustrative Bc(0)=200 mT, our point is about 275.9 mT; the paper's approximate 290 mT headline is not an accuracy target for this controlled weak-coupling comparison. The remaining scientific question concerns the instability and a coupled stack.

The reference supplies a k=0 turning-point criterion and reports no earlier finite-k instability in its bare-Nb parameter range. We have not independently reproduced that finite-k check, and it cannot be assumed for a multilayer.

## Numerical controls and observed sensitivities

All rows below at Qs=1.5; length is in xi0. Positive Qs has negative signed field in the chosen orientation; the table reports magnitude.

| cells | length | mu/phi nodes | frequencies | surface field / Bc(0) | surface gap / Delta(0) |
|---|---|---|---|---|---|
| 32 | 8 | 8/8 | 32 | 1.3951408292 | 0.7686418888 |
| 64 | 8 | 8/8 | 32 | 1.3834993253 | 0.7498378051 |
| 96 | 12 | 8/8 | 32 | 1.3834991333 | 0.7498377223 |
| 64 | 8 | 8/8 | 64 | 1.3843398163 | 0.7513226383 |
| 64 | 8 | 16/16 | 64 | 1.3793363632 | 0.7434340956 |

Observed field changes: depth 32→64 at fixed other controls about -0.83%; length 8→12 at fixed h=0.125 about -0.000014%; frequencies 32→64 about +0.061%; joint angular refinement 8/8→16/16 at 64 frequencies about -0.36%. These observations isolate the listed controls except that both angular dimensions changed together. They do not provide certified bounds, fully converged reference accuracy, or 1% material accuracy. Finite-cutoff bulk subtraction makes the zero-field solution exact at each spatial cutoff but still requires cutoff controls at finite field. The three-point coarse scan and the refined fixed-Qs point use different discretizations and cannot be combined as a resolved peak search.

## Implementation, checks and failures

`meissner_pilot.f90` independently implements the published half-space equations using exact constant-cell Riccati propagation, midpoint profile values, a bulk-subtracted gap equation and finite-difference Maxwell equation. The unknowns include the surface gap, all interior gaps and momenta; the surface momentum and far-bulk values are fixed. Newton's method uses finite-difference Jacobians and system LAPACK. No stability matrix is included yet.

Focused checks cover uniform zero-field BCS bulk, nonlinear time reversal, independent reconstruction of Maxwell residuals, boundary values, and agreement between Matsubara and real-energy thermodynamic field normalization. All eight transport/Meissner tests passed, including preservation of an existing stale receipt. gfortran compilation includes runtime checks and warnings as errors in the tests. Python byte compilation passed. The first pilot build emitted an unused-variable warning; that variable was removed, and subsequent builds/tests were clean. All 12 science cases completed; no timeouts or solver failures were observed. No broad local historical suite was repeated; required repository CI runs after publication.

## Cost, budget and reproduction

Twelve nonlinear cases, three compilations included: **124.453832 s wall time**. Most expensive individual solve: 43.979 s; maximum numerical-process RSS **6864896 bytes (6.547 MiB)**; every receipt reports zero swaps. Small Jacobians dominate storage; retained source, profiles and receipts are under 128 KiB. No packages installed. Existing gfortran, Python stdlib and macOS Accelerate suffice; single-thread limits are set. Brave, Docker and unrelated processes were not controlled.

Conservatively charge **132 s** including focused native qualification (124.453832 s science stages plus test/build allowance). Retained allowance now **91.0361753772 s**, after the previous 70 s charge. This is not a budget reset. Any broader stability campaign needs a concrete cost/value assessment and authorization if it exceeds that allowance.

On macOS, once per result filename:

```
python3 research/srf/run_meissner_pilot.py --output /tmp/nb-screening-new.json
python3 research/srf/run_meissner_pilot.py --stage near-critical --output /tmp/nb-near-critical-new.json
python3 research/srf/run_meissner_pilot.py --stage refinement --output /tmp/nb-refinement-new.json
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -m unittest research/test_srf_meissner.py research/test_srf_transport.py -v
```

The runner preserves existing receipts and refuses overwriting them; use `--output` with a new destination. The committed reference receipts remain untouched. Timeouts terminate the launched process group. The stage cap is 150 s, each science case at most 70 s; an entire three-stage repetition would require its own remaining-budget check. Tests choose Accelerate on macOS and LAPACK/BLAS on Linux. No process is left running at this checkpoint.

## Shortest next step

Implement the linearized Riccati response once and reuse it for the coupled gap/current/Maxwell stability operator. First qualify k=0 against the branch turning point, then inspect finite k on the same bare-Nb states. Only then add an insulating interface and a single coating case. The direct finite-difference Newton method currently needs hundreds of residual evaluations per refined profile, suggesting a specific later acceleration: reuse analytic linearized transport instead of repeatedly recomputing numerical Jacobian columns. This is an inference about an optimization opportunity, not a measured speedup.

A complete stack/stability runtime remains unmeasured. The demonstrated nonlinear cost (seconds to tens of seconds, MiB memory) supports continuing; it does not bound the full perturbation search or justify an engineering completion date. Model and software implementation are now the principal unresolved tasks; laptop RAM is not an observed bottleneck in this pilot.
