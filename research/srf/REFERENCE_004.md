# Surface-grid and independent GL controls — 30 November 2026

**Substantive result:** the original near-Tc discrepancy is greatly reduced by placing depth nodes near the surface. The microscopic sampled-mode crossing is now **0.8521–0.8549 Bc(T)**, overlapping an independent finite-kappa GL calculation's **0.8515–0.8535** interval. This supports continuing to the matched low-temperature stack/control test. It does not validate the previous 13–14% enhancement, establish an error bound, or complete the scientific goal.

## Question, cheapest test and evidence

Could the long screening domain and a poorly resolved surface explain the high near-Tc crossing? Repeating a full 256/512-cell branch scan would cost much more than reusing the saved 128-cell profile and changing only the distribution of its nodes. The control kept T/Tc=0.98, kappa0, length=1120 xi0, 8/8 angular nodes and 16 frequencies fixed, changing exponential mesh grading from 3 to 6. The first cell shrinks from 1.39163 to 0.133564 xi0. Converged states are interpolated only for initialization, then solved self-consistently. Stop on nonconvergence, nonfinite response or the 55-second stage alarm; a 15-second limit applies to the independent GL calculation. No broad kernel or thickness sweep was admitted.

| Control | Result | Actual wall |
|---|---|---:|
| Surface mesh, 128 cells | At Qs=0.1325: 0.85769190 Bc(T); k xi0=0.08 has crossed, while 0.04/0.06 have not | 13.984 s |
| Frequency 16→32, same mesh and temperature | Field at Qs=0.1325 changes +0.01193%; the same sampled signs persist | 26.498 s |
| GL-scaled temperature 0.98→0.99 Tc | Matched scaled-Q field changes about -0.160%; no crossing yet at either tested point | 13.916 s |
| Local root refinement, k xi0=0.08 | Positive at Qs=0.13125, negative at 0.131875; fields 0.85211–0.85491 Bc(T) | 10.975 s |
| Independent GL, 96→192 cells | Sampled minimum 0.85159–0.85358 → 0.85148–0.85347 Bc(T) | 0.272 s total |

The surface-focused 128-cell fields differ from the old 256-cell grading-3 fields by only approximately -0.020% at the same Qs; this is a profile-field comparison, not a bound on the stability threshold. Grading also changes interior spacing, so it does not isolate a single boundary stencil. The temperature control scales domain, momenta and wave number with the usual near-Tc length scale to hold the GL mesh and perturbation coordinates fixed. It does not independently bound temperature error in the full microscopic threshold. At 0.99 Tc both tested points remained positive: there is **no measured 0.99-Tc instability threshold** in these receipts.

## Independent reference and remaining uncertainty

`gl_reference.py` implements the GL free energy and its zero-mode quadratic form from [Transtrum, Catelani and Sethna, PRB 83, 094505](https://doi.org/10.1103/PhysRevB.83.094505), Eqs. (2), (6–7) and Appendix B1. It uses linear finite-element gradient energies and lumped local potentials, eliminates the normal perturbation algebraically at zero eigenvalue and applies natural surface conditions. This physics/discretization path does not call Riccati transport. It shares the generic Newton routine and NumPy linear algebra with the main solver; it is not a wholly independent software stack.

GL lengths are lambda, momentum is xi_GL times physical phase gradient and fields are Bc(T). The matched kappa_GL is 26.578125. Five finite wave numbers 6,8,10,12,14 and a six-step Qs bisection were used. The two meshes give the same Qs bracket at sampled minimizing k=10/12; the field endpoints move about 0.013%. The reference approximant 0.85102 is therefore close to the direct GL result at this kappa, but its asymptotic form alone was insufficient for qualification. Tests separately cover zero-field BCS-independent GL bulk, weak-field London normalization, the analytic large-kappa field scale, positive weak-field Hessian and the variational gradient energy.

Interval overlap is an observed consistency check, not proof of converged equality. Microscopic angular, depth, temperature and k convergence remain separate requirements. The low-temperature coating and stack still need matched surface-grid controls; the old enhancement has not been recomputed here. No material-level, strong-coupling, dirty-film or RF conclusion is drawn.

## Prepared low-temperature execution path

The next controlled comparison needs fine spacing at both coating faces and at the substrate surface. A trace found that `Stack.assemble` omitted explicit coordinates from its transport calls, which reconstruct uniform nodes by default. That was consistent with the previously supported uniform stack. Changing only its Maxwell mesh would instead solve transport and screening on different meshes. In simple terms, the two parts would disagree about where the states are located.

The focused change passes each owned layer mesh into transport and builds the initial screening seed on those same nodes. Optional film grading clusters both specular faces; substrate grading uses the existing half-space mesh. Defaults remain uniform. This reuses qualified arbitrary-node transport rather than introducing remeshing or another solver. Regression checks include uniform reproduction of the published d=3 weak-field value, finite-difference stack Jacobians on uniform and graded meshes, both interface/phase blocks and existing reflected-trajectory derivatives. The first editing attempt removed a still-used local node-count alias; tests caught two `NameError`s, corrected to `self.nc` before publication. The failure is retained in checks_004.txt.

**Concrete next computation, pending budget:** use the retained coarse critical profile to initialize the d=3 stack on the new mesh, and the retained bulk-coating critical profile to initialize its matched surface mesh. First test only the old bracket endpoints and nearby winning modes; widen/refine only if the sign or candidate advantage changes. Estimate 1–3 minutes per control from previous refined pilots, with uncertainty; cap the proposed extension at 600 seconds total, one scientific job at a time. Measure each stage and retain failures. This is not permission to run beyond the current ledger.

## Reproduction and cost

From the repository root, with existing gfortran and Python/NumPy:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/surface_grid_probe.py --case surface
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/surface_grid_probe.py --case frequency
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/surface_grid_probe.py --case temperature
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/surface_grid_probe.py --case root
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/gl_reference.py
```

Existing output receipts are refused; use a clean copy with those outputs moved aside. Frequency, temperature and root controls require the committed surface receipt; surface requires checkpoint 003's depth receipt. SHA-256 input/source identities and full solved profiles are retained. Earlier producer versions are preserved in git history; the layer-coordinate patch came after these reference calculations and does not change their half-space path.

[Costs](costs_004.json): measured science **65.644773 s**, plus a conservative 18-second development/test allowance, gives **84 s charged**. Including checkpoint 003, **1,196 / 1,200 s** are charged; **4 seconds remain**. Cumulative native charge is **43,104.9638246228 s**; historical accounting is retained. Peak stage RSS **194,330,624 bytes (185.33 MiB)**, all zero swaps. No local packages installed or unrelated processes controlled. No scientific process remains running.

Final focused checks: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -W error -m unittest research/test_srf_gl_reference.py research/test_srf_stability.py -v` — **15 passed in 3.351 s**. Runtime-checked native test build and production `gfortran -O3 -Wall -Wextra -Werror` build passed. Python byte compilation and `git diff --check` passed; no separate typecheck exists. Required full CI follows publication; scientific acceptance remains separate.

## Full code verification

[CI run 46520602672](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46520602672) passed for code commit `f09e38c2aedb0fb88c2768f0d172c27ded14f979`: **1,193 tests in 186.948 s**, native compiler checks and committed moment replay passed. Job duration3m48s. Final follow-up edits only record verification, redact local checkout paths in the test transcript and clarify historical ledger wording; numerical sources and tests are unchanged. This verifies software checks, not the full physical goal.
