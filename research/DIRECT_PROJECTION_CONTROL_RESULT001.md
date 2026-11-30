# Direct retained-kernel projection control001

Direct formation restores tight enclosures for the tested late direction58. Two retained native columns cover every output state individually: L0 has67940 outputs and R0 (global66867) has66867 outputs. This is two input columns, not complete operator coverage.

| Input | Qualified direct interval | Width upper |
|---|---|---:|
| L0 | [−0.003961879030498760, −0.003961879030497921] | 8.386862075061954e−16 |
| R0 | [+0.0032724874884883636, +0.0032724874884891347] | 7.708316471650387e−16 |

Both exclude zero and intersect the previous marginal-box enclosures. Those previous widths were3230.781852017565 and4448.862567403581 respectively. The enormous width reduction describes these two arithmetic enclosures; it is not a speedup, physical error estimate or full-space result.

Root cause: computing S^T times separately enclosed U^T A sums multiplies their independent uncertainties by large late transform coefficients. Forming the qualified stored U*S first preserves the cancellations inside each basis entry, then contracts it with A. In plain terms, cancel the large terms before assigning separate error bars. This reordering directly addresses the demonstrated source of uncertainty without changing the target stored-kernel operator or replacing the basis.

Primary algorithm streams the already qualified formed-basis intervals and retained correct kernel plane, reconstructs native A, encloses its exact stored-kernel normalization using the existing uniform entry_error premise, and sums exact rational four-corner products. Separate dyadic integer accumulation agrees. Native maximum equality and all3818 before/after input identities pass. The parent formation has its previously declared partial independent source-entry controls, not a fresh independent reconstruction of every basis entry.

Independent validation002 reconstructs A through exact rational -K*w/(1+Z), with true weight w bounded by what/(1+epsilon) and what/(1-epsilon). It rounds each entry outward and verifies containment in the primary normalization bounds; independent sign-based product endpoints and complete sums fit the primary final intervals. This shares the accepted formed-basis parent and weight-error premise. All36 signed/zero/crossing product regression cases pass.

Validation001 was rejected after review found a reversed upper endpoint for negative basis/negative A lower endpoint. Although its terminal assertions passed, that branch could underbound. The primary four-corner code was unaffected. The smallest fix corrects the branch and regression-checks every sign quadrant; no production library/refactor/fallback was needed. Preserve its output as direct_projection_control001_validation_rejected001.json; accept only validation_v2.json. The corrected upper endpoint differs in the R interval's last bits.

Costs (extra unguarded saved-data work): primary12.40s/63881216B peakRSS; rejected validation10.57s/63111168B; corrected validation10.89s/64536576B. Zero swaps in all three. No physical kernels or native helpers ran, and the346-receipt guarded total remains41616.82373191463s/cap42000, leaving383.1762680853717s. Public prospective recipe/manifest bytes matched before each execution. All own handles26057/23126/10460 terminal0. Brave/Docker/OrbStack untouched.

Feasibility boundary: native-joint-full-001's persisted summary reports524.911374s kernel CPU and415.174413s contraction CPU; its whole guard was991.452137s. Those are historical observations, not predictions or a lower bound for a different implementation. A full native rebuild using that unchanged route does not have a supported forecast inside the remaining383.176268s. Reusing retained columns proves the arithmetic remedy works locally; it does not authorize a full regeneration, budget increase, extrapolated timings or an operator certificate.

Next: investigate whether the full58 span can be assessed using existing complete data before any direct-projection regeneration. If accurate new contractions are necessary, propose a prospective cost/value decision with kernel regeneration, controls and acceptance costs included. Positive Gram and these two projections alone do not qualify an inverse, gap error radius or response. Actual current/functional/temperature/grid/reference/public reproduction gates remain open.

Checks: two complete-column exact sums and integer controls PASS; independent exact normalization/signed endpoint replay PASS;36 regressions PASS;3818 identity checks before/after PASS; git diff --check PASS. Production source unchanged from b7298cd/CI46429703286; full1092-test gate not repeated for data/docs. Scientific goal remains active/incomplete.
