# Ordered Z profile001: exact reuse, modest selected-row gain

The actual ordered Z loop with existing Coulomb basis reuse passes exact
material checks. Phonon caching gives a1.16336mean timing ratio on four selected
rows, not a measured full-sweep improvement. Stop cache-table tuning here and
use the evidence to assess the missing-temperature calculation budget.

## Verified arithmetic and scope

Fresh build compiled the unchanged prefix_operator and zsf_workspace with
qualified native SCTK kernel/Gauss functions. The cached variant changes only
module identity and its Zweight import. Compact storage retains the four saved
band7targets (90,100,111,66810), actual left weights, all67940right partners,
both screened channels and direct non-TR interactions at cells1/512. No new
interaction expansion or QE initialization ran. Target-cell indices were
relabelled1/2 solely to index the corresponding loaded saved slabs.

All four combined passes produce exactly equal padded67940x2 Z arrays in the
native bitwise comparison. Four left baseline doubles also exactly replay the
accepted selected-field outputs; independent Python baseline/count/timing
readback PASS. Complete finite baseline binary retained. Accepted606pin closure,
manifest/output/receipt/watch checks PASS. This qualifies the compact saved-data
arithmetic path, not all66867left rows, a new beta or a stationary solution.

[Protocol](Z_PATH_PROFILE_PROTOCOL001.md), [manifest](z_path_profile001_manifest.json),
[result and identities](z_path_profile001_result.json).

| Pass | Calculation | Wall s | Phonon hits | Phonon misses |
|---|---|---:|---:|---:|
|1|combined baseline|0.044881|0|0|
|2|combined cached|0.037080|1256973|78675|
|3|combined cached|0.037422|1256973|78675|
|4|combined baseline|0.041792|0|0|
|5|Coulomb only|0.018103|0|0|
|6|phonon only|0.024671|0|0|

Combined means0.0433365/0.037251s; ratio1.16336474. Cached phonon hit fraction
94.10960%; both orientations retained. Each combined/Coulomb pass has263732
Coulomb cache hits and8028misses,5913collisions, zero context resets and
53,215,312bytes allocated. Phonon-only has zero Coulomb calls. Cache reset and
allocation are outside these row times, inside complete guard cost.

The component passes disable branches; they are not a bitwise decomposition
of the combined sum and their times need not add. They suggest both components
matter in this selection. They do not prove whole-sweep time fractions. Four
near-Fermi band7targets are selected diagnostic cases, not a representative
sample of every band/energy/cell. Timings are short and only two combined
repetitions per mode: no confidence interval, robust general speed claim or
whole-sweep extrapolation.

## Resources and gate

Guard PASS3.7430925415828824s including build/setup/allpasses/readback;
individual55,607,296bytes(53.03125MiB), sampled group59,441,152bytes(56.6875MiB),
2s sampling. Forecast<20s/192MiB and hard90s/3GiB met. Current guarded campaign
charge25376.5394918349s/26100; remaining723.4605081650989s. This excludes
unguarded fixture/build/test/staging costs as before. No live job/watcher.
No RAM-saving claim against a matched original full study.

Source d6554f0 CI46216667733PASS; inputs8a170ae CI46216670988PASS.
Local454tests75.905s,434Pythoncompile, moment_refinement, diffcheck and fresh
native buildPASS. No configured separate typecheck; no source edits after gate.
No full-solver cache integration or additional resource-tranche admission.

## Next scientific action

No evidence supports orders-of-magnitude gains from this exact-value cache.
Do not multiply this selected1.16ratio into historical whole-Z timings. Review
the existing full-sweep setup/row costs and temperature-specific kernel/basis
rebuild path, then record a bounded2K/4K admission decision under the existing
conditional policy. Reuse only context-qualified geometry/Coulomb components;
recompute temperature-dependent Z/occupations/operator and qualify a genuine
stationary gap before interpreting temperature response.

The8.05K whole-response2.8415% paired discrepancy, full-space conditioning,
physical current/mass/vertex assumptions,2K/4K gaps, matched isotropic decision,
1% numerical uncertainty and public complete cold-start remain open.
