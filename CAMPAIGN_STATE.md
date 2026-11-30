> **Checkpoint 002 — 30 November:** nonlinear bare-Nb screening profiles converge; refined fixed-Qs field 1.37934 Bc(0) = 1.44161 Bc(T), consistent with the reference's plotted scale. No independently qualified instability threshold yet. Reuse audit found no ready-to-run Mac clean-substrate stability solver. Twelve solves: 124.454 s; conservatively charged 132 s; retained allowance now 91.0361753772 s. Details: research/srf/MEISSNER_002.md.

> **Executed 30 November:** [transport qualification 001](research/srf/TRANSPORT_QUALIFICATION_001.md) passes the tested independent controls. Five-run pilot: 64.512 s, 1.734 MiB maximum numerical-process RSS, zero swaps. Continue to nonlinear bare-Nb reproduction; no stability or coating result yet. Conservatively charged 70 s; retained allowance now 223.0361753772 s.

# Current campaign state — 30 November 2026

## Authorized direction

Execute the [low-temperature clean-substrate multilayer stability plan](research/SRF_RESEARCH_PLAN.md). Rewrite the active project direction first, then perform a bounded reproduction pilot. The old SCDFT campaign is parked unfinished; its complete previous state is [archived](research/archive/20261130_PRE_SRF_CAMPAIGN_STATE.md).

## Current evidence and next gate

Prior art identifies a specific low-temperature nonlocal clean-substrate multilayer gap. Nonlinear half-space gap/Maxwell profiles are implemented; the coupled finite-k stability operator is not. A previous fixed-profile Riccati microbenchmark demonstrated only cheap transport updates, not self-consistency or stability.

Periodic weak-field transport and exploratory nonlinear profiles have passed their stated controls. Next: implement linearized transport and qualify k=0/finite-k stability against the reference. Follow the staged acceptance gates; do not jump to a thickness sweep.

## Resources

Single-threaded, modest-memory pilots only. Preserve unrelated workloads and Brave. The native ledger remains 41,706.9638246228 / 42,000 s before this direction's measured pilots; no reset. Record pilot costs and the remaining allowance below. No claim of a running background job is implied by this document.
