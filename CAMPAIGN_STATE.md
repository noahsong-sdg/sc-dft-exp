# Current inquiry state — 7 December 2026

Canonical plan: [research/INQUIRY_PLAN.md](research/INQUIRY_PLAN.md). Original evidence and historical ledgers remain intact.

## Verified

- [Exact reuse and full-rule cost](research/srf/EXACT_REUSE.md): representative calculation207→58s with identical compared arrays; full68-node/64-cell/24×48-angle shared seven-finite-wave replay32.98min,129MiB peak RSS. Uniform and existing kxi0=.125 results reproduced exactly. All seven sampled modes positive at Qs1.76, B242.029947mT. Not global Bsh.
- [Matched spatial controls](research/srf/MATCHED_WIDTH_CONTROLS.md): clean/ell1 uniform-fold estimates275.092752/242.129145mT at T/Tc=.2; contrast32.963607mT versus32.739986mT at32cells. Observed sensitivity, not a continuum bound.
- Public plan/exact-reuse source4987ce61, PR26; full CI passed1,330tests (10skips), required native fixtures and moment replay. Near-Tc quantitative mode convergence and the original coupled coating goal remain open.

## Active execution

Deliverable A's complete-rule cost gate passes. Deliverable B now has a completed [near-collapse comparison](research/srf/NB_FIRST_LOSS.md): T/Tc=.2, ell/xi0=1, Qs=1.783, 64 cells, 16×32 angles and the full frequency rule. Background residual8.87e-14, B242.129264mT; uniform lowest eigenvalue+2.74800e-5. Finite kxi0=.03125,.125,.5 give+2.85119e-5,+4.49989e-5,+4.87425e-4. All sampled modes are positive and the uniform mode is lower; no sampled preemption at this state. This is not a global first-loss bracket or angular/continuum qualification. The next decisive work is the planned qualification/bracket, then the contrasting temperature anchor if justified. The near-Tc GL sampled field split is only~20ppm; do not burn the campaign certifying it.

[Memory diagnosis/reclamation](research/srf/inquiry_memory_reclaim.json): gracefully stopped a verified idle OrbStack service, reclaiming roughly1GiB; no data/configuration deletion. Unrelated GPU render batches caused observed much larger surges and finished naturally. Brave and unrelated work were untouched. The completed background/response cost14.95/8.63min, about119/121MiB peak group RSS. Two additional pressure-interrupted attempts are preserved and charged. The existing guard and120s normal-pressure admission remain unchanged; renewed renders can still interrupt computation.

[Allocation](research/srf/inquiry_allocation.json):24h ceiling, A1h/B8h/C10h/D5h; historical balances unchanged. New charges5924.84s including failures; remaining80475.16s (22.35h). One heavy worker/BLAS thread, existing memory-pressure guard and sub55min command cap. Recorded job receipts determine current spend. No numerical worker remains running after this screen.
