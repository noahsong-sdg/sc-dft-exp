# 32×32 angular endpoint control017 — bracket fails again

## Decision: revise reference convergence strategy

Both tested endpoints are negative at32×32angles. At Qs1.51875 the24×24-angle sign was positive, so its1.51875–1.525 sampled zero-wave bracket does not survive further angular refinement. The threshold remains angularly unresolved despite small field shifts. Do not interpret this as a physical discovery or certify the stack advantage. The original validated scientific goal remains unfinished.

## Verified observations

Only quadrature changes:24×24→32×32angles;64spatial cells, length8xi0, grading2,64 Matsubara terms, T/Tc=.2 and kappa0=.7310923628 are held fixed. Each exact corresponding24×24state supplies the Newton seed, followed by a fresh self-consistent solve at the same Qs. No interpolation or rescaling is required.

|Qs|32×32 zero-wave sign|Field/Bc(0)|Field/Bc(T)|Nonlinear max residual|
|---|---:|---:|---:|---:|
|1.51875|-1|1.375667366389|1.437779276479|2.52e-13|
|1.52500|-1|1.375624307180|1.437734273130|2.44e-13|

At the lower momentum, field/Bc(0) changes from1.375961573774 (24×24) to1.375667366389 (32×32), approximately−0.02138%. This small field change coexists with a sign reversal. At16×16 that same momentum was negative, so the sign sequence there is−,+,− across16/24/32; monotonic convergence cannot be assumed. The32×32threshold might lie below1.51875 under the simple-crossing interpretation, but neither a positive32×32lower endpoint nor a unique crossing is established by this run. The upper point remains negative at both24×24and32×32.

These are determinant parities on discrete operators, not positive-definiteness proofs, eigenvalue counts or bounds on the critical field. Even/missed crossings, a poorly conditioned near-root operator, further angular/spatial/cutoff sensitivity and untested waves remain possible. Endpoints near a turning point are not bounds on the maximum field. No32×32finite-wave or new zero-field baseline controls ran. Checkpoint016's positive small-wave pairs apply only to its24×24operator and saved positive endpoint. The earlier~11.60% selected stack/coating separation was not recalculated and remains provisional.

## Execution path and choice

nb_angles_017.py reads the saved lower profile from checkpoint014 and upper profile from checkpoint015, pins both receipt hashes and current numerical sources, then constructs HalfSpace/Transport at32×32angles. HalfSpace.solve recomputes nonlinear gap/current/Maxwell profiles, followed by HalfSpace.stability → native response → LAPACK signature at k=0. The unchanged kernel and boundary conventions isolate angular sensitivity. Each converged profile is saved before its mode, and output overwrite is rejected before input/native work. A stale-receipt regression covers the new runner. No kernel bug was demonstrated and no speculative fix, refactor or proof machinery was added.

## Cost and reproduction

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_angles_017.py`. Existing Python/NumPy, gfortran/BLAS setup; temporary compilation included. Deliberately relocate the tracked output for replay; default refuses overwrite. Project-generated retained profiles only, unchanged input rights/privacy, no installation or large download.

Science226.603654792s (external226.70s); nonlinear solves83.81s/85.25s, signatures27.30s/28.27s. Peak RSS192,593,920bytes (~183.67MiB), zero swaps. Including20s development/check allowance and rounding, charge247/300s; **53s remain**. Older33s/4s/5s/7s/5s remainders remain separate. Cumulative native charge46757.9638246228s. Full timer and receipt hash in costs_017.json. One scientific job at a time; no job remains running; Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt regression results are retained in checks_017.txt. Source/seed hash verification, Python byte compilation and git diff --check passed. Required full public source verification is recorded below after completion; no separate typecheck target.

## Cheapest next decisive work

At32×32angles, first solve/check Qs1.5125 using the nearest saved32×32profile. If positive, this restores a candidate sign bracket1.5125–1.51875; otherwise move outward before narrowing. Then compare actual crossing locations/field maxima across angular levels, with mode checks on a common demonstrably positive state. Do not keep using small fixed-Q field shifts as threshold-convergence evidence. If the crossing continues to oscillate, inspect quadrature sensitivity and near-root conditioning before investing in higher resolutions or coating optimization. The current measured nonlinear solve plus k=0signature is~111–114s; one new point requires roughly a two-minute scientific pilot under comparable load. A broader validated-goal cost is still not tightly bounded. The remaining allocation is insufficient for that next nonlinear point, so no additional scientific job was started.

Final source gate: [CI46552778539](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46552778539) passed at6d42a39: 1194 tests in 205.387s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/25runner subcases passed in2.029s. Current source/two-seed hash checks, Python byte compilation and git diff --check passed. No separate typecheck target. Code checks do not resolve angular threshold sensitivity.
