> **Updated result: the substrate instability survives finer-grid testing; the alleged Nb reference mismatch is withdrawn.** At Qs=10.65 the refined stack has B=549.118 mT and a negative finite-wave Nb mode; the earlier refined547.600 mT state is positive. The reference figure uses Bc(T), giving our Nb result1.436713 Bc(T), consistent with its~1.44 scale. Four separated Nb controls are complete. Next: coating wave minimization and matched bulk resolution. No accepted global Bsh or material enhancement; Milestone 2 remains frozen. [Evidence and corrected critical path](research/srf/REFERENCE_CONTROLS.md).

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
