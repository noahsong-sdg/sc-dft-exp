# Joint96-cell/32×32-angle control020

## Decision: continue to a joint crossing control

The common positive zero-wave point Qs1.5125 survives simultaneous96-cell/32×32-angle refinement. Its fixed-Q field shifts-0.037574% relative to64cells/32×32angles. This is useful evidence against a large interaction of these refinements at the tested state, but it does not establish a joint instability bracket, global mode ordering or certified enhancement. The original validated scientific goal remains unfinished.

## Verified observations

Same T/Tc=.2, kappa0=.7310923628,64Matsubara terms, domain8xi0 and grading2. Angular quadrature stays32×32; spatial cells increase64→96. The saved profile is interpolated only to initialize Newton; the finer-grid nonlinear state is re-solved.

|Configuration|Qs|k=0sign|Field/Bc(0)|Field/Bc(T)|
|---|---:|---:|---:|---:|
|64cells/32×32|1.5125|+1|1.375631099422|1.437741372044|
|96cells/32×32|1.5125|+1|1.375114218427|1.437201153674|

Joint nonlinear max residual6.29496e-13, solve170.063s, stability signature55.441s. The joint sign agrees with the previously positive isolated spatial and angular controls at this momentum. The nonmonotonic16/24/32angular crossing brackets remain unresolved. No joint upper endpoint, finite-wave signature or zero-field baseline ran. Earlier32×32finite-wave pairs used64cells and cannot certify the96-cell operator.

Observed field differences are not threshold error bounds. Positive determinant parity does not establish positive definiteness or exclude missed/even crossings. A fixed-momentum field near a turning point is not a bound on the maximum. No new independent-reference tolerance, rigorous minimization or physical material correction was established. No stack calculation ran; the earlier~11.60% selected-point stack/coating separation remains provisional.

## Execution path and choice

nb_joint_020.py reads/hash-pins the retained32×32profile from checkpoint018, interpolates gap and q onto the96-cell graded mesh, solves HalfSpace.solve and evaluates HalfSpace.stability → native response → LAPACK signature at zero wave. This is the existing numerical path with combined resolution, not a new model or solver. Current sources and input hashes are recorded; output overwrite is rejected before input/native work. Converged state is saved before its signature, and the stale-output regression includes this runner. No bug fix, unrelated refactor or proof layer was introduced.

Reproduce from repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_joint_020.py`. Existing Python/NumPy, gfortran/BLAS; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. Project-generated inputs only, unchanged rights/privacy scope. No installation or large download.

## Cost and checks

Science227.651158625s (external227.76s), peak RSS195,919,872bytes (~186.84MiB), zero swaps. The joint point costs~2.09×the measured64-cell/32×32point, consistent with the earlier planning estimate. With20s development/check allowance and rounding, charge248/360s; **112s remain**. Older30s/30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge47265.9638246228s. Full timer and receipt hash in costs_020.json. Single scientific job; none remains running. Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt regression results retained in checks_020.txt. Python byte compilation, current source/seed hashes and git diff --check passed. Required full public source gate is recorded below after completion. No separate typecheck target.

## Next decisive work

Use this retained joint profile to solve/check the upper momentum Qs1.51875 at the same96cells/32×32angles. A negative sign would restore the joint sampled crossing bracket; a positive sign would require revising it. Check a representative loaded/zero-field finite-wave pair on the positive joint endpoint before declaring mode consistency. This sequence is more informative than another lower-state root digit or more isolated resolution checks.

Measured joint solve+signature is~226s and a signature~55s; a loaded/baseline pair is therefore~110–120s including setup. That pair does not safely fit the112s remainder with setup/check margin, and the nonlinear upper point certainly does not, so no further scientific job was started. A bounded~400s next pilot could plausibly cover one upper point plus one pair under comparable load, but that is a cost estimate, not a guaranteed completion or full-goal budget. After those controls, assess reference convergence explicitly before returning to matched stack/bulk refinement. Full validated-goal cost remains unsupported.

Final source gate: [CI46556338412](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46556338412) passed at05f8c33: 1194 tests in 241.244s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/28runner subcases passed in2.037s. Current source/seed hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Code checks do not establish a qualified physical threshold.
