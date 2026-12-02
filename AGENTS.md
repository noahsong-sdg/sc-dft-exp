> **Coupled cell study: genuine sampled instability and both bulk controls now computed.** The 186.711 nm stack changes Nb finite-wave sign between 548.264 and 548.777 mT; bulk coating changes its sampled kξ=.5 sign between 478.563 and 504.289 mT. These are exploratory endpoint observations, not global Bsh or certified enhancement. Bare Nb reaches 274.929 mT versus the published ~288 mT reference: resolve this discrepancy before a wider sweep. Milestone 2 remains frozen. [Results, limitations and next decisive test](research/srf/COUPLED_CELLS.md).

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
