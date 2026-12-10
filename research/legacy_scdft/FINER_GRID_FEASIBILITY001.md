# The contrast survives these finer-grid and interpolation controls

2026-11-30. **Yes, within the declared frozen-gap scalar response model.** At
8.05K the anisotropic-minus-energy-isotropic contrast stays near3.3% on shift1
and.4% on shift2 under32/48/64 electronic response grids, linear/nearest energy
transfer, and explicit extension-support controls. This advances feasibility;
it does not resolve the disagreement between shifted estimates or establish a
physical material signal/1% uncertainty. Continue inexpensive near-Tc convergence
work; do not resume elaborate2K conditioning solely on this evidence.

## Paired result

Primary comparison transports the SAME coarse anisotropic and coarse
energy-isotropized fields to each target cache, preserving the comparator rather
than fitting a new RMS amplitude on each response grid. Isotropization pools
positive-dk gap squares at each exact coarse energy across cells/bands/both
shifted estimates. Unique-energy single states remain unchanged. Neither field
is a newly self-consistent fine-grid SCDFT solution.

All grids below use fourth-order velocities;32/48/64 are electronic integration
and derivative grids. The angular gap/interaction grid stays8-cubed. Therefore
this is a combined response integration/velocity test, NOT microscopic
interaction-grid convergence. Both shifted quadratures remain separate.

Contrast =100*(S_anisotropic-S_isotropic)/S_isotropic, in percent:

| Temperature | Response grid | Linear: shift1 | Linear: shift2 |
|---|---:|---:|---:|
|2K|32|-.014356|-.033714|
|2K|48|-.014045|-.033430|
|2K|64|-.014273|-.033792|
|8.05K|32|+3.306647|+.398718|
|8.05K|48|+3.383106|+.448788|
|8.05K|64|+3.310358|+.418973|

The near-Tc variation over response grids isabout.0765/.0501 percentage points,
much smaller than the contrast on each shift. Linear-versus-nearest changes
any8.05K contrast by at most.000038923 percentage points. At2K that maximum is
.000001235 percentage points. These are observed sensitivities, NOT rigorous
interpolation or continuum error bounds. The tiny negative2K contrast also
survives, but is below the project's1% numerical target and is a weak primary
scientific target at that resolution.

Actual linear-transfer code-unit slopes (anisotropic / transported isotropic):

| T | Grid | Shift1 | Shift2 |
|---|---:|---|---|
|2K|32|.0088786903502757 / .008879965133738121|.008876964744387124 / .008879958552257780|
|2K|48|.008938691468542244 / .008939947059955726|.008936974367081114 / .008939963001052027|
|2K|64|.008908690720752852 / .008909962411115649|.008906946801021021 / .008909957628506422|
|8.05K|32|.00011158594927994076 / .00010801429748486197|.00010844489396019127 / .00010801422205554138|
|8.05K|48|.00011242707283308532 / .00010874801214910298|.00010923626155712422 / .00010874821250462225|
|8.05K|64|.00011196544047515696 / .00010837774854552928|.00010883148624770551 / .00010837741390920762|

Absolute anisotropic slopes change+.676% at2K and+.730-.754% at8.05K from32
to48;32to64 changes+.338% and+.340-.356%. Thus the absolute response is less
stable than the paired contrast. A nonmonotonic three-grid sequence does not
supply an asymptotic convergence bound. No averaging or extrapolation is adopted.

## Transfer and unsupported-state controls

Root cause of the previous mapper rejection: finer caches change energy nodes,
weights, state counts and single-state energies. Exact-state replay correctly
refused them. The new exploratory adapter explicitly reconstructs signed gap
versus energy separately for each original cell, band and shifted estimate.
It interpolates linearly or chooses the nearest energy node. Out-of-interval
states use the nearest endpoint; a single anchor is extended constantly. These
are declared modeling choices, not a fallback silently inserted in the old
qualified mapper. That mapper and all existing sources remain unchanged.

There is no spatial/angular interpolation or band/shift substitution. All target
states use target weights, signed raw second moments, curvature and the native
single-state branch. Source gap temperature/beta remains2K or8.05K. Missing
cell/band/side curves abort. Coarse-node recovery is exact, and coarse responses
for BOTH fields, BOTH temperatures and BOTH interpolation choices reproduce the
previous32-fourth results within2e-14 relative. Input/output/source and geometry
hashes are checked; zero-gap responses are exactly zero.

48grid extends12288 single-anchor states per shift, plus1058/1310 endpoint
states. None are within10kBT for either temperature.64grid has12288 single-anchor
extensions per shift plus1535/2928 endpoint extensions; on shift2,750/990
endpoint states lie within10kBT at2K/8.05K. These counts are explicitly retained,
not treated as fully supported interpolation.

The control sets BOTH gap fields to zero on every extension state and recomputes
the contrast. Its maximum change is.000140044 percentage points at2K and
.000035547 percentage points at8.05K. This shows that the COMPUTED signal is not
carried by the chosen endpoint/single-anchor extensions. It does not bound the
response of an arbitrary unknown true gap on those states.

Re-isotropizing the transported anisotropic field using each new grid's weights,
instead of transporting the original reference, changes8.05K contrasts by at
most.01981 percentage points. Per-shift re-isotropization is also reported in
the machine result as a separate definition control. No response-fitted parameter.

## What remains decisive

The contrast survives the cheap tests requested. However shift1 and shift2 still
differ by roughly2.9 percentage points nearTc. That issue is larger than the
observed response-grid/transfer sensitivities. It is not solved by averaging
shifts or by calling the finest cache the answer. Earlier1%uniform-gap perturbation
producedabout2% near-Tc response change; no conditioned gap-error bound yet exists.

The next scientific priority is to explain the shifted-estimate discrepancy on
the near-Tc gap problem: separate side-dependent gap amplitude/profile from
angular gap/velocity correlation, then test the implicated equilibrium quadrature
or symmetry mapping. Use existing coefficient/moment decompositions first. Finer
microscopic interactions and true gap convergence remain separate requirements;
finer RESPONSE caches do not provide them. Continue toward the original goal,
but do not yet claim resolved physical anisotropy, a penetration depth, independent
material validation, or public cold-start reproduction. See PROVISIONAL_FEASIBILITY001
for the scalar-current/vertex/units and input-rights boundaries, unchanged here.

## Fast, modest-memory execution and verification

Final run11.32s whole(11.27275s internally),288915456B(275.53MiB) peak RSS,
zero swaps. All12 contexts(3grids*2temperatures*2methods),8gap-field controls per
context. Initial run10.92s/339116032B(323.41MiB),zero swaps, is additional cost.
Both exceed the earlier256MiB forecast; the final excess is19.53MiB. They remain
far below the3GiB resource ceiling. No new native build/kernel/guard, budget
increase, downloads, global settings or unrelated-process changes. Normal memory
pressure observed; Brave/Docker/OrbStack untouched. No live owned job remains.

The initial memory overhead came from retaining many individually boxed Python
numbers in interpolation curves and assignment tuples. In plain terms, the data
used much more memory than its raw numbers. The focused fix stores these numeric
fields in compact native arrays. Every numerical result is bitwise unchanged;
peak RSS falls about14.8%. This preserves arithmetic and avoids restrictive
process limits or a wider reader refactor. Runtime is not claimed faster.

Three focused regression tests PASS before/after the fix: exact coarse/affine
nodes, nearest-node ties, explicit endpoint/single-anchor provenance, compact
storage, cell/band/shift isolation, padding and missing-curve rejection. Both
new Python files compile; whitespace checkPASS. Actual coarse replay and all
persisted-input/source/geometry checksPASS. No full-suite or native build repeated,
and automatic broad CI is skipped per the feasibility-first instruction.

Verified existing runtime inputs total38217200B(~36.45MiB), excluding separately
listed source-geometry pins and previous setup/storage. Final JSON32145B; no
third-party payloads published. Previous electronic/microscopic setup is reused,
not free or included in11.32s. Source/model review, focused checks and publication
are additional untimed overhead.351material receipts unchanged:
41706.9638246228/42000s new guarded,293.0361753772013s remaining.

Run from repo root with existing local input roots and a fresh output:

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3.13 research/finer_grid_response_comparison.py /tmp/finer-response-new.json
python3.13 -m unittest discover -s research -p test_finer_grid_response_comparison.py -v
```

Authoritative result:finer_grid_response_comparison002_result.json; qualification:
finer_grid_response_comparison001_checks.json. Initial result/time logs stay
local under raw/finer-grid-feasibility-001. Full validated scientific goal remains
incomplete; this result supports continuing targeted near-Tc investigation.
