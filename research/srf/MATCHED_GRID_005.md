# Matched low-temperature surface controls — checkpoint 005

## Decision

**Continue the ideal-model calculation.** The candidate advantage survives surface-focused grids and a separate 1.5× depth refinement. This is a sampled instability comparison, not a certified global threshold or material-level prediction. The original validated scientific goal remains unfinished.

## Observed results

All fields below are in Bc,Nb(0). The bulk coating's native field was multiplied by 2.7. Both layers retain the same physical temperature, clean spherical weak-coupling conventions and ideal specular interface assumptions used in checkpoint 003.

| Control | Bulk coating | d=3 stack |
|---|---:|---:|
| Surface-focused sampled crossing | 2.511186–2.528245 | 2.823710–2.832923 |
| 1.5× depth at the same Qs endpoints | 2.510338–2.527383 | 2.822367–2.831538 |
| Qs bracket | 0.74125–0.748125 (local coating units) | 7.5375–7.575 (Nb units) |

The endpoint ratios imply an apparent **11.67–12.80%** advantage on the finer grids. These are ratios of sampled crossing brackets, **not confidence bounds**. Bare Nb's earlier approximately 1.375 scale is much lower but its fully qualified threshold remains open.

Bulk meshes: 64→96 cells, grading 6, depth 8 kappa_coat. Stack meshes: 24/48→36/72 film/substrate cells, symmetric film grading 3 and substrate grading 3. Angular order remains 16×16; Matsubara count remains 32. Film thickness is 3 xi_Nb (about 131 nm only under the illustrative lambda_Nb=32 nm mapping). Gap profiles and screening are solved again after interpolation; interpolation supplies only an initial guess.

Bulk field changes at fixed endpoint Qs are −0.0338% and −0.0341%; stack changes are −0.0476% and −0.0489%. These small field shifts do not bound threshold error. On the finer bulk grid, the upper endpoint's signs at k xi_coat=0.2 and 0.3 return positive while 0.25 remains negative. Thus mode sensitivity is larger than field-profile sensitivity. On the finer stack, the upper endpoint crosses in the coating block at k xi_Nb=2.5 and 3; the substrate blocks and coupled k=0 block retain the baseline signs. The lower endpoint retains baseline signs at all tested waves.

The primary bulk wave set is 0,0.1,0.15,0.2,0.25,0.3; stack is 0,0.25,0.5,1,2,3,4. The depth control uses bulk 0.15,0.2,0.25,0.3 and stack 0,1,2,2.5,3,4. First-pass signs are compared with each mesh's zero-field baseline. Depth signs compare the same ordered operators on finer meshes: only sign changes along each fixed operator/branch are interpreted. Determinant parity alone can miss an even number of crossings; this does not certify absence of other unstable modes or wave numbers.

## Execution and interpretation

The execution path is retained profile → interpolation on owned layer nodes → nonlinear gap/Maxwell solve → linearized fixed-field operators → LAPACK signed determinant. Existing qualified transport, grid assembly and boundary conditions were reused. No scientific-kernel fix or public-default change was needed. Two focused runners save converged profiles before mode work, hash sources and seed receipts, refuse overwrites and impose stage time limits. This keeps the test reviewable without new solver infrastructure. No failures or timeouts occurred in these three stages.

The earlier near-Tc microscopic/independent-GL overlap remains the reference check; it does not validate all low-temperature assumptions. Renormalization, scattering, realistic Nb3Sn strong coupling, arbitrary perturbation polarizations and defects remain outside this clean weak-coupling comparison. Finite-k layer blocks separate only in the documented 2D ideal-insulator sector on the coupled nonlinear background; k=0 remains coupled. No RF operating-field or experimental enhancement claim follows.

## Cheapest next decisive work

At the saved bracket states, increase angular order while holding depth/frequency fixed and minimize locally in wave number around bulk k xi_coat≈0.25 and stack k xi_Nb≈2–3. Then isolate the low-T Matsubara cutoff and domain extent. If any control consumes the approximately 12% separation, revise before a wider thickness search. Budget roughly 2–6 minutes for a two-state angular pilot from the measured timings and angular scaling; this is a planning estimate, not a measured cost. Full validation cost cannot yet be tightly estimated: independent low-T/bare-Nb qualification, other mode sectors and model uncertainties remain open. Do not equate the small depth field shift with 1% accuracy.

## Reproduce

From the repository root with gfortran, Python and NumPy:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/matched_grid_probe.py --case bulk --max-seconds 170
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/matched_grid_probe.py --case stack --max-seconds 230
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/depth_control_005.py
```

Committed outputs are deliberately refused; move those three outputs aside in a disposable checkout to replay. Seed receipts, source hashes, converged states, residual histories, sampled signs and physical-unit conversions are public. Native compilation uses a temporary directory and existing Accelerate on Mac (BLAS/LAPACK on Linux); no new package or large input download. New receipt storage is 135 KiB.

Science wall time: **418.081 s**; maximum RSS **186.61 MiB**, zero swaps. Setup compilation is included. Conservative phase charge **441/600 s**, **159 s remain**; historical four-second remainder was not added. Cumulative native charge **43545.9638246228 s**. See costs_005.json. One numerical job at a time; Brave, Docker and unrelated work were untouched. No scientific job remains running.

## Code verification

Exact focused checks: `python -m unittest research.test_srf_stability research.test_srf_gl_reference -v` — 15 passed in 3.742 s; `python -m unittest research.test_srf_matched_grid -v` — passed (three stale-receipt subcases). Native warning/error and runtime-check compilation is included in the stability tests. `python -m py_compile research/srf/matched_grid_probe.py research/srf/depth_control_005.py` and `git diff --check` passed. Full required offline suite/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46523775924) at `86998be`: 1,194 tests in 196.104 s, compiler checks and moment replay. No separate typecheck target is configured.
