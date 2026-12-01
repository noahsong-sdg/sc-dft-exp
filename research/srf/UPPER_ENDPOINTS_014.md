# Refined bare-Nb upper endpoints 014 — angular bracket fails

## Decision: revise the angular threshold bracket

The spatial refinement retains the old zero-wave sign change, but the angular refinement does not. At24×24 angles, both inherited endpoints have positive determinant signs. Thus the earlier narrow zero-wave crossing interval is not angularly converged, even though the fixed-momentum field changes are small. Do not claim reference qualification or a certified stack enhancement. The original validated scientific goal remains unfinished.

## Verified evidence

Inherited endpoints: Qs1.5125 and1.51875. Same T/Tc=.2, kappa0=.7310923628,64 Matsubara terms, domain8 xi0, grading2. Spatial control:96cells/16×16angles; angular control:64cells/24×24angles. Checkpoint013 supplies converged lower profiles and positive zero-wave signs. This run solves only upper profiles from their corresponding retained states.

| Refinement | Lower k=0 sign | Upper k=0 sign | Upper field/Bc(0) | Upper field/Bc(T) |
|---|---:|---:|---:|---:|
| spatial | +1 | -1 | 1.375393854015 | 1.437493414917 |
| angular | +1 | +1 | 1.375961573774 | 1.438086767441 |

The original64cell/16×16angle upper sign was negative. Spatial upper nonlinear residual2.48e-10; angular upper residual is recorded in the raw receipt and below. The spatial upper solve took65.043s and its signature23.379s. The angular upper solve completed and was saved, but the160s soft alarm interrupted its first signature evaluation. A separate signature-only run reused that exact converged profile and returned positive. No nonlinear solve was repeated. Both the failed first attempt and successful completion remain public.

The shift in determinant sign demonstrates sensitivity of the discrete zero-wave crossing to angular resolution. A natural inference is that the angular critical momentum lies beyond the old upper point; this is not proved by endpoint determinant parity alone. A missed/even number of crossings and unresolved spectrum must still be excluded. Small field changes near a turning point cannot establish threshold convergence. Endpoint fields are not bounds on the maximum. No new finite-wave controls were run here; checkpoint013's positive sampled waves remain observations at the lower state, with the limitations already documented there.

## Execution path and resource decision

nb_upper_014.py validates the retained refinement settings, takes the appropriate saved state, rescales interior q for the new surface momentum, solves HalfSpace.solve, then evaluates HalfSpace.stability → native response → LAPACK signature. Native kernels are unchanged. nb_finish_014.py reads the completed angular profile from that receipt and computes only the missing signature. Both reject existing output before loading input and save each completed result. The stale-output regression covers both. This avoids repeating completed lower states, finite-wave tests, or nonlinear work.

The first alarm arrived15.805s late during a native call; all175.805s are charged. External wall176.07s, peak RSS193,658,880bytes (~184.69MiB), zero swaps. The final signature-only runner took24.597s (external24.74s), peak RSS192,413,696bytes (~183.50MiB), zero swaps. Total science200.402s. Initial180s allocation charged180s including4s check allowance; final40s extension charged35s including10s development/check allowance and rounding, leaving5s in that extension. Older7s/5s remain separate. Total new charge215s; cumulative native charge46307.9638246228s. One scientific job at a time; no scientific job remains running. Brave, Docker and unrelated workloads untouched.

## Reproduction and checks

From repo root, single-thread BLAS: `.venv/bin/python research/srf/nb_upper_014.py`, followed by `.venv/bin/python research/srf/nb_finish_014.py`, each under `/usr/bin/time -l`. Set VECLIB_MAXIMUM_THREADS=1 and OPENBLAS_NUM_THREADS=1. Existing Python/NumPy, gfortran and BLAS setup; temporary native compilation included, no new installation. Deliberately relocate each tracked receipt before a replay; default refuses overwrite. Inputs are project-generated profiles, with no new redistribution/privacy issue. Both runners and receipts are source/seed-hashed; hashes checked against current bytes. Python byte compilation and diff checks passed. Focused stale-receipt logs are retained; final required CI is recorded below after completion. No separate typecheck target.

## Cheapest next decisive test

Reuse the saved angular upper profile and solve at Qs1.525 with24×24angles, then evaluate k=0. If negative, the next bracket is1.51875–1.525 under a simple-crossing interpretation; if positive, extend cautiously. Only after establishing the angular crossing should nearby finite waves and a joint spatial/angular control be assessed. Current measured upper solve+signature costs~85–90s under these laptop conditions; allow several minutes for one adaptive bracket step and its controls. This is a pilot-scale estimate, not a full validated-goal cost. The ~11.60% selected stack/coating separation was not recomputed and remains provisional. Small fixed-Q field shifts must not be used to certify it.

Angular upper nonlinear max residual: 2.3035651164349247e-10.

Final source gate: [CI46548917054](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46548917054) passed at0d4e3f1: 1194 tests in 298.506s. Required native compiler checks and committed moment replay passed. Final focused local stale-output regression1test/21runner subcases passed in2.522s; earlier20-subcase run is retained separately. Source/seed hashes, Python byte compilation and diff checks passed. Code checks do not resolve angular threshold sensitivity.
