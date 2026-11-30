# Matched-cutoff and neighboring-mode controls — checkpoint 009

**Decision: continue focused validation.** The apparent ideal-model separation survives a matched 64-frequency bulk control, neighboring and wider wave checks, and the coupled k=0 check at the lower stack state. This is stronger evidence than checkpoint 008's mixed-cutoff comparison. It does not complete the original validated scientific goal or establish a material-level enhancement.

## Verified comparison

All fields below use Bc,Nb(0). Angular quadrature is 24×24 and Matsubara count is 64 throughout this comparison. Stack meshes remain 36/72 film/substrate cells, grading 3 at both coating faces and the substrate surface. The bulk-coating mesh remains 64 cells, grading 6 and depth 8 kappa_coat; its native field is multiplied by 2.7. Thus cutoff and angular settings match; the layer and bulk depth discretizations are not identical, and both require their own convergence controls.

| Computation | Qs | Field | Completed signs |
|---|---:|---:|---|
| Bulk coating | 0.748125 (coating units) | 2.530476054 | k xi_coat=0.25 negative |
| Lower stack state | 7.5375 (Nb units) | 2.824263545 | all sampled coating/substrate modes and coupled k=0 positive |
| Upper stack state | 7.55625 (Nb units) | 2.828898081 | coating negative at k xi_Nb=2.5 and 2.75; coating positive at 2,2.25,3 |

At the lower stack state, the coating wave list is **0.5,1,1.5,2,2.25,2.5,2.75,3,3.5,4,5**, using the retained checkpoint 008 result at 2.5. The substrate wave list is **0.25,0.5,1,2,2.5,3,4**; the new matched control supplies 2.5 and the neighboring-mode receipt supplies the others. The coupled k=0 operator was evaluated separately on the shared background. All these lower-state signed determinants are positive, consistent with the retained weak-field convention for the same operator orientation. No sign is inferred at an untested wave.

The bracket **2.824263545–2.828898081** is therefore supported for the first sign change among the sampled local coating modes, with no sampled competing lower-state instability found in the tested 2D sector. Its endpoints are **11.61–11.79% above the selected crossed bulk-coating point 2.530476054**. This is an apparent separation between computed states, not a confidence interval for enhancement, a certified lower bound, or a fully minimized pair of critical fields. The bulk point is crossed rather than itself a refined higher-cutoff threshold. Bare Nb's previous approximate 1.375 scale remains much lower, but its independent final qualification is still open.

The bulk field at fixed Qs rises from 2.527644412 at 32 frequencies to 2.530476054 at 64, about +0.112%; its negative k=0.25 sign persists. This closes the missing matched-cutoff comparison from checkpoint 008. It does not establish 64-frequency convergence. Checkpoint 008 already demonstrated that a small field change can change a near-critical mode sign, so bracket width is not treated as a numerical error estimate.

## Traced path and efficient implementation

Two experimental runners reuse the qualified physics kernels. The matched runner re-solves only the bulk background at 64 frequencies and evaluates its k=0.25 mode. The lower stack background was already converged at that cutoff, so its missing substrate block is evaluated directly from the saved profile without another nonlinear solve.

The neighboring runner reads the saved lower/upper stack profiles. It evaluates coating and substrate finite-k blocks separately, avoiding recalculation of a layer that is not part of that check. The coating wave is multiplied by xi_coat/xi_Nb; substrate wave numbers already use Nb units. The k=0 check uses the existing coupled `Stack.matrices` path, preserving the interface potential and field conditions. No physical background is decoupled. Separate finite-k blocks are valid only for the documented 2D ideal-insulator sector on that coupled background.

No kernel bug or public-default change was made. The new code is limited to the two controlled experiments and persisted-receipt checks. Full-profile re-solving and another thickness scan were cheaper alternatives rejected because the needed states already existed and those runs would not address the missing mode evidence. Output overwrite is refused; each completed mode is saved immediately with source/input hashes.

## What remains uncertain

Finite wave lists and determinant parity do not certify the absence of an intervening or even-number crossing, nor count all negative eigenvalues. Other perturbation polarizations are not covered. Global wave minimization, domain extent, further depth/angular/frequency convergence, independently matched low-temperature/bare-Nb references and physical-model uncertainty remain open.

The model is clean, isotropic and weak coupling with ideal specular surfaces and a zero-thickness insulating barrier. Nb3Sn strong coupling, scattering, realistic interfaces, defects and RF operating fields are not predicted. No physical discovery, 1% numerical accuracy, fully validated enhancement or completion of the original goal is claimed.

## Cost/value decision and next step

The matched comparison and neighboring-mode checks are now informative enough to stop this phase early. They strengthen the case for completing focused numerical validation; they do not justify widening the thickness search yet.

Next isolate domain/depth sensitivity at identical higher-cutoff states and winning modes, then test a higher Matsubara cutoff before refining more roots. Reuse saved profiles and compute only the mode blocks required for each question. The physical/reference gates remain separate requirements: do not spend a large root sweep to compensate for missing low-temperature reference or model validation. A full validated-goal cost estimate remains unsupported.

The newly measured reference costs are about 85 s for a self-consistent higher-cutoff bulk point plus the saved-state substrate mode, and 296 s for 21 additional layer/coupled mode checks. Those are representative Mac timings, not estimates extrapolated from tests. Future pilots should be bounded from these measurements and stop if numerical sensitivity begins to consume the approximately 12% separation.

Science wall time **381.559 s**; conservative charge **402/1,200 s**, including 20 s development/test allowance; **798 s remain** in this authorized phase. The previous five-second remainder remains separately recorded and was not added to this cap. Cumulative native charge **44881.9638246228 s**. Peak stage RSS **184.89 MiB**, zero swaps. Both stages completed without timeout or failure. Setup compilation is included; no install or large input download. One scientific job at a time, modest memory, no changes to Brave, Docker or unrelated workloads. No scientific job remains running. See costs_009.json.

## Reproduce and verify

From the repository root with existing Python/NumPy and gfortran, use a disposable checkout and move aside the two corresponding output receipts:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/matched_controls_009.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/neighbor_modes_009.py
```

Both runners use committed inputs from earlier checkpoints and are independently executable. The neighboring runner does not depend on the new matched receipt. Exact profiles, signs, wave lists and source/input hashes are retained; all identities were verified against published files. Native libraries are compiled in temporary directories. Earlier failures remain preserved in their original receipts.

Focused verification: `python -m unittest research.test_srf_matched_grid research.test_srf_stability -v` passed (12 tests in 5.983 s, including fourteen stale-receipt runner subcases and native warning/error/runtime-checked fixtures). `python -m py_compile research/srf/matched_controls_009.py research/srf/neighbor_modes_009.py` and `git diff --check` passed. Full required offline regression/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46535410947) at `8d080a1`: 1,194 tests in 257.844 s, required compiler checks and moment replay; no separate typecheck target is configured. Code checks do not establish physical accuracy.
