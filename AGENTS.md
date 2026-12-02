> **Current result: the coating comparison survives separate resolution checks.** The refined547.600 mT multilayer has seven positive sampled coating modes; bulk coating is unstable at 504.803 mT or below on the separately refined controls, leaving a tested 42.797 mT separation. Exact azimuthal folding roughly halves kernel cost without reducing quadrature resolution. This is not global Bsh or a validated material enhancement. Next: independent energy/interface qualification, continuous wave minimization and joint refinement before any thickness/ell sweep. Milestone2 stays frozen; no archival. [Evidence and critical path](research/srf/COATING_WAVES.md).

> **Cell-integrated Born response now passes the coating full-phase control.** Exact characteristics, shared Born/gap/current cell averages and cell/link Maxwell closure pass independent kernel/RK4/quadrature controls. At the withdrawn candidate, 12/20-cell pilots close every unforced phase row to ~1e−13 in 103.35 s / 95.3 MiB. The forced response remains nonzero and depth-sensitive: no accepted Bsh or enhancement. Next couple/requalify the clean-Nb substrate and both bulk thresholds; Milestone 2 stays frozen. [Implementation, evidence and next step](research/srf/CELLS.md).

# Current milestone directive — 1 December 2026

Milestone 2 is frozen at78d90bd with scientific acceptance open. Do not add
continuation, admission or branch-classification scripts. Milestone 3 status:
the Born implementation and independent kernel controls exist, but the original
coating near-null fails its omitted interior phase equation. Replace/qualify the
full discrete response before any further thickness retune or sweep; a small
boundary residual or improved homogeneous stencil is insufficient. Preserve all prior evidence; no pre-SRF archival is authorized by freezing.

# Active mandate

The user authorized the 30 November 2026 scientific pivot and execution. Read CAMPAIGN_STATE.md, research/SRF_RESEARCH_PLAN.md, PROJECT_SPEC.md and research/TWO_WEEK_ACCEPTANCE.md. The active objective is low-temperature coupled Nb3Sn–insulator–clean-Nb magnetic stability on this Mac. Old SCDFT campaign records are historical; do not resume them automatically or reset their budgets. TWO_WEEK_GOAL_PROMPT.md is the reusable execution prompt, not a scheduler.

Separate verified evidence from inference. Trace execution paths and root causes
before code changes. Make the smallest coherent fix; preserve unrelated work.
Add meaningful regression tests for bugs, including stale data when relevant.
Run narrow checks during iteration and required build/typecheck at final gate.
Report exact checks. Keep PRs single-purpose and under 700 non-test code lines.
Do not delegate to subagents unless explicitly authorized. No outreach or paid
compute. Relevant public progress publication is authorized, subject to privacy
and redistribution rights. Follow the project spec rather than expanding scope.
