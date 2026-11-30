# Angular and local wave-number controls — checkpoint 006

**Decision: continue the ideal-model investigation, with a revised numerical priority.** The apparent stack advantage survives the selected angular/local-wave controls, but the previous coarse-grid stability bracket missed a mode between sampled wave numbers. Do not reuse its percentage range as an error bound.

## Verified observations

The new angular control holds checkpoint 005's surface-focused meshes and 32 Matsubara terms fixed, changing angular quadrature 16×16→24×24. Bulk coating has 64 cells, grading6; stack has 24/48 film/substrate cells, grading3 at both film faces and substrate surface. Physical temperature, gap calibration, field conversion, coupling and boundary assumptions are unchanged. Fields below use Bc,Nb(0).

| State | 16×16 field | 24×24 field | Tested outcome at 24×24 |
|---|---:|---:|---|
| Bulk coating Qs=0.748125 | 2.528245 | 2.527644 | negative sign at local k=0.2,0.225,0.25,0.275,0.3; positive at0.15 |
| Stack Qs=7.5375 | 2.823710 | 2.823093 | coating negative at global k=2.5; other tested modes positive |
| Stack Qs=7.5 | 2.814193 | 2.813578 | both blocks positive at global k=2,2.5,3 |

The nonlinear field shifts at fixed Qs are approximately −0.024% (bulk) and −0.022% (stack). Residuals are below3e-12. These shifts do not bound instability-field error. The selected lower stack point is **11.31% above** the already crossed bulk-coating point at the higher angular order. This is evidence that the approximate separation persists, not a certified lower bound on the physical enhancement. No new bulk lower endpoint or global wave-number minimum was computed.

The stack crossing for the sampled k=2.5 coating mode is now between Qs7.5 and7.5375, corresponding to2.813578–2.823093 on this mesh at24×24 directions. Checking the identical coarse mesh at16×16 shows the same mode is already negative atQs7.5375. Thus the negative sign cannot be attributed solely to increasing angular order: checkpoint005's coarse scan omitted k=2.5. Its finer36/72-cell control did test2.5 and was positive at that Qs. **Depth and wave-number sensitivity remain coupled**, despite small profile-field changes. The finer16×16 bracket is an observed result on that mesh, not evidence that the coarse grid has converged.

Bulk k uses xi_coat, stack k uses xi_Nb. Finite-k stack outputs are ordered coating/substrate. Positive/negative here means signed determinant relative to the retained positive weak-field convention on the same-sized operators; it is not a complete eigenvalue-inertia proof. Finite wave lists/sign parity can miss other instabilities. No new k=0, domain, frequency or arbitrary-polarization qualification is claimed.

## What changed and why

No kernel bug was fixed. The traced path remains retained self-consistent profile → same-grid higher-angular nonlinear solve → existing tangent operators → LAPACK determinant. The initial focused runner varies angular quadrature and samples nearby waves; a second runner isolates the newly sampled wave on the original angular grid and checks a lower stack state. This was cheaper and more informative than a full root sweep. Solved profiles, seed/source hashes and incremental mode results are persisted before subsequent work; existing outputs are refused. The receipt regression includes both new runners and pre-schema stale files. No physics defaults changed.

## Next decisive test and original goal

Run the finer36/72 stack mesh at24×24 directions atQs7.5 and7.5375, sampling k≈2–3 locally; compare against the bulk control with a local wave minimization. That directly separates the depth/angular/wave ambiguity exposed here. Only then isolate the low-temperature Matsubara cutoff and domain extent. A two-state fine-stack angular pilot is estimated at1–3minutes from the measured coarse pilot and larger tangent dimensions, with uncertain Newton cost; this is not a full-goal estimate. Existing allowance is nearly exhausted and does not cover a new sweep.

The full goal remains a validated low-T coupled stability comparison against both bulks, with independent reference agreement, quantified numerical sensitivity and explicit model uncertainty. Weak-coupling clean spherical Nb3Sn, ideal surfaces and the chosen2D perturbation sector still limit material relevance. Strong coupling, scattering, realistic interfaces and independent low-T/bare-Nb qualification remain open; full completion cost is not tightly established. No material discovery or1%accuracy is claimed.

## Reproduce and verify

With existing gfortran and Python/NumPy, run from the root of a disposable checkout after moving aside the two output receipts:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/angular_control_006.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/angular_bracket_006.py
```

Both use the committed matched-grid receipts; the second is independently executable and does not need the first output. Native setup is temporary and included in timing. No installation or large download. No failures/timeouts occurred.

Science **121.259s**; peak RSS **183.62MiB**, zero swaps. Charged **144s** including22s development/test allowance; total phase **585/600s**, **15s remain**. No scientific job running. Brave, Docker and unrelated workloads unchanged. Historical charges remain in costs_006.json.

Focused checks: `python -m unittest research.test_srf_matched_grid research.test_srf_stability -v` —12 tests passed in3.576s (including five stale-receipt subcases, native warning/error compilation and runtime-checked derivative/interface controls). `python -m py_compile research/srf/angular_control_006.py research/srf/angular_bracket_006.py` and `git diff --check` passed. Required full offline regression/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46525344973) at `8fe4155`: 1,194 tests in256.689s, native compiler checks and moment replay. Source/seed hashes for both receipts match published files. No separate typecheck target is configured.
