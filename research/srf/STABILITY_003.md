# Stability and coupled-stack checkpoint 003 — 30 November 2026

**Validation is incomplete; no validated enhancement claim.** This checkpoint executes the five requested tasks. It does not replace their acceptance criteria with a diagnostic or coarse crossing.

## Model and execution path

`campaign.py` builds `response.f90`, calls the self-consistent profiles in `stability.py`, and follows the first signed-determinant crossing of the fixed-field response operator on each sampled wave number. The smallest singular value is recorded as a residual diagnostic, not an invariant error estimate. A parity crossing can miss two roots between sampled states; neither the continuation nor the finite wave-number list is a proof over a continuum.

The nonlinear Riccati propagation uses exact constant-cell maps and endpoint-averaged profiles. Analytic tangent propagation carries all gap/normal-momentum/tangential-momentum columns in the same trajectory sweep. Reflected trajectories enforce specular boundaries; finite films close a reflected round trip. Depth derivatives use three-point formulas, including nonuniform meshes for the bulk controls. The branch-tangent test independently connects the k=0 fixed-field operator to the nonlinear field derivative. A turning point alone does not exclude finite-k modes.

Energies are in each material's Delta(0), local lengths in its xi0, Q=xi0[grad(phase)+2pi A/Phi0], field in Bc(0), and current in Hc(0)/lambda0. Nb uses T/Tc=0.2 and kappa_GL=0.7, hence kappa0=0.7310923628. Same physical temperature means coating T/Tc=0.2*(9.25/18), not 0.2. Film thickness and stack wave number use Nb xi0. The representative ratios are lambda_coat/lambda_Nb=120/32, Bc_coat(0)/Bc_Nb(0)=0.54/0.2 and Tc_coat/Tc_Nb=18/9.25. Consistent weak-coupling electromagnetic scaling implies xi_coat/xi_Nb=1/[(lambda ratio)*(Bc ratio)]. The coating is **clean, isotropic and weak coupling**, not a dirty Nb3Sn film calculation. These representative scales are not certified material inputs.

The insulator has zero thickness, no pair transfer and no Josephson coupling. The nonlinear screening solution matches electromagnetic potential in a fixed common winding sector and magnetic field at the interface; gaps are independent. In the standard two-dimensional sector (variation along current, magnetic perturbation normal to that plane), Ampere's law in the current-free barrier forces finite-k delta Bz=0 there. Independent layer phase perturbations are allowed. Thus the finite-k blocks separate **on the coupled nonlinear background**, while k=0 retains the coupled boundary problem. This is a restricted ideal-barrier derivation, not validation of arbitrary interface, polarization or winding physics, and is not a substitution of independent bulk thresholds for the stack calculation.

Conventions and single-surface perturbation equations were checked against [Kubo's supplement](https://arxiv.org/html/2606.10420v3), sections II–III. The interface assumptions must also be checked against the [coupled GL study](https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full) before declaring the interface qualified. Neither a dirty limit nor a near-Tc reference has yet been reproduced by this clean implementation.

## Independent controls and consequential failures

The exact constant-cell harmonic response is compared with an independent 2,000-step RK4 integration. Its first test failed: the reference test divided the normal-momentum source by mu twice. Removing that extra division makes the independent integration agree; the production cell did not need that correction. Finite-difference profile derivatives separately check both half-space and reflected-film analytic tangents. Other tests cover a nonuniform zero-field bulk state, exact polynomial derivative formulas, stack interface/Jacobian consistency, invalid profiles and signed determinants.

A fresh NumPy 2.0.2/Apple Accelerate process independently emitted floating-point warnings for an identity matrix product and signed determinant, even without loading the Fortran library. Explicit NumPy contractions and direct LAPACK factorization avoid the affected operations; warnings are not suppressed. The tests run with warnings treated as errors. The first attribution of these warnings to complex tanh was unsupported and withdrawn.

The initial d=2 continuation converged through Qs=5, then failed on the jump to 6. This is retained as a failure, not counted as an instability threshold. Subsequent smaller continuation steps test that dependency. Original bare/coating results predate the final driver's profile caching and source-hash receipt additions; those changes do not change their transport equations. Their exact old driver bytes were not retained, so do not claim the final driver hash is their original producer identity.

## Cost and authorization

The legacy 91.0361753772-second remainder and prior charges are retained. After the user requested all five stages, the announced interpretation bounded this additional phase to **1,200 seconds numerical runtime**, one scientific job at a time. This extension is recorded separately and does not authorize further runs after it is exhausted. Maximum RSS, zero swaps and wall times are retained from `/usr/bin/time -l`; source and result sizes are small. No packages installed: existing Python/NumPy and gfortran/Accelerate used. Linux CI adds NumPy to its existing native dependencies. Brave, Docker and unrelated processes were not controlled.

Final results, refinement decision, exact checks and cost totals will be appended after the active jobs finish.

## Coarse comparison and what it does not establish

All stack fields below use Bc,Nb(0). The controls are at the same physical temperature. These are first detected crossings on finite lists, not certified minima over wave number; `field_bracket` in the raw receipts contains fields at Qs bracket endpoints, not rigorous bounds on an extremum between them.

| Calculation | Provisional field | First sampled crossing | Receipt |
|---|---:|---:|---|
| Bare Nb, 32 graded cells, 8/8 angles, 32 frequencies | 1.39173–1.39176 | k=0 | onset_bare_003.json |
| Bulk coating, 32 graded cells, 8/8 angles, 32 frequencies | 2.5310–2.5381 | k xi_coat=0.2 | onset_coating_003.json |
| Bulk coating, 64 cells, 8/8 angles | 2.5035–2.5180 | k xi_coat=0.2 | onset_coating_refined_003.json |
| Bulk coating, 48 cells, 16/16 angles | 2.5461–2.5577 | k xi_coat=0.2 | onset_coating_angular_003.json |
| Stack d=2 xi_Nb, 12 film/24 substrate cells, 8/8 angles | 2.25495–2.25988 | substrate, k xi_Nb=0.25 | onset_stack_d2_smallsteps_003.json |
| Stack d=3 xi_Nb, same mesh/angles | 2.93696–2.94854 | coating, k xi_Nb=2 | onset_stack_d3_smallsteps_003.json |
| Stack d=4 xi_Nb, same mesh/angles | 2.83721–2.84266 | coating, k xi_Nb=3 | onset_stack_d4_extended_003.json |

The initial d=4 receipt is `no_crossing`; its scan stopped at Qs=8, and the subsequent extended scan actually found the crossing. It must not be treated as an infinite threshold. Likewise, the initial d=2 solver failure was resolved with smaller continuation steps before reporting an instability.

Three tested thicknesses locate a candidate, not an optimum over all thicknesses. With the illustrative lambda_Nb=32 nm and kappa0=0.73109, xi_Nb=43.77 nm; d=2,3,4 map to approximately 87.5,131.3,175.1 nm. No physical sample dimensions or measured fields are inferred from these representative inputs.

The independent uniform-current large-kappa calculation uses one-dimensional Gauss–Legendre angular integration, an algebraic uniform Green function and integration of the current–momentum curve. It gives about 0.836 Bc,coat(0) at this temperature, consistent with the published clean large-kappa scale. It is not the exact target for our finite kappa0≈27.76: finite-kappa corrections need not be negligible. Thus its difference from the approximately 0.94 finite-kappa coating result is a reason to test a reference limit, not proof of a transport bug or an error bar.

For material context only, [Sundahl et al. 2021](https://doi.org/10.1038/s41598-021-87119-9) use lambda≈120 nm and a gap≈3.1 meV in an Nb3Sn film analysis. Those are not a consistent certification of this clean weak-coupling parameter set. Scattering and strong-coupling changes could alter a small ideal-model advantage; actual film, cavity and RF performance remain outside this computation.

## Refinement outcome and root-cause performance fix

The 64-cell, 16/16-angle bare-Nb run reached Qs=1.50 (B=1.37513049) and 1.55 (B=1.37410228), with k=0 sign reversal between them; k=0.125 and 0.25 also reversed within that interval, while k=0.5 did not. It timed out after 152.411 s during root refinement. These endpoint fields do not bound the peak; no converged bare-Nb threshold or excluded earlier finite-k mode is claimed. The shift from the coarser crossing is about one percent in field, much smaller than the provisional stack advantage but not a rigorous uncertainty bound.

The doubled-depth/doubled-angular d=3 run reached Qs=7.8, B=2.88718976 without detected sign reversal across k xi_Nb=0,0.25,0.5,1,2,3,4. At Qs=8, B=2.90762215, k=0 and several finite-k blocks reversed. It timed out after 182.284 s during bisection. Thus a 13–14% provisional advantage over the approximately 2.55 bulk-coating control survives the tested refinement. Absence of a detected crossing on a finite list is not a proof of stability for every wave number or an error bound. Near the candidate, both coating and substrate modes matter.

The timeouts exposed a concrete cost problem in `newton`: an accepted line-search evaluation already contained the full residual, Jacobian and profile, but the next iteration immediately recomputed all three at the identical state. In simple terms, it repeated the same expensive calculation. Reusing that accepted tuple preserves the Newton steps, tolerance, backtracking and public results, while removing the duplicate calls. This five-line change was chosen over an approximate Jacobian, different solver or larger resource allocation because it removes demonstrated redundant work without altering the numerical model. A regression checks the exact linear solution and that only the two distinct necessary evaluations occur; native profile and derivative regressions check adjacent invariants. A measured full-run speedup is not inferred from this call reduction.

## Independent acceptance gate: unresolved near-Tc discrepancy

The T/Tc=0.98, kappa_GL=26.578125 single-material control returns 0.91864–0.92853 Bc(T) on the initial sampled wave numbers. Independent BCS thermodynamics supplies Bc(T)/Bc(0)=0.034542248. The [Transtrum–Catelani–Sethna GL reference](https://doi.org/10.1103/PhysRevB.83.094505), Eq. (11), gives the large-kappa approximation sqrt(2)[sqrt(10)/6+0.3852/sqrt(kappa)]≈0.85102 Bc(T). This is an asymptotic reference, not an exact low-temperature target; nevertheless the approximately 8–9% discrepancy at T/Tc=0.98 is unresolved and prevents calling this implementation scientifically qualified. Test suite success does not override that failure. Extended wave-number and depth controls follow before interpreting stack enhancement.

## Reproduction

Local prerequisites: gfortran, Python and NumPy 2.0.2 (the existing environment was reused). A fresh clone needs its own Python environment with that NumPy version; no SciPy, Docker or GPU is used. Compilation and setup time are included in each onset runner's wall time, but package installation time was not measured. Linux builds select LAPACK/BLAS; CI installs NumPy with its existing native dependencies.

Run from the repository root, using a new output filename because receipts are preserved:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/campaign.py --case stack --thickness 3 --cells 24 --film-cells 12 --angles 8 --qs .5,5,6,6.5,7,7.5,8 --waves 0,.25,.5,1,2,4 --refine 3 --max-seconds 100 --output /tmp/new-stack-d3.json
```

Every committed onset receipt records its full CLI arguments. Repeat those with a new `--output` to reproduce that case. Their recorded `max_seconds` includes a soft Python alarm; delivery can be delayed until a native call returns, and the actual overrun is charged. The driver refuses overwriting an existing output. Failures retain completed scan points; they do not yet retain every in-progress nonlinear/root-refinement state, so timeout resume remains inefficient. No general checkpoint framework was added.

The final near-Tc local probe interpolates the saved 128-cell critical profile to 256 cells, then solves self-consistently at two nearby Qs values; it does not substitute interpolation for a solve. Exact reproduction after the prerequisite depth-128 receipt exists:

```sh
gfortran -O3 -Wall -Wextra -Werror -shared -fPIC -J /tmp research/srf/response.f90 -framework Accelerate -o /tmp/sc-dft-response.so
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/near_tc_warm_probe.py
```

That fixed scientific probe refuses overwriting its named receipt, including an older-schema unfinished receipt. Run it after moving that output aside or in a fresh clone. It is a reproduction recipe, not an automatically resumed campaign. The raw full-scan receipts and their failures remain unchanged.

Focused final check command:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -W error -m unittest research/test_srf_stability.py research/test_srf_meissner.py research/test_srf_transport.py -v
```

The 17-test focused set passed in 3.500 s, including runtime-checked `gfortran -O2 -Wall -Wextra -Werror -fcheck=all` builds. After expanding the independent RK cell test to all four combinations of trajectory normal sign and harmonic rotation, its stability subset was rerun; the final receipt-preservation addition makes this 10 tests, all passed in 2.873 s. Python byte compilation passed for the new production/test modules; no separate typecheck is configured. Full historical regressions run once through the required GitHub workflow after publication rather than duplicating them locally.

## Final reference check and decision

The extended k scan (through k xi0=0.3) leaves the initial near-Tc crossing unchanged. Doubling depth cells from 64 to 128 lowers the crossing endpoints to 0.870376–0.891527 Bc(T). The 256-cell full scan times out at 134.067 s, after detecting a crossing between Qs=0.125 and 0.135. A 33.195 s warm-start probe then establishes positive determinant at Qs=0.1325; the retained full scan has negative determinant at 0.135 for the same k xi0=0.06. Its crossing endpoint fields are therefore **0.857876–0.868822 Bc(T)**. This is a bracket for that sampled mode, not the minimum over all modes. It approaches the approximately 0.851 reference but still lacks separate temperature, depth and k convergence. The response operator has not passed a complete independent reference qualification.

**Decision: continue with revised depth controls; do not claim the scientific goal complete.** The candidate stack signal survives the tested joint refinement, and laptop memory is not an observed feasibility barrier. However, the near-Tc reference demonstrates that a coarse depth grid can bias an instability threshold materially. More thickness points have lower information value than resolving that gate.

The cheapest next decisive test is a surface-refined near-Tc mesh and/or another depth level, reusing the retained converged profiles. It must distinguish residual discretization from the finite-T correction to the GL asymptote. Only after that passes should the matched low-temperature coating control and d=3 stack receive isolated depth, Matsubara, angular, domain and local k-minimization controls. Numerical changes must be reported separately; no rigorous bounds follow from two meshes. Independent interface/near-Tc multilayer validation and material/scattering sensitivity remain required before calling the model a Nb3Sn scientific answer.

The current evidence supports minute-scale representative computations on this laptop: coarse stack onset 22.0 s; refined scan 182.3 s before its imposed timeout; deepest bulk reference scan 134.1 s before timeout; warm local reference 33.2 s. It does not support a reliable total cost or date for the original fully validated goal. Extrapolating only arithmetic scaling to another depth level is a planning estimate, not proof that the remaining validation or material question will succeed. The next change should improve depth allocation and reuse solved states before increasing the run budget.

## Final accounting and verification

[Cost receipts](costs_003.json) retain hashes, stage timings, raw resource summaries and the phase ledger. Measured science stages total **961.991924 s (16.03 min)**, including the two independent uniform references. Add a conservative 150 s allowance for unreceipted development/prototypes and focused tests: **1,112 s charged**, leaving **88 s of the announced 1,200 s phase cap**. The original remainder is consumed: cumulative charged native time is **43,020.9638246228 s**, of which **1,020.9638246228 s** exceeds the original 42,000 s cap under this announced bounded extension. No old budget was reset, and the 88 s is not supplemented by another legacy remainder. Historical 11,357.646588292 s remains separate.

Maximum observed stage RSS was **197,836,800 bytes (188.67 MiB)**; every retained resource receipt reports zero swaps. This runner maximum can include compiler subprocesses and is not a claim that the numerical kernel alone used that much memory. The local warm probe peaked at 64,143,360 bytes. The 3 GiB policy ceiling was not approached; these lightweight jobs were measured rather than protected by a live RSS-kill wrapper. Stored checkpoint sources/results are under 1 MiB; no large input downloads or local package installations occurred. Brave, Docker and unrelated workloads were left alone. No scientific process remains running at this checkpoint.

The final ten-test stability subset passed in **2.873 s**, including all four RK trajectory/rotation combinations and stale receipt preservation; the earlier 17-test focused set passed in 3.500 s. Final byte compilation and `git diff --check` passed. Production `gfortran -O3 -Wall -Wextra -Werror` builds and the runtime-checked test build passed. No separate typecheck exists. Full repository CI status is recorded below.

Final reproduction review found the fixed warm probe could overwrite its existing receipt. It now checks ownership before importing or running the scientific path, matching the other runners. A regression uses a stale, unfinished old-schema receipt and verifies byte preservation. This guard enforces the established evidence-retention boundary; it does not alter numerical results.

## Published code verification

[GitHub CI run 46517740695](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46517740695) passed for numerical-code commit `b6d7052fd3bd0b4496e81ed9318084943e5d4575`: **1,188 tests in 214.821 s**, native compiler checks and committed moment replay all passed; job duration 4m24s. The final follow-up commit only records this result in documentation, with numerical sources and tests unchanged. Scientific reference/convergence acceptance remains open regardless of CI success.
