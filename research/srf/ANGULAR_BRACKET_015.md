# Angular bare-Nb bracket extension 015

## Decision: continue with shifted-bracket controls

The24×24-angle zero-wave determinant is negative at Qs1.525, following the positive sign at1.51875 retained in checkpoint014. Thus the sampled angular zero-wave sign-change interval is now **1.51875–1.525**, compared with1.5125–1.51875 at16×16angles. This resolves the immediate missing upper endpoint, not angular convergence, global stability, or the original validated stack goal.

## Evidence

64cells, length8 xi0, grading2,64 Matsubara terms, T/Tc=.2 and kappa0=.7310923628. Only surface momentum changed from the saved angular upper profile; all physical conventions are shared. The saved state supplied the Newton seed; the new profile was self-consistently re-solved.

| Qs | Zero-wave sign | Field/Bc(0) | Field/Bc(T) |
|---|---:|---:|---:|
|1.51875 (checkpoint014)|+1|1.375961573774|1.438086767441|
|1.525 (new)|-1|1.375932025282|1.438055884823|

Final nonlinear max residual2.43828e-10; solve55.486s, signature17.350s. Bc(T)/Bc(0)=.956800107564 inherited from the same equilibrium calibration. Endpoint fields do not bound the maximum because the zero-wave threshold is a turning point. The approximate1.438Bc(T) scale is consistent with prior qualitative reference inspection, not a precise published numeric acceptance value.

The shifted sign bracket is verified discrete evidence. Interpreting it as a unique physical threshold still assumes a simple crossing, correct mode sector and no missed/even crossings. No complete paired finite-wave control was obtained near the shifted lower endpoint; prior positive finite-wave checks at1.5125 cannot simply be transferred to1.51875. No joint finest spatial/angular calculation, extra angular level or rigorous error bound is provided. The earlier~11.60% selected-point stack/coating separation was not recomputed and remains provisional.

## Execution and cost

nb_angular_015.py reads the hashed checkpoint014 angular state, rescales its interior q seed, calls HalfSpace.solve and then HalfSpace.stability → native response → LAPACK signature at k=0. Existing kernels and public physical behavior are unchanged. Existing receipts are rejected before input/native work; converged state is saved before stability, then completed signature is saved. The stale-output regression covers this runner. No bug fix or unrelated refactor was required.

Reproduce from repo root with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_angular_015.py`. Deliberately relocate the tracked receipt before replay; default refuses overwrite. Existing Python/NumPy, gfortran/BLAS setup; temporary compilation included, no installation. Inputs are project-generated retained states. Native/output source and seed hashes verified against current bytes; no new rights/privacy exposure.

Bracket-stage science75.441722208s (external75.55s), peak RSS191,922,176bytes (~183.03MiB), zero swaps. Combined with the additional mode stage below,20s development/check allowance and upward rounding, charge136/140s, **4s remain**. Older5s/7s/5s remainders remain separate. Cumulative native charge46443.9638246228s. One scientific job at a time; no scientific job running; Brave, Docker and unrelated workloads untouched. Raw state receipt is modest; no large download.

Local check: `python -m unittest research.test_srf_matched_grid -v` under single-thread BLAS; results retained in checks_015.txt. Python byte compilation, seed/source hashes and git diff --check passed. Required full public source gate is recorded below after completion. No separate typecheck target.

## Next decisive test

At the saved24×24-angle positive endpoint Qs1.51875, check small finite waves against their zero-field baselines before narrowing the root further. Then compare a joint finer spatial/angular crossing or an additional angular level to assess actual threshold sensitivity. Current measured nonlinear solve+signature cost is~73s; a single angular signature~17s. A full matched wave pair is therefore plausibly~35–40s on the current laptop, but costs depend on load and are not a complete validated-goal estimate. Prioritize modes over another root digit; the response field barely changes near this turning point.

## Additional finite-wave attempt within the same140s allocation

The remaining budget was used for kxi0=.125 at the saved positive angular endpoint Qs1.51875. The loaded sign is+1 (logabs160.4960661827703). The zero-field baseline calculation was interrupted by the40s alarm before its signature was retained, so no relative sign is available. This is an incomplete paired control, not a passing finite-wave reference. Receipt nb_mode_015.json and runner nb_mode_015.py preserve the attempt, including its timeout. The path reads the exact checkpoint014 angular profile and calls the existing finite-wave stability operator; no nonlinear solve or kernel change. Existing output is rejected before input work.

Mode-stage science40.136321417s, external40.25s, peak RSS194,002,944bytes (~185.02MiB), zero swaps. Combined science115.578043625s;20s development/check allowance and rounding give136/140s charged,4s remain. Cumulative native charge46443.9638246228s. The final focused stale-receipt check includes both new runners. Earlier bracket-only cost and checks are superseded by this combined accounting; all raw receipts remain unchanged. No scientific job remains running.

Final source gate: [CI46550368062](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46550368062) passed at5dd129c: 1194 tests in 247.316s. Required native compiler checks and committed moment replay passed. Final focused stale-output regression1test/23runner subcases passed in2.373s; earlier22-subcase bracket-only check passed in1.786s. Source/seed hashes, Python byte compilation and diff checks passed. Superseded intermediate CI46550150836 was canceled to avoid duplicate checking. No separate typecheck target. The paired physical mode control remains incomplete.
