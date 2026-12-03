# Conservative-field comparison: refined Nb control and resource block

**Status: incomplete.** The refined clean-Nb bulk negative witness is computed. The approximately 540 mT multilayer wave envelope and doubled-scattering comparison have **not** run. Nothing here requalifies the previous 547.692 mT selected-mode state, establishes a global Bsh, or demonstrates a new enhancement. Milestone 2 stays frozen.

**Question and shortest path.** Before tuning another near-zero crossing, test a conservative multilayer state against both bulk materials over the refined sampled wave envelope. If it is positive, double the coating Born rate at matched field and repeat. The unchanged source-pinned bulk coating already has a negative witness at 504.017687 mT on the surface-width-matched mesh; repeating it would add no information. No approximately 540 mT state was found among the existing cell-study artifacts.

**New verified control.** At T/Tc=0.2, clean Nb, Qs=1.55, 48 depth cells matching the multilayer substrate and 16x32 angular quadrature, a fresh nonlinear solve gives **274.853475 mT**. The residual history is 43.2594502, .000152658, 1.31721e-8, below the unchanged 2e-8 tolerance. Interpolation supplies only the starting guess; both equilibrium and response are recomputed.

|Sector|Lowest eigenvalue|
|---|---:|
|Physical uniform mode|-.001413364725|
|Nonzero-wave k→0+ limit|-.001413382393|
|Explicit k xi_Nb=.00390625|-.001413238546|

The explicit mode has work-matrix asymmetry 4.37e-16, eigen residual 7.55e-15 and Ward defect 7.55e-15. This is a negative stability witness, **not** a converged first-loss threshold or global upper bound. The physical uniform and nonzero-wave limiting interface sectors remain distinct. The two later planned Nb wave probes were interrupted and are not inferred.

**Interruption and cost.** The process-group guard terminated only the owned study when macOS pressure changed from normal (1) to warning (2). Warning pressure persisted after the study stopped; its process-level source is not established here. Brave, VMs and unrelated workloads were untouched. Admission had followed normal-pressure observations spanning more than 120 seconds. The interrupted attempt charged **316.66 s wall time**, with a sampled peak process-group RSS of **597.16 MiB**. The terminating signal prevented a terminal CPU/swap report; these are unknown, not zero. This is a resource interruption, not a numerical failure. Previous budgets remain separately recorded.

**Ready next step.** The unexecuted protocol retains a further 5,083 s within a 5,400 s phase cap (no historical reset). It uses one worker and single BLAS threads. On normal-pressure admission it reuses the completed Nb witness, solves the 24/48-cell stack near 540 mT, checks physical zero wave, both k→0+ layer sectors and sixteen finite-wave probes up to k xi=4, then conditionally repeats at doubled Gamma with matched field and a corresponding bulk coating witness. The finite sampled envelope is not continuous-wave minimization; angular, frequency and domain sensitivity remain open. All other model parameters stay fixed; doubled Gamma halves nominal ell and does not assert a strict dirty limit or real-material accuracy.

**Reproduction.** `cell_conservative_interrupted.json` preserves the exact executed protocol, source pins, full computed modes, profiles and interruption receipt. `cell_conservative_plan.json` explicitly labels the revised exact protocol as unexecuted. Extract its `protocol_python` into a temporary Python file and run from this repository with `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`, after resource admission. This attempt used the existing Python 3.9.6 / NumPy 2.0.2 environment, no installation. Source hashes, positive geometry, solver tolerance, mode/Ward diagnostics and embedded protocol syntax were checked; the public PR records the repository gate.
