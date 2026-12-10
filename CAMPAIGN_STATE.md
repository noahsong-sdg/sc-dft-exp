# Current inquiry state — 7 December 2026

Canonical plan: [research/INQUIRY_PLAN.md](research/INQUIRY_PLAN.md). Original evidence ([research/srf/EVIDENCE.md](research/srf/EVIDENCE.md)) and historical ledgers ([research/archive/RESEARCH_LEDGER.md](research/archive/RESEARCH_LEDGER.md)) remain intact. The original two-week planning horizon began 27 November 2026 at 16:33:55 UTC and ends 11 December at 16:33:55 UTC; the 30 November pivot and 6 December inquiry plan do not restart that clock or reset historical budgets.

## Verified

- [Exact reuse and full-rule cost](research/srf/EXACT_REUSE.md): representative calculation 207→58 s with identical compared arrays; full 68-node/64-cell/24×48-angle shared seven-finite-wave replay 32.98 min, 129 MiB peak RSS. Uniform and existing kxi0 = 0.125 results reproduced exactly. All seven sampled modes positive at Qs 1.76, B 242.029947 mT. Not global Bsh.
- [Matched spatial controls](research/srf/MATCHED_WIDTH_CONTROLS.md): clean/ell1 uniform-fold estimates 275.092752/242.129145 mT at T/Tc = 0.2; contrast 32.963607 mT versus 32.739986 mT at 32 cells. Observed sensitivity, not a continuum bound.
- Public plan/exact-reuse source 4987ce61, PR 26; full CI passed 1,330 tests (10 skips), required native fixtures and moment replay. Near-Tc quantitative mode convergence and the original coupled coating goal remain open.

## Active execution

Deliverable A's complete-rule cost gate passes. [Deliverable B angular/crossing result](research/srf/NB_FIRST_LOSS.md): at T/Tc = 0.2, ell/xi0 = 1, 64 cells, full 68-node frequency rule, the three-wave result survives 16×32→24×48 angles (eigenvalue changes ≤ 0.104%; observed sensitivity, not error bound). Uniform signs +2.74515e-5 at Qs 1.783 and −1.31414e-5 at 1.784 bracket a uniform zero; fields 242.129227942/242.129290384 mT do not bound Bsh because the field turns inside the interval.

All seven finite waves kxi0 = 0.00390625, 0.03125, 0.125, 0.5, 1, 2, 4 remain positive at the lower endpoint. Uniform stays below the two closest long waves at both endpoints; no sampled ordering reversal. This favors a uniform-limited sampled sector, not a certified continuous global minimum or resolved ordering of nearly coincident roots. Move to the planned contrasting-temperature/reference comparison rather than finer Qs refinement here. Independent physical/continuum qualification and the original coating question remain open.

The background pair/seven-wave/upper response cost 43.71/35.84/17.71 min, peak group RSS ≤ 131.94 MiB. One initial 11.18 min attempt was stopped during an unrelated render surge and is preserved/charged. The retry and response jobs passed the unchanged guard and 120 s normal-pressure admission. Brave and unrelated work were untouched; no new source or continuation/admission scripts. Prior [memory reclamation](research/srf/inquiry_memory_reclaim.json) remains reversible and cannot prevent future unrelated render pressure.

[Allocation](research/srf/inquiry_allocation.json): 24 h ceiling, A 1 h / B 8 h / C 10 h / D 5 h; historical balances unchanged. New charges 12431.97 s including failures; remaining 73968.03 s (20.55 h). One worker/BLAS thread, existing guard and sub-55 min command cap. Receipts determine actual spend. No numerical worker remains running after this result.
