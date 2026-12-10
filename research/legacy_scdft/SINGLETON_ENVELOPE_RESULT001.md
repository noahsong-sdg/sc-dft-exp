# Conditional singleton response envelope001

The large separate normal-state singleton totals do not imply a large stored superconducting-minus-normal singleton response. Analytic thermal bounds and complete rational accumulation bound the latter uniformly in a declared gap neighborhood. This resolves a prioritization question, not gap existence, continuum error or physical validation.

All12288 singleton entries pergrid are outside cached bands6/7. Their minimum |xi| values are0.02746698894735289/0.03618931172011575Ry, comfortably nonzero for this theorem's domain. Their largest stored gap magnitudes are0.00017495974356890914/0.00015377993578702203Ry. Actual matched2K context, signed native weights/derivatives and assignments are pinned; no gap interpolation or changed temperature.

## Analytic result

For x=|xi|>0,E=sqrt(x²+g²),beta>0, the corrected thermal coefficients satisfy

    0<=T<=beta*min(1,4*exp(-beta*x)),
    |H|<=2*g²/x²+8*exp(-beta*x).

Proof: sech² decays for positive arguments. tanh(u)/u decreases because tanh(u)-u*sech²(u) starts at0 and has nonnegative derivative2u*sech²(u)*tanh(u). Therefore H has the sign of xi; tanh(beta*x/2)<=1 and tanh(beta*E/2)>=1-2exp(-beta*E) imply |H|<=4[1-x/E+2exp(-beta*x)]. Finally1-(1+y)^(-1/2)<=y/2 for y>=0. No evaluated transcendental function supplies the envelope.

If EVERY singleton obeys |g-g0|<=r, substitute |g|<=|g0|+r and apply the triangle inequality to its exact stored response weight/velocity/curvature. The full absolute response is bounded by A+B*r+C*r², with nonnegative outward coefficient endpoints:

| Coefficient | Grid1 | Grid2 |
|---|---:|---:|
|A|6.555404248748652e−9|8.531352516470338e−9|
|B|0.00013159638444692806|0.0001838544078144497|
|C|0.6927169111783725|1.0176329347564674|

Each term is computed as an exact rational, rounded UP individually, summed exactly as dyadic rationals, then the coefficient is rounded UP. For t>=0, exp(-t)<=2^-floor(t); clipping that exponent at1075 only weakens the positive upper bound, never drops a tail as zero. This prevents huge denominator growth while retaining outwardness.

## What the bounds say

| CONDITIONAL r,Ry | Absolute response upper, grid1 | Absolute response upper, grid2 |
|---|---:|---:|
|0 (stored gaps)|6.555404248748652e−9|8.531352516470338e−9|
|2.89675178658963e−8 (earlier illustrative solver target)|6.5592168506368065e−9|8.536679176226615e−9|
|0.0001|2.6642211805225187e−8|3.709312264547999e−8|
|0.001|8.308686998740493e−7|1.2100186950873876e−6|
|0.004|1.1616411520890422e−5|1.702607593987775e−5|

At r0 the envelopes are0.000073833%/0.000096107% of the fixed-state full diagnostic. Even the broad CONDITIONAL r0.004 witness is0.130835%/0.191801%, below the illustrative quarterpercent allocation on both grids. The signed stored singleton responses2.1657235863092122e−9/5.149697221363414e−9 and absolute term sums6.5554001120089866e−9/8.53133713904455e−9 fit their r0 bounds.

No root is certified in ANY of these neighborhoods. A small residual cannot supply r. This bounds the VALUE of the stored singleton functional inside a supplied neighborhood, not its change alone, unknown true/finer-grid curvature or interpolation error, omitted states, physical vertices or the rest of the observable. Bounding a discrete contribution does not prove an uncomputed continuum contribution is small.

Decision: do not regenerate singleton derivatives solely because their separate normal-state sums are large. Their stored subtracted contribution already has a strong analytic smallness envelope over a much looser gap neighborhood than the resolved-band response requires. Keep singleton terms in the calculation and preserve their uncertainties; focus next conditioning effort on resolved bands/the complete operator. A future independent material reference must still state its discrete-versus-continuum measure and derivative assumptions.

## Verification and cost

Primary streamed assignment arrays:10.16s/49119232B peakRSS (~46.84MiB),zero swaps. Independent strict existing assignment reader/factored coefficient replay:9.17s/105988096B (~101.08MiB),zero swaps. The independent reader temporarily materializes Python tuples; its128MiB forecast was met.4724identities check unchanged before/after. All six coefficient endpoints and every recorded scenario match exactly with an independent upward rounder; four directed-rounding boundary controls include half the minimum subnormal and an above-exact-integer value. The additional r0.004 exact polynomial inequalities pass. Primary fixed-state signed totals match accepted32fourth diagnostic within1e−14 absolute. Shared compact gap loader/context and analytic premises are explicit; no independent new gap solve is implied.

Public prospective recipe/manifest bytes matched before execution. Sourceunchanged from b7298cd/CI46429703286; no full1092-test source gate repeated for data/docs. git diff --check PASS. All handles46510/19704terminal0, no liveowned job. No native helper, physical kernel, guard receipt or cap increase:346guardedreceipts/41616.82373191463s/cap42000,383.1762680853717s remaining. All saved analysis/model/publication costs are extra. Brave/Docker/OrbStack untouched.

Reliable physical response/fullcampaign remains incomplete: actual equilibrium neighborhood,4K, resolved quadrature/derivative/kernel errors, current approximation/matched reference and public reproduction remain open.
