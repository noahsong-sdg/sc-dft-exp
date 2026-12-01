# Common-state32×32 finite-wave controls019

## Decision: continue to one joint refinement

At Qs1.5125, both tested32×32finite waves kxi0=.125 and.5 retain positive determinant signs relative to their zero-field baselines. These loaded signs agree with the16×16and24×24observations at the same common momentum (checkpoints012/013). No sampled finite-wave counterexample appears at this state. Stop repeating these same component checks: the next useful reference gate is joint spatial/angular refinement. The original validated scientific goal and the~11.60% selected-point stack/coating advantage remain unqualified.

## Verified evidence

The exact converged checkpoint018 profile is reused:64cells, length8xi0, grading2,32×32angles,64Matsubara terms, T/Tc=.2 and kappa0=.7310923628. Qs1.5125, field1.375631099422Bc(0)=1.437741372044Bc(T). No interpolation or nonlinear solve runs.

|kxi0|Loaded sign|Zero-field sign|Relative sign|
|---|---:|---:|---:|
|.125|+1|+1|+1|
|.5|+1|+1|+1|

The zero-field profiles use the same mesh, quadrature, equilibrium bulk gap, cutoff and boundary conditions. Each signature takes26.17–27.99s. Current32×32sampled zero-wave sign bracket is1.5125–1.51875. Its agreement with the16×16sampled interval does not undo the shifted24×24interval or establish angular convergence. Relative determinant parity cannot prove positive definiteness, rule out even/missed crossings in field or wave, locate the globally minimizing wave, or cover arbitrary polarization sectors. Fields near a turning point are not threshold bounds. No new root, finer spatial mesh, higher cutoff, independent reference digitization or stack calculation ran.

## Execution path and reproduction

nb_modes_019.py validates and hash-pins the saved checkpoint018profile and current sources, checks its retained positive k=0sign, then calls HalfSpace.stability → native response → LAPACK signature on loaded/zero-field profiles. Existing numerical kernels and physical/public behavior are unchanged. Existing output is rejected before seed/native work; every completed signature is saved. The stale-output regression includes this runner. No numerical bug was demonstrated and no speculative fix or abstraction was added.

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_modes_019.py`. Existing Python/NumPy, gfortran/BLAS setup; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. All inputs are project-generated profiles, with unchanged privacy/redistribution scope. No installation or large download.

Science109.567191041s (external109.66s), peak RSS196,411,392bytes (~187.31MiB), zero swaps. With20s development/check allowance and rounding, charge130/160s; **30s remain**. Older30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge47017.9638246228s. Full timer and receipt hash in costs_019.json. Single scientific job; none remains running. Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt results retained in checks_019.txt. Python byte compilation, current source/seed hashes and git diff --check passed. Full required public source gate recorded below after completion; no separate typecheck target.

## Concrete next gate and cost/value decision

Test the common positive state with96spatial cells and32×32angles together, using the saved32×32profile only as a seed and solving again. Prior isolated spatial refinement used16×16angles; prior32×32runs used64cells. Neither excludes interaction of the two sensitivities. Prioritize k=0at this joint state, then one representative finite wave if the positive sign survives. If not, revise the bracket before adding modes or coating optimization. A subsequent upper endpoint is needed to compare actual crossing fields.

Measured individual costs suggest a joint nonlinear point plus signature may take several minutes:32×32/64cell~109s, and96cell/16×16mode cost~18–23s versus64cell/16×16~8s. Extrapolating spatial cost is only a planning estimate (~250s for a joint point), not a measured bound; begin with one bounded representative pilot rather than a full sweep. If joint controls and a genuine reference convergence estimate become satisfactory, return to the stack/bulk comparison. More bare-reference root digits alone are lower information. No full validated-goal completion cost is yet supported.

Final source gate: [CI46554924829](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46554924829) passed at5070603: 1194 tests in 212.246s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/27runner subcases passed in2.011s. Current source/seed hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Code regression results do not qualify the physical threshold.
