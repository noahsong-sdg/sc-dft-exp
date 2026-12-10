# Full-basis saved-projection screen001

All 348 rows (six declared input columns, 58 opposite-side output directions each) passed an independent exact signed-endpoint replay, exact Cauchy square inequality, and intersection check. Shared source readers qualify the original G boxes; the replay independently checks their transformation, not the native entries themselves. Before/after pinned identities matched.

The full116-direction Gram is positive, but this does not preserve accuracy when transforming independently enclosed original projections. Late transform coefficients magnify marginal-box uncertainty; the cancellations available in the original stored factors are lost in these boxes. This is a numerical enclosure limitation, not evidence of a large true projection or physical instability.

| Input side/index | Direction58 box width | Cauchy absolute cap |
|---|---:|---:|
| L/0 | 3230 (rounded) | 0.0103 |
| L/33433 | 1.89 | 0.0000126 |
| L/66866 | 1260 (rounded) | 0.00439 |
| R/66867 | 4450 (rounded) | 0.00998 |
| R/100837 | 4460 (rounded) | 0.0100 |
| R/134806 | 2040 (rounded) | 0.00344 |

Exact values are in projection_screen001_result.json. Directions56–58 retain zero in every sampled intersection. Direction49 retains a nonzero sign in each of these six columns. Cauchy intersection is justified by the qualified direct Gram diagonal, matching column-square upper bound, and true derivative interval; it cannot recover a sign here. Six columns establish neither full-space norm bounds nor failure of every possible enclosure.

Decision: do not launch a blind full116 moment pass using these marginal boxes. First determine whether a complete bound can tolerate unsigned late projections or whether accurate direct transformed projections can be obtained within the remaining budget. The96-family obstruction remains unchanged. No new producer, model change, cap increase, root certificate, or physical response is admitted by this screen.

Costs: producer9.88s/54083584B peakRSS; independent replay9.25s/58966016B peakRSS; zero swaps in both timed processes. These are additional unguarded costs, not free work. No physical kernels or native helper calls. Guarded ledger remains346 receipts/41616.82373191463s of42000s;383.1762680853717s remain. Brave, Docker, OrbStack and unrelated work were untouched.

Validation:348 exact rows PASS; pin checks before/after PASS; public prospective recipe byte comparisons PASS before execution. No production source changed from qualified b7298cd/CI46429703286, so the1092-test source gate was not repeated for this data/report publication. git diff --check PASS. Scientific objective remains incomplete.
