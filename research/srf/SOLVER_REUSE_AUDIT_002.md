# Bounded solver-reuse audit — 30 November 2026

**Decision: use our qualified streaming CPU transport kernel, the published microscopic equations, and system LAPACK; do not port a GPU framework for this pilot.** This audit did not find a ready-to-run Mac solver for the required clean-substrate stability problem. It is not an exhaustive proof that no such code exists.

| Candidate | Evidence checked | Fit and decision |
|---|---|---|
| Kubo 2026 reference implementation | [Publisher's availability statement](https://journals.aps.org/prab/abstract/10.1103/2hv4-v8wf), [versioned supplementary equations](https://arxiv.org/html/2606.10420v3) | No publicly available supporting software/data; equations available. Reimplement the narrow half-space path; no author contact authorized or performed. |
| SuperConga | [Official scope](https://superconga.gitlab.io/superconga-doc/about.html), [pinned build file](https://gitlab.com/superconga/superconga/-/raw/81299835461788335572db7e26972070cf4e9e15/CMakeLists.txt), upstream README | Provides spatial Riccati, gap and electromagnetic self-consistency. Build alternatives are CUDA and HIP; CPU is listed as an outlook, with other backend values rejected. No native Apple GPU/CPU path in that build. Its published 2D mesoscopic setup also requires checking Fermi-surface/model conventions against the spherical bulk reference. A port is not the fastest demonstrated route. No dependency installation attempted. |
| usadel1; related diffusive solvers | [Author's scope](https://users.jyu.fi/~patavirt/usadel1/), reference self-consistency documentation; searches also identified usadelndsoc and prox1d | Useful dirty-limit methods; not a clean nonlocal substrate solver. Possible later coating/reference tools, not a replacement for Eilenberger transport. |
| Existing project transport and LAPACK | `transport_pilot.f90`, its independent controls, local `gfortran`, system Accelerate | Already qualified weak-field component on this Mac. Extend it only with half-space specular reflection, self-consistent gap/Maxwell residuals and a small Newton solve. Use LAPACK rather than writing dense algebra. |

Searches included Eilenberger solver/code, niobium superheating stability source code, and SuperConga hardware/Fermi-surface support. Current upstream source hashes, URLs and commit are in `solver_reuse_sources.json`. The pinned build file was fetched independently of mutable master. No upstream implementation was copied into the repository.

## Execution path and why extension is necessary

Existing path: prescribed periodic gap/momentum → stable Riccati trajectories → averaged current → independent weak-field kernel comparison. It has neither a physical half-space boundary nor nonlinear gap/Maxwell self-consistency. Consequently it cannot produce a finite-field Meissner branch or a stability limit.

New focused path: bulk BCS calibration → trial gap and momentum nodes → incoming trajectories from bulk → reflected outgoing trajectories → gap/current averages → gap and Maxwell residuals → Newton/LAPACK correction with line search → screening field from the surface derivative. Only depth arrays and a small dense Jacobian are retained. The normal-component sign pairing follows specular reflection; there is no independently imposed surface gap boundary condition.

The missing physics, rather than a performance bug, required this extension. A CUDA/HIP port or an unrelated dirty-limit adapter would add work while leaving essential model/stability questions open. Finite-k perturbation transport remains the next missing component.
