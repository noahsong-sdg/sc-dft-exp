# Curvature leverage at the actual 2 K state

The saved fourth-order32 diagnostic is velocity dominated at its actual gap.
The small signed curvature total alone understates its sensitivity; the sum of
absolute curvature terms is the useful conditional measure.

| Code-unit quantity | Grid 1 | Grid 2 |
|---|---:|---:|
| Velocity contribution |0.008878784087745195|0.008877058236647938|
| Signed curvature contribution |-9.373746949642368e-8|-9.349226081348616e-8|
| Sum of absolute curvature terms |1.1624439374684912e-5|1.1904697123031586e-5|
| Absolute curvature / diagnostic |0.1309251581%|0.1341077436%|
| Conditional relative curvature-error threshold for 0.25% response |190.9487861%|186.4172741%|
| Uniform-in-gap absolute curvature envelope |0.829114093345952|0.8421884139758031|

The conditional model is |delta curvature_j| <= epsilon*|stored curvature_j|
for EACH retained moment and single-state assigned curvature, with gap,
velocity, weights and support fixed. Triangle inequality gives response change
<=epsilon times the absolute sum above. Exact rational witnesses show epsilon
=1.86 lies below the quarter-percent threshold on both grids. Zero stored
curvatures must remain zero in this relative model. Arbitrary additive errors,
changed support and correlated changes to other inputs are not covered.
**No actual derivative error was measured or bounded.** The threshold is a
requirement a future curvature comparison/enclosure could try to satisfy.
Thermal coefficients are evaluated binary64, not interval-certified functions.

The much larger |H|<=4 uniform-in-gap envelopes are about93.38/94.87 times the
diagnostic. Thus the small fixed-state sensitivity cannot bypass equilibrium
qualification. Gap conditioning remains higher priority than another blind
curvature/stencil pass. This does not prove that a different, tighter joint
gap/curvature argument is impossible. No native derivative run is admitted.

## Execution and checks

The recipe independently reconstructs all54,579/55,652 retained states and
12,288 singles/grid from raw moments and native assignments, using the actual
2 K compact state/context. Exact rational products/sums of evaluated binary64
coefficients give totals0.008878690350275700 and0.008876964744387122, within
1e-12 relative of previously accepted guarded totals. All4,722 prospective
identities match before/after. Check the manifest's files count for authority.
[Result](curvature_2k002_result.json) stores rational numerators/denominators;
[validation](curvature_2k002_validation.json) independently checks rational
identities/thresholds and accepted totals, not a second raw decomposition.

First saved audit001 failed on an unsupported nonnegative raw-second assertion:
5.79s/131039232B, no result. Direct cache scan found15,405 tiny negative entries,
minimum-6.934330433767799e-29;0.029436s/31342592B additional. Native accumulation
has no clipping or exact-positive floating payload guarantee. The audit imposed
a stronger invariant than that execution path. Correction002 removes only this
assertion, keeps all signed data and thermal/count/context/pin checks. This is
preferred to clipping payloads or changing the response functional. Full real
signed-cache reconstruction is the regression. Original failed recipe pinned
and preserved; no production source or accepted artifact edits.

Corrected public recipe/manifest downloaded-byte verified at
aed0d4ea9cc02ce01a9716ecaff4dbf33850d3e0 before execution. Saved audit handle23384
terminal0:12.63s external/129957888B (~123.94MiB), zero reported swaps;
12.524902s/125698048B internal. Failed001handle4878 terminal1. Independent
rational validation0.000416s/28262400B additional. Source-qualified readers and
arithmetic unchanged: exact45b8d6d CI46424379699SUCCESS; prior final local1087tests,
735py_compile/moment/diffPASS. No production source/build changes this turn;
git diff --check passes. No additional configured typecheck or repeated suite.
Tests/CI/staging/pins/model/publication are extra costs, not guarded wall time.

No native kernels/guard receipts/cap increase:345whole receipts remain
41427.595098789316/cap42000s,572.4049012106843s headroom; historical cost separate.
No live study/watch or persistent worker. Brave/Docker/OrbStack untouched.
Scientific response/current/equilibrium/4K/reference/public cold-start acceptance
remains incomplete; this is a prioritization result toward that objective.
