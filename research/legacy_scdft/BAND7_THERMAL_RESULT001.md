# Complete band7 thermal reconstruction001 — accepted

Gap-first interpolation does not resolve the paired-grid discrepancy in the
complete band7 thermal term of the frozen8.05K rank51 state. This extends the
single-energy observation to the full original100-energy grid, with complete
angular contraction on53 energies and an explicit bound on the other47.

| Reconstruction | Left thermal contribution | Right thermal contribution | Paired spread |
|---|---:|---:|---:|
| Interpolate coefficients (original) |0.00010404174883282789|0.00010073755610703215|3.227076805213418%|
| Interpolate gaps then coefficients |0.00010374915169828189|0.0001003892173480824|3.291820509682218%|

These are native response-contraction values; physical current normalization,
mass/vertex treatment and penetration-depth units remain unqualified. The
left/right contributions decrease0.2812305%/0.3457884%, while their signed
difference increases1.6869968%. Interpolation order alone is therefore not a
successful explanation/remedy in this fixed nodal model. This does not establish
which reconstruction is physically correct or identify the discrepancy's cause.

## Coverage and verification

Stage1 exports all100 original energy rows at all32768 original fine nodes,
with qualified64-grid velocities but original32-grid DOS/curvature. Every
DOS/second/curvature projection at all100energies x512cells x2grids equals the
saved native raw cache EXACTLY. Slice61 and shared derivative bytes reproduce
the prior single-energy export exactly. Fresh three-source compile/link and
519source-build input identities pass; no old custom objects/executable reused.

Stage2 streams one fine energy slice at a time, retaining signed weights and
both frozen nodal fields. All512 nodes on each grid are supported at each of
53 complete energies. Maximum per-energy coefficient-first replay error on
either grid1.6940658945086007e-21; every fixed128eps*sumabs test passes. The
integrated coefficient-first totals exactly reproduce the independent saved
band7 thermal totals. No band7 native single-state branch is present.

All47 other energies are accounted for, including12 absent from the resolved
state diagnostic. The sum of their absolute thermal upper bounds is
8.50057235346786e-89 per grid, using absolute signed quadrature weights and
C<=4beta*exp(-abs(beta*xi)) for arbitrary finite real gaps. No missing gap is
filled. The reported ~1.3e-17 supported-term allowances additionally model
contraction/summation roundoff; they are NOT certificates for transcendental
library accuracy, native field interpolation, equilibrium conditioning or
physical discretization error.

All1193 extraction and1200 contraction closure pins, source/input/output
identities, terminal receipts and normal-pressure launch states pass.
443tests74.798sPASS;424PythoncompilePASS;moment_refinement/diffcheck/native
fixtures/freshnativebuildPASS. No separate configured typecheck. Source2b5657b
CI46213371101PASS; extraction protocol53a88d2 CI46213402197PASS; contraction
protocold6c81bd CI46213650936PASS. Review traced both original/native projection
and frozen Python coefficient paths; no historical pinned source was edited.

## Resource cost and decision

Extraction guardPASS29.927040125243366s/183287808B (174.796875MiB).
Contraction guardPASS19.23265704140067s/55869440B (53.28125MiB).
Both forecasts met; this is not a repeated runtime or whole-study memory
comparison. Guarded campaign total25362.349278460108s of26100s leaves
737.6507215398924s; historical11357.646588s separate. Build/test/staging/readback
and model work remain outside the guarded ledger, not zero end-to-end cost.
No live process/watcher and no new budget extension admitted here.

Stop using more isolated interpolation-order/edge tests as a proposed solution.
The full original response paired spread2.8415% remains unresolved; band6,
curvature, native angular field convergence, conditioning, physical functional,
2K/4K, <=1% whole-response uncertainty and public cold start remain open. The
campaign goal is NOT achieved. Next audit the physical current functional and
remaining angular-field route against source/literature and measured cost,
before another major numerical admission. A more accurate answer to an
unqualified functional would not satisfy the scientific goal.

[Protocol](BAND7_THERMAL_PROTOCOL001.md),
[extraction result](fine_response_band7_001_result.json),
[contraction result](band7_thermal001_result.json).
