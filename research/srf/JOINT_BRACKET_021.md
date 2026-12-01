# Joint crossing and finite-wave control021

## Decision: continue, with the joint sampled bracket restored

The96-cell/32×32upper state at Qs1.51875 has a negative zero-wave determinant sign, while the saved Qs1.5125lower state is positive. The sampled joint bracket **1.5125–1.51875** matches the64-cell/32×32interval. At the lower joint state, kxi0=.125also retains a positive loaded/zero-field relative sign. This supports the reference workflow, but neither a globally minimized physical threshold nor the original validated stack goal is complete. The~11.60% selected-point stack/coating separation remains provisional and was not rerun.

## Verified evidence

Same T/Tc=.2, kappa0=.7310923628,64Matsubara terms,96spatial cells, grading2, domain8xi0 and32×32angles as checkpoint020. Only Qs changes for the upper solve. The lower profile is reused exactly for the matched wave pair.

|Joint state|Qs|k=0sign|Field/Bc(0)|Field/Bc(T)|
|---|---:|---:|---:|---:|
|Lower(checkpoint020)|1.5125|+1|1.375114218427|1.437201153674|
|Upper(new)|1.51875|−1|1.375145412433|1.437233756101|

Upper nonlinear max residual2.2005e-10; nonlinear solve169.675s and k=0signature55.625s. Lower-state kxi0=.125loaded sign+1, zero-field sign+1, relative sign+1; respective costs55.98s and55.25s. The matched baseline uses the same equilibrium gap, zero current, mesh, quadrature, cutoff and boundary conditions. The32×32/64-cell upper field was1.437779276479Bc(T); the joint upper field is about0.03794%lower. These are observed differences, not accuracy bounds.

## What this establishes and what remains

At the tested common state, combined spatial/angular refinement retains positive zero-wave and representative finite-wave determinant parities; its upper endpoint remains negative. Thus no sign failure appeared in these particular joint controls. The nonmonotonic16/24/32angular brackets still prevent declaring angular convergence. Only one joint finite wave was tested; the.5wave remains checked only on coarser spatial/angular configurations. No joint128-frequency control, global wave minimization, full eigenvalue count or arbitrary polarization check ran. Determinant parity alone cannot prove positive definiteness or exclude even/missed crossings. Endpoint fields near a turning point do not bound the maximum field. The primary reference agreement remains approximate field-scale evidence, not an assigned numerical acceptance tolerance. Strong-coupling, scattering and realistic RF/material interpretation remain outside this clean weak-coupling calculation.

## Execution path and reproduction

nb_joint_021.py reads/hash-pins the retained joint lower profile, rescales its interior q only for the upper Newton seed, solves HalfSpace.solve, and evaluates HalfSpace.stability → native response → LAPACK signature. It then uses the original lower gap/qwithout re-solving for the finite-wave pair. Existing kernels and public physical behavior are unchanged. Existing output is rejected before input/native work; the converged upper state and each signature are retained incrementally. The stale-receipt regression covers this runner. No numerical bug was demonstrated; no speculative fix, refactor or proof layer was added.

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_joint_021.py`. Existing Python/NumPy, gfortran/BLAS setup, temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. Project-generated profiles only, unchanged privacy/input-rights scope. No installation or large download.

## Cost and checks

Science338.447065459s (external338.53s), peak RSS190,562,304bytes (~181.73MiB), zero swaps. Including20s development/check allowance and upward rounding, charge359/420s, **61s remain**. Older112s/30s/30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge47624.9638246228s. Full external timer and receipt hash in costs_021.json. One scientific job at a time; none remains running. Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt regression results are retained in checks_021.txt. Python byte compilation, current source/seed hash verification and git diff --check passed. Required full public source gate is recorded below after completion. No separate typecheck target.

## Next decisive test and cost/value

Complete the second representative joint wave kxi0=.5at the positive lower endpoint with its matched zero-field baseline. This is a direct comparison to existing common-state controls across16/24/32angles and should cost~110–120s based on the measured joint pair. It does not fit the current remainder with a check margin, so no further scientific job was started. Then consolidate the reference sensitivity evidence and decide whether angular/cutoff interaction or a broader wave search could plausibly overturn the bracket before investing in another resolution level. Do not turn repeated favorable sign samples into a claim of proof or a certified1%reference. Return to matched stack/bulk work only with an explicit reference acceptance decision and remaining uncertainty. The measured joint upper solve+signature~225s makes targeted laptop controls practical, but full validated-goal compute remains unbounded by the present evidence.

Final source gate: [CI46558008995](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46558008995) passed at7d7fde7: 1194 tests in 238.943s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/29runner subcases passed in2.147s. Current source/seed hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Code checks do not establish a qualified physical threshold.
