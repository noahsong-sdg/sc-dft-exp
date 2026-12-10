# Current inquiry state — 10 December 2026

## Latest decision: intermediate-temperature test complete

[The matched .6Tc calculation](research/srf/INTERMEDIATE_TEMPERATURE.md) gives clean/scattered provisional uniform folds171.476/150.348mT, versus GL168.299/147.145mT. Their scattering contrasts differ by only-0.0263mT. Four sampled finite waves are positive at the scattered near-fold state; four are positive at the saved clean lower state. No sampled preemption or substantial new impurity effect was demonstrated; continuous-k/global stability is unqualified. **Do not launch the broad mechanism map.** Retain the narrower benchmark conditionally on independent novelty/usefulness and physical validation. Original coating/global/continuum goals remain open.

Five guarded scientific jobs pass,76.19min numerical wall,114.20MiB sampled group peak;9 focused driver regressions and source/closure/arithmetic audit pass. Initial20–40min forecast was exceeded,90min cap respected. No solver remains; Brave and unrelated work were untouched. This completed test supersedes the older intermediate-temperature next-step text below. Raw data and exact aggregation protocol: [comparison](research/srf/inquiry_t06_comparison.json).

Canonical plan: [research/INQUIRY_PLAN.md](research/INQUIRY_PLAN.md). Original evidence ([research/srf/EVIDENCE.md](research/srf/EVIDENCE.md)) and historical ledgers ([research/archive/RESEARCH_LEDGER.md](research/archive/RESEARCH_LEDGER.md)) remain intact. The original two-week planning horizon began 27 November 2026 at 16:33:55 UTC and ends 11 December at 16:33:55 UTC; the 30 November pivot and 6 December inquiry plan do not restart that clock or reset historical budgets.

## Verified

- [Exact reuse and full-rule cost](research/srf/EXACT_REUSE.md): representative calculation 207→58 s with identical compared arrays; full 68-node/64-cell/24×48-angle shared seven-finite-wave replay 32.98 min, 129 MiB peak RSS. Uniform and existing kxi0 = 0.125 results reproduced exactly. All seven sampled modes positive at Qs 1.76, B 242.029947 mT. Not global Bsh.
- [Matched spatial controls](research/srf/MATCHED_WIDTH_CONTROLS.md): clean/ell1 uniform-fold estimates 275.092752/242.129145 mT at T/Tc = 0.2; contrast 32.963607 mT versus 32.739986 mT at 32 cells. Observed sensitivity, not a continuum bound.
- Public plan/exact-reuse source 4987ce61, PR 26; full CI passed 1,330 tests (10 skips), required native fixtures and moment replay. Near-Tc quantitative mode convergence and the original coupled coating goal remain open.

## Active decision: revise the contribution thesis

[The completed approximation comparison](research/srf/APPROXIMATION_COMPARISON.md) reuses existing backgrounds and their recorded controls rather than rerunning low-T backgrounds. At T/Tc=.2, large-kappa local Born thresholds159.037/158.121mT predict0.916mT suppression, versus the existing finite-kappa uniform-fold32.964mT suppression. However, impurity-adjusted GL extrapolation predicts265.777/232.370mT and33.407mT suppression: only0.443mT different in contrast, against observed nonlocal32->64-grid contrast sensitivity0.224mT. The9.315/9.759mT absolute deficits are provisional, not a physical discovery or a validated error bound.

Do not promote the suppression curve alone as a novel mechanism. Qualify clean-reference conventions and the decisive finite-kappa fields, then use one matched intermediate-temperature clean/ell1 comparison against GL to determine whether a consequential deviation remains. No broad map/manuscript expansion now. Twelve refined local reference cases at .2/.6/.9 completed; **no new nonlocal temperature states** were computed. The original coating goal, continuous-k/global stability and continuum qualification remain open.

The numerical campaign took52.77s including one failed reference attempt, with individual peak RSS47.98MiB. The failure exposed high-frequency roundoff in the analytic reference stopping test; a spacing-aware equation-specific fix and regression are included. The guard is unchanged and the production Born transport is unchanged. Final verification passes168 active SRF tests including native fixtures and the required moment replay ([receipt](research/srf/inquiry_comparison_verification.json)). All failures are retained. Guarded allocation charges now12584.97s, leaving73815.03s (20.50h); implementation checks do not supply scientific acceptance.

## Retained near-collapse anchor

Deliverable A's complete-rule cost gate passes. [Deliverable B angular/crossing result](research/srf/NB_FIRST_LOSS.md): at T/Tc = 0.2, ell/xi0 = 1, 64 cells, full 68-node frequency rule, the three-wave result survives 16×32→24×48 angles (eigenvalue changes ≤ 0.104%; observed sensitivity, not error bound). Uniform signs +2.74515e-5 at Qs 1.783 and −1.31414e-5 at 1.784 bracket a uniform zero; fields 242.129227942/242.129290384 mT do not bound Bsh because the field turns inside the interval.

All seven finite waves kxi0 = 0.00390625, 0.03125, 0.125, 0.5, 1, 2, 4 remain positive at the lower endpoint. Uniform stays below the two closest long waves at both endpoints; no sampled ordering reversal. This favors a uniform-limited sampled sector, not a certified continuous global minimum or resolved ordering of nearly coincident roots. Move to the planned contrasting-temperature/reference comparison rather than finer Qs refinement here. Independent physical/continuum qualification and the original coating question remain open.

The background pair/seven-wave/upper response cost 43.71/35.84/17.71 min, peak group RSS ≤ 131.94 MiB. One initial 11.18 min attempt was stopped during an unrelated render surge and is preserved/charged. The retry and response jobs passed the unchanged guard and 120 s normal-pressure admission. Brave and unrelated work were untouched; no new source or continuation/admission scripts. Prior [memory reclamation](research/srf/inquiry_memory_reclaim.json) remains reversible and cannot prevent future unrelated render pressure.

[Allocation](research/srf/inquiry_allocation.json): 24h prospective ceiling and all historical balances preserved. See the machine-readable ledger for current charges, including failures and final verification. One worker/BLAS thread, unchanged host guard, normal-pressure admission and sub-55min commands. No numerical worker is promised after this campaign returns.
