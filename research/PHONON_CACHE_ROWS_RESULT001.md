# Selected native rows: exact cache accepted, weak timing benefit

The bounded cache preserves every output bit in this selected material test.
It does **not** establish a useful full-study acceleration. Keep it separate
from the production solver pending a relevant cost profile.

## Evidence

Fresh original/cache/cache/original passes each evaluated the same16registered
Nb rows, with67940partners, both screened channels and direct/interpolated/TR
cases. All192 finite output doubles present; all four48double passes identical
byte-for-byte. Independent Python binary readback passes. First baseline bytes
also exactly match the previously accepted selected-field output after decimal
round-trip. Accepted closure599pins; source/input/output/receipt/watch checks
PASS. [Manifest](phonon_cache_rows001_manifest.json),
[recorded result](phonon_cache_rows001_result.json),
[prospective protocol](PHONON_CACHE_ROWS_PROTOCOL001.md).

| Pass | Mode | Row wall time, s | Cache hits | Cache misses |
|---|---|---:|---:|---:|
|1|baseline|0.853225|0|0|
|2|cache|0.773462|2561384|109912|
|3|cache|0.848379|2561384|109912|
|4|baseline|0.846941|0|0|

Mean baseline0.850083s; mean cache0.8109205s; ratio1.04829388.
Hit fraction95.88544%. Each cached pass makes109,912 native calls/function
rather than2,671,296, but the full row improves little. Second cached pass is
nearly indistinguishable from baseline here. Two passes provide no confidence
interval or robust general speed estimate. The ideal48.323metadata call ratio
was never a runtime forecast; finite-cache collisions also reduce reuse.

Guard PASS6.586027499753982s including fresh build, input loading, all four
passes and readback. Individual descendant peak54,427,648bytes(51.90625MiB);
sampled group48,185,344bytes(45.953125MiB), with2s sampling. Both forecasts and
hard caps met. Cache arrays2.75MiB; no matched RAM reduction measured.
Campaign guarded total25372.79639929332s /26100; remaining727.2036007066818s.
No live job/watcher. Brave, Docker and other studies were not modified.

Source50dab41 CI46215893930PASS; protocol/inputsc3f905f CI46215911574PASS.
Local452tests74.635sPASS,431PythoncompilePASS, moment_refinement/diffcheckPASS,
fresh native buildPASS. No separate configured typecheck; no source edits after
this gate. Fixtures and source-build checks are outside the solver ledger.

## Interpretation and next boundary

Verified: eliminating repeated phonon weights alone gives weak complete-row
benefit on this path. Inference: other work or cache overhead dominates; no
component timings were measured, so the cause is not yet established.

The selected row calls calc_Zsf directly, whereas the full-Z path already uses
a cached quadrature basis. Therefore this result neither proves nor excludes a
benefit in full Z. Do not spend remaining budget tuning table size on these
16rows. Next inspect/profile the actual full-Z cached-Coulomb path and test a
Z-only cache there if its measured fraction warrants it. Preserve summation
order and exact native comparisons. Admit a full-temperature rebuild only with
a measured bounded forecast and scientific acceptance path.

No new equilibrium, conditioned error, normalized physical response,2K/4K
result,1%uncertainty qualification or public full cold-start was achieved.
