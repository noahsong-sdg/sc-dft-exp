# 32×32 lower endpoint018 — sampled bracket restored

## Decision: continue reference convergence with a common positive state

At32×32angles, Qs1.5125 has a positive zero-wave determinant sign. Combined with checkpoint017's negative sign at1.51875, this restores the sampled32×32sign-change bracket **1.5125–1.51875**. It matches the sampled16×16interval, while24×24gave1.51875–1.525. This is nonmonotonic angular behavior, not demonstrated angular convergence. The original validated stack goal remains unfinished; the~11.60% selected-point stack/coating separation is still provisional.

## Verified evidence

Only surface momentum changes from the retained32×32profile. Same64cells, length8xi0, grading2,64Matsubara terms, T/Tc=.2 and kappa0=.7310923628. The nearest retained nonlinear state is rescaled only as an initial guess and freshly solved.

|Qs|k=0sign|Field/Bc(0)|Field/Bc(T)|
|---|---:|---:|---:|
|1.5125(new)|+1|1.375631099422|1.437741372044|
|1.51875(checkpoint017)|−1|1.375667366389|1.437779276479|

New nonlinear max residual2.21523e-10, solve80.786s, stability signature26.176s. Across16×16/24×24/32×32at Qs1.51875 the signs are−,+,−. The32×32field at Qs1.5125 is lower than its24×24counterpart1.375907017929Bc(0) by~0.02005%. All tested field scales are close, but that does not bound the maximized field or establish the minimizing wave.

The intervals are determinant sign samples, not proofs of unique crossings, positive definiteness or rigorous error bars. Endpoints near a turning point do not bound the maximum field. Current differences are observed sensitivity, not justified threshold error bounds. No32×32finite-wave pair, joint finer spatial/angular calculation, higher cutoff or further angular level ran. Earlier positive24×24finite-wave pairs at Qs1.51875 cannot be transferred to32×32, where that point is already negative at k=0. A common positive k=0point Qs1.5125 now exists at the three tested angular levels and is a useful location for matched mode controls.

## Execution and cost

nb_lower_018.py reads/hash-pins nb_angles_017.json, takes the nearest32×32state, rescales interior q for the new surface value, then calls HalfSpace.solve and HalfSpace.stability → native response → LAPACK signature. Numerical kernels and physical/public behavior are unchanged. Output overwrite is rejected before seed/native work; converged profile and completed mode are saved separately. The stale-output regression includes this runner. No demonstrated kernel bug or unrelated refactor was introduced.

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_lower_018.py`. Existing Python/NumPy, gfortran/BLAS; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. Project-generated inputs only, unchanged rights/privacy scope, no installation or large download.

Science109.041603625s (external109.14s); peak RSS194,822,144bytes (~185.80MiB), zero swaps. With20s development/check allowance and upward rounding, charge130/160s, **30s remain**. Older53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge46887.9638246228s. One scientific job at a time; none remains running. Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt regression results are retained in checks_018.txt. Python byte compilation, source/seed hash verification and git diff --check passed; required full public source verification is recorded below after completion. No separate typecheck target.

## Next decisive work

At the saved32×32positive state Qs1.5125, evaluate matched loaded/zero-field small-wave pairs first, reusing existing lower-angular evidence at the same momentum. Each32×32signature costs~26–28s, so a two-wave/four-signature control should cost roughly110–120s including setup under similar load. A joint finer spatial/angular control and explicit wave minimization remain necessary before declaring reference qualification. Do not spend the next budget merely narrowing the root; all three angular levels are not yet evidence of a stable limiting threshold. A full validated-goal completion estimate remains unsupported. No further scientific run fits the current remainder, so none was started.

Final source gate: [CI46553930286](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46553930286) passed at35380b6: 1194 tests in 189.824s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/26runner subcases passed in1.921s. Current source/seed hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Code checks do not qualify the physical threshold.
