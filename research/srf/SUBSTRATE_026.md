# Guarded128-frequency substrate attempt026 — no signature returned

## Decision: incomplete cost-limited control

The isolated substrate-mode calculation at kxi_Nb=.25did not return a signature within its95-second parent-enforced deadline. The guard terminated the owned worker group and retained a ProcessDeadlineExceededreceipt; no mode sign exists. This does not support or refute the selected stack candidate. The coupled128-frequency k=0positive sign from checkpoint025is unchanged and was not recomputed. The physical reference, threshold minimization and original validated scientific goal remain incomplete.

## What ran and why

The exact checkpoint010lower stack state is reused:36film/72substrate cells,24×24angles,128Matsubara terms,d=3xi_Nb,Qs7.5375,grading3,field2.824920723575Bc,Nb(0). Its profile/operator hashes and nonlinear residual are checked before work. No nonlinear solve, coating mode or coupled matrix ran. The path is model.substrate.stability(saved_substrate,.25) → native response → LAPACK signature. It is the missing high-cutoff substrate-sector check identified in checkpoint025, and could affect interpretation of the provisional~11.60%selected stack/coating separation if its sign differs from the prior64-frequency observation.

The new runner reuses the tested run_with_deadlinehelper from stack_modes_025.py; it does not duplicate the process controller. The parent checks existing output before launching the worker, gives the worker a separate owned process group, and enforces95soutside native code. Worker receipt updates and the parent failure marker use atomic replacement. No delayed Python signal is relied on for this attempt. The worker was stopped with status124at the intended boundary; no unrelated process was targeted. Input/source pins include the reused guard source. Numerical kernels and physical/public behavior are unchanged. The stale-output regression includes this runner.

## Observed cost and reproducibility

Parent-measured wall95.054544625s,external95.32s,peakRSS193,789,952bytes(~184.81MiB),zero swaps. This establishes only that the single requested signature takes longer than the allowed worker window under this run's conditions. It does not establish eventual convergence, a physical failure, a permanent performance regression or a tight completion-time bound. The previous soft-alarm attempt also failed to retain this signature; it must not be counted as a completed mode.

Including20sdevelopment/check allowance and rounding, charge116/120s, **4s remain**. Older remainders remain separate and checkpoint025's31scharged overrun remains in the cumulative ledger. Cumulative native charge48434.9638246228s. Full timer and receipt hash retained in costs_026.json. No further scientific job fits the current remainder; none remains running. Brave,Docker and unrelated workloads untouched.

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/substrate_026.py`. Existing Python/NumPy,gfortran/BLASsetup; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. The default parent guard remains active; --workeris an internal entry and not the recommended command. All inputs are project-generated profiles, unchanged privacy/redistribution scope. No installation or large download.

Local3-test focused regressions (including retained-mode assembly, actual owned-worker termination, and stale receipts) are recorded in checks_026.txt. Current source/seed/helper hashes, Python byte compilation and git diff --check passed. Required full public source gate recorded below after completion; no separate typecheck target.

## Next decision

Do not repeat the95-second window or the completed coupled mode. A future isolated retry needs a longer **parent-enforced** allowance—for example150sworker time within a175–180spilot—while acknowledging that completion is not guaranteed. That estimate is a bounded experiment, not an observed runtime. If the longer attempt still cannot return, investigate the specific native substrate path/cost before another blind retry. Preserve the exact saved profile and kernel so resource failure is not confused with changed physics. Until a signature actually returns, the128-frequency substrate check remains explicitly open; do not infer its sign or promote the provisional comparison to a validated result.

## Final verification

Source commit `fe5cf19135846659f2dfc2d78f9fb4c4063c17ac` passed [public CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46580463375): 1,196 offline tests in 211.899s, required native compiler checks and committed moment refinement replay. Local `python -m unittest research.test_srf_matched_grid -v` passed three tests in 10.248s, including 35 stale-receipt runner subcases. Python byte compilation, source/input hash checks and `git diff --check` passed; the repository has no separate typecheck target. These checks qualify the runner and records, not the missing physical substrate signature.
