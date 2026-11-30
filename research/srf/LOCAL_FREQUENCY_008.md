# Local crossing and frequency sensitivity — checkpoint 008

**Decision: continue numerical qualification on the finer grid; the approximately 12% ideal-model separation remains promising, but is not validated.** The missing mode was completed, a finer-grid local crossing was bracketed, and doubling the frequency cutoff changed an endpoint's stability sign. This is consequential progress: the previous narrow bracket cannot be used as an error estimate.

## Verified results

All stack fields use Bc,Nb(0). Stack depth is 36/72 film/substrate cells, symmetric film grading 3 and substrate grading 3, angular quadrature 24×24. Thickness, temperature, weak-coupling clean material conventions and ideal insulating interface are unchanged. The bulk coating control uses 64 cells, grading 6 and its native field multiplied by 2.7.

| Calculation | Qs interval or point | Field interval or point | Observed mode evidence |
|---|---|---|---|
| Finish retained 32-frequency mode | 7.5375 | 2.821755209 | k=3 coating/substrate signs both positive; completes checkpoint 007's five-wave set |
| 32-frequency local stack crossing | 7.55625–7.5609375 | 2.826382466–2.827527180 | lower positive at k=2.25,2.5,2.75,3; upper coating negative at 2.5/2.75, positive at 2.25/3; all tested substrate signs positive |
| 64-frequency stack at old lower endpoint | 7.55625 | 2.828898081 | k=2.5 coating negative, substrate positive |
| 64-frequency stack at old upper endpoint | 7.5609375 | 2.830044727 | k=2.5 coating negative, substrate positive |
| 64-frequency lower stack state | 7.5375 | 2.824263545 | coating-only k=2.5 positive in completed retry; substrate not checked here |

Thus **the sampled k=2.5 coating-mode crossing at 64 frequencies is bracketed by Qs 7.5375–7.55625, fields 2.824263545–2.828898081**. This is a bracket for that mode on that grid, not the full stack's first-instability threshold. The lower substrate sign at 64 frequencies is unmeasured, and other wave numbers/polarizations may cross earlier. The 32-frequency bracket concerns the earliest sign change among four sampled local waves; it is not a continuous-wave minimization.

At identical Qs, doubling Matsubara terms shifts the stack field by about +0.089%, but changes the k=2.5 sign at the old lower endpoint. This directly disproves using the small field shift or the narrow root bracket as a threshold-accuracy bound. The frequency change moves the critical momentum downward; field changes need not have the same sign as momentum changes.

The previous 24×24, 32-frequency crossed bulk-coating point was 2.527644412. The 32-frequency stack local bracket is about 11.82–11.86% above that point. The 64-frequency coating-mode bracket remains about 11.73–11.92% above it, **but that latter comparison mixes frequency cutoffs**. These are comparisons with a selected crossed bulk point, not enhancement confidence intervals or rigorous lower bounds. The requested 64-frequency bulk solve did not complete. There is no matched higher-cutoff bulk/stack threshold comparison in these receipts. The coarse apparent separation has not been visibly consumed, but its error budget remains incomplete.

## Why these controls, and what changed

The path is retained converged coupled profile → targeted continuation using the nearest cached state → self-consistent gap/Maxwell solution → existing linearized mode blocks → LAPACK determinant. Only experimental runners and receipt checks were added. No solver-kernel bug, physical-default change, new abstraction or model extension was introduced.

The initial missing mode reused the saved state and required no nonlinear solve. The local search tested four neighboring waves at a higher state and then three bisections; this avoids another thickness or branch sweep. Matsubara count was then doubled while holding depth, angles, state coordinates and physical assumptions fixed. A targeted lower state was necessary after the old lower endpoint became negative.

The full finite-k operator evaluates both coating and substrate blocks. Once the missing information was specifically the coating sign, the final attempts evaluated only `model.film.stability` at k times xi_ratio on the saved coupled background. This is exactly the coating block used by `Stack.matrices` in the documented 2D finite-k, ideal-insulator sector. It does not decouple the nonlinear background or authorize a claim about the uncomputed substrate block. Avoiding the larger substrate response was the cheapest coherent calculation of that sign; changing the background, grid or angular order would not answer the same question.

Signed determinant comparisons can miss an even number of crossings and do not count negative eigenvalues. No global instability exclusion, 1% accuracy, arbitrary-polarization result, strong-coupling/scattering qualification or real RF-performance claim follows. Earlier near-Tc reference agreement remains useful component evidence, not independent low-temperature material validation. The original validated scientific goal is unfinished.

## Failures, costs and resource accounting

Every failure is retained:

- The 180-second frequency stage surfaced its timeout after 183.735 s during native work. It retained both completed stack states and signs; no bulk state was completed.
- The 75-second lower-state stage surfaced its timeout after 81.305 s. The nonlinear state converged to residual 4.36e-9 and was saved; its full two-block mode sign was not retained.
- The first coating-only attempt reached its 8-second limit after 8.145 s. No sign is assigned to that attempt.
- The separately authorized-budget retry used a 12-second stage limit and finished in 7.955 s, retaining the positive coating sign. This timing shows that the preceding timeout was marginal; it does not retrospectively supply its missing output.

Python signal deadlines are soft across native calls. Every actual overrun is charged. The chosen stage margins kept the combined native work inside the explicitly authorized allowances. No scientific process remains running. One job at a time, single-threaded BLAS settings, no paid compute or app changes; Brave, Docker and unrelated workloads were untouched.

New ten-minute phase: **574.082 s** science plus 20 s conservative development/check allowance, rounded to **595/600 s**; **5 s remain**. The final retry separately debited the old 15-second remainder in full (7.955 s science plus overhead allowance), closing that earlier phase at 600/600 s. The old remainder was not added to the new cap. Cumulative native charge: **44479.9638246228 s**. Maximum stage RSS **185.39 MiB**, zero swaps in all six stages. Setup compilation is included. Existing gfortran/NumPy/Accelerate only, no install or large input download. Raw stage timers and allocations: costs_008.json.

## Next decisive work

First complete a matched 64-frequency bulk-coating point and the missing lower-state substrate sign, then test neighboring coating waves at the same 64-frequency states. Reuse the retained profiles and evaluate only the layer blocks needed for each question. This is more informative than tightening a 32-frequency root or expanding the thickness search.

The coating-only mode cost is now measured at about 8 s including compilation. Full stack finite-k checks and self-consistent frequency changes are materially more expensive; two 64-frequency stack states plus an attempted bulk solve consumed 183.7 s. A narrowly chosen next pilot plausibly needs 2–4 minutes, with uncertain nonlinear solve cost; a full validated-goal estimate remains unsupported. Domain extent, continuous-k minimization, matched bare Nb, independent low-T reference and physical-model uncertainty still need qualification. Stop or revise if those controls consume the separation, rather than declaring a resolved enhancement from the current state comparisons.

## Reproduction and verification

From the repository root in a disposable checkout, move aside the corresponding committed output receipt before each replay:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/finish_mode_008.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/local_crossing_008.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/frequency_control_008.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/frequency_lower_008.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/coating_mode_008.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/coating_retry_008.py
```

Run in order for an end-to-end replay. The failed-stage receipts are valid retained inputs where they contain the required converged state; a replay may produce a different completed prefix depending on load. Source/input SHA-256 identities were verified for all receipts. Outputs are never overwritten. No missing output is replaced with a successful default.

Focused checks: `python -m unittest research.test_srf_matched_grid research.test_srf_stability -v` passed (12 tests), then the expanded stale-receipt test passed again with all twelve runner subcases. Native warning/error and runtime-checked derivative/interface compilation is included in the stability tests. Byte-compilation of all six new runners and `git diff --check` passed. Full required offline regression/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46532914392) at `b616f97`: 1,194 tests in 209.621 s, required compiler checks and moment replay; no separate typecheck target is configured. Passing tests do not resolve the scientific limitations above.
