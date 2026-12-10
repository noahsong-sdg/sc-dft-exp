# Temperature rebuild decision001: admit one2K Z pilot only

Decision: proceed with a single fresh2K Z qualification pilot over left rows
1:256, under the current resource tranche. Do not yet admit complete2K/4K Z,
basis reconstruction or response production. Stop cache-table tuning.

## Measured historical costs, including failures

[Receipt-only audit](temperature_cost_audit001.json) identifies each manifest and
receipt by current SHA256, verifies receipt owner/command, and separately sums
PASS/FAIL. It does not requalify historical scientific source closures. These
are stage subsets, not a replacement for the cumulative campaign ledger.

| Historical subset | All charged s | PASS s | FAIL s |
|---|---:|---:|---:|
|Z sweep/qualification|2075.969141|1445.353426|630.615716|
|Initial16-vector image production|771.732890|768.885630|2.847260|
|40 recorded enrichment attempts|8640.415674|7758.561861|881.853813|
|16 full-map segments, four candidates|3367.159411|3367.159411|0|

Successful Z production after its first16-row qualification costs1369.275263s;
qualification adds76.078163s. The failed630.615716s attempt is charged, not an
accepted partial predecessor. Two staged Z-qualification roots have no receipt;
the audit labels them unknown, not zero execution cost. Missing numeric suffixes
in enrichment names are not evidence of unrecorded executions.

The final rank51 candidate's four residual segments cover rows65:66867 and cost
688.877349s. Its separate64-row qualification costs36.779333s
([qualification005](portable_full_map_qualify005_result.json)); this is a manual
supplement to the audit's segment-only group. Older candidates account for the
remaining segment total. Do not price one final check as all16segments.

Earlier shorthand of roughly2000s for a full Z mixed successful work, failure
and qualification. The detailed breakdown supersedes that shorthand. Repeating
these measured times at a different beta is a projection, not a measurement.

## Execution dependencies and useful reuse

`z_sweep_driver` reconstructs original zero-temperature initialization, verifies
its arrays against frozen geometry, then sets beta for finite-temperature Z.
It hardcodes8.05K. `basis_production_driver`/`basis_enrichment_driver` likewise
hardcode8.05K, read beta-tagged total Z, form beta-dependent occupations, build
fresh pairing tiles, apply vectors, normalize by1+Z and check native actions.
`reduced_nonlinear_driver` requires matching beta/context for basis and mode.
The readers' rejection of stale temperature is correct and must remain.

Geometry and unscaled Coulomb functions can be shared only with identical input,
energy-grid, band and quadrature contexts; phonon functions, total Z, occupation
weights and normalized operator images must be recomputed. See
PHONON_WEIGHT_REUSE_AUDIT001.md for source locations. A response or inverse
qualified at8.05K is not qualified at2K by changing metadata.

Potential economical route: use the existing51orthonormal basis vectors as
trial directions, **not old operator images/eigenvalues/Jacobian**. Recompute
all51images using the new beta/Z and qualify native actions, then solve the
new projected problem and check its entire native nonlinear residual. Existing
images16columns per tile suggest rebuilding more columns together may amortize
kernel construction, but51column runtime and sufficiency are unmeasured. Reject
if projection/full residual fails; any enrichment needs its own cost decision.
No claimed savings from skipping historical enrichment or the1.16selected-row
cache ratio are included in an accepted production forecast.

## Scientific value and unresolved cost

The registered decision requires normalized response at2,4,8.05K under matched
anisotropic/isotropic inputs and justified1%numerical uncertainty. The existing
8.05K state alone cannot answer it. A genuine2K Z pilot checks temperature
context construction, unchanged geometry, native arithmetic and continuation,
and supplies setup/row cost without committing to a full solve.

This is cheaper than starting complete Z plus basis/gap work blindly. Full
native2K/4K gaps, full-space conditioning, the8.05K2.8415%paired-response
discrepancy, physical normalization/vertex assumptions and public cold-start
remain unresolved. Their costs are not bounded by the stage timings above.
A full scientific-result forecast is therefore still unknown. The conditional
sixteen-hour authorization is a ceiling, not an automatic tranche expansion.

## Admitted pilot and stopping rules

New separate temperature_z_driver/control/makefile; no frozen source modified.
Original public-input initialization and coefficient hashes; unchanged ordered
Z and existing Coulomb basis cache; no new phonon cache integration. Set native
beta from2K using QE constants only after original initialization verification.
Use a new temperature-specific context SHA and fresh checkpoints. Read back
metadata/binary independently; verify beta and context, finite arrays, zero
uncomputed left padding and exact declared row completion.

Acceptance before continuation: first256left rows, both full right partial sums;
cached vs direct native arithmetic bitwise equality; split1:128/129:256 with
checkpoint serialization bitwise equality; all source/input/geometry/receipt
identities unchanged; terminal guard PASS. Neither a gap nor full Z is accepted.
Register exact source/input manifest and prospective output/readback thresholds
before launch, after full source gates and public CI.

Forecast<150s/1.7GiB individual, based on76s original16-row qualification plus
additional direct/split row work; beta-dependent branch cost unmeasured.
Hard240s,120continuous normal-pressure seconds,3GiB group/workspace and one
owned job/watcher; stop own job on pressure change. This is higher residency
than compact profiles, comparable to the original~1.6GiB full-Z path; **no memory
reduction is claimed**. Leave Brave, Docker and other studies untouched.

Current accepted charge25376.5394918349s; cap26100; remaining723.4605081650989s.
The240s pilot fits without expansion. Charge failures and complete guard cost;
no automatic retry or deadline/acceptance widening. Checkpoint at the end of the
bounded interval; never claim partial right sums are completed Z. On success,
use actual timing/memory and validation evidence to decide the next tranche;
on failure diagnose and revise the scientific path before additional work.

## Source gate before staging

457tests74.775sPASS after the final control-reader fix;437Pythoncompile,
`moment_refinement.py`, `git diff --check` and final fresh temperature-Z source
compile/link against the public QE libraries PASS. No configured separate
typecheck. Cost audit independently regenerated exactly. The new reader checks
a digest line length before copying into64characters, preventing silent
truncation; rejection fixtures cover overlong/nonhex context and old schemas.
No existing public reader or frozen driver changed. Public CI is required
before the pilot launch; exact manifest/runner/readback staging remains next.
[Current goal meter](campaign_agent_usage004.json) separately reports6,413,892
goal-meter tokens and94,490elapsed seconds at02:50:14UTC; not billable tokens,
laptop CPU time, energy or completed-result cost.
