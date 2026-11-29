# Fresh native streamed H/G/raw driver

## Root cause and implementation

The accepted combined benchmark reads saved tiles and deliberately keeps
multiple baseline arrays/repeats. It is not a native full-stream study driver.
The existing native P driver instead has matched state verification and ordered
SCTK build_tile traversal, but contracts Q D into P and its checkpoint format
does not hold H/G/maxima/raw. Reusing either result as a full corrected-operator
pass would misstate coverage and data. In plain terms, we had tested the math
inside a tile but had not connected it to a complete kernel traversal.

New cross_projection_native_pass.f90 provides the full_nonlinear_probe module
interface used by temperature_compact_driver. A separate Makefile explicitly
selects it and cross_projection_summary, retaining the public source-only QE/
SCTK stack and stable occupation derivative. P drivers and pinned source remain
unchanged. No new abstractions or backend/library switch.

It strictly reads a fresh9-line control:

    ordered-cross-projection-pass-v1
    <matched compact inverse root>
    <matched rank-by-state C binary path>
    <rank>
    <operator sha256>
    <candidate sha256>
    <compact source sha256>
    <context fingerprint>
    <stopat LEFT output row>

The supplied fingerprint is an assertion to be independently derived/verified
by the future owner, not a native hash computation. Likewise, C has exact
byte-shape/finite checks here but its provenance/hash must be pinned by that
owner. This source is not yet authorized to execute on material data.

read_compact_defect verifies dimensions, beta and operator/candidate/source
identities. Every active gap/xi/dk/Z entry must equal the initialized native
state. Stable occupation derivative must match saved D under the existing
1e-30+1e-12relative threshold; that equality control is not an error enclosure.
Runtime rejects unsupported binary64 format, non-nearest rounding or failed
gradual-underflow probe. It never changes rounding mode. Strict seed control
operator/EOF and fresh output boundaries are enforced.

## Streaming memory, coverage and checkpoints

Unused Q and small arrays are released immediately after reading, U is
transposed once into rank-major storage then released, C D is formed once,
and each native tile is released after H/G/raw/maxima accumulation. No repeated
baseline arrays or qualification replays in this production loop. This is an
allocation design, not a measured material peak or speedup. Native upstream
setup, compact reader overlap and compiler temporaries still count.

Every1024-row progress boundary and the final tile writes cross-h.bin,
cross-g.bin, cross-amax.bin and cross-summary.bin (raw2,vmax2,cpu2), then
cross-checkpoint.meta LAST with protocol, fingerprint, counts/rank/completed
LEFT rows and operator/candidate/source. cross-progress.txt is flushed. Each
checkpoint replaces this fresh run's own prior checkpoint; an interrupted write
is never accepted without a successful receipt and independent payload checks.
This is not a transactional or resume-qualified format. No resume mode exists.
Checkpoint IO may be material (~125MB per H/G pair at current shape); total
written bytes/time are additional whole-run costs even though retained storage
is bounded. Native CPU records kernel/contraction only; the guard must charge
setup, IO and full wall time.

A64-row pilot retains both original kernel tiles for independent readback.
Other stop positions save only summaries, requiring separate full-run control
planning before material acceptance. Partial stop is legal only on tile32
boundaries, except a final short tile at the actual LEFT count. A partial run
prints opposite-orientation incomplete explicitly. RIGHT-input H/G/maxima
cover only visited LEFT outputs until the pass completes. No norm/inverse/
response adoption is performed.

## Evidence and remaining gates

Four focused tests compile/run the actual driver with synthetic native tile
modules and the real compact reader/stable derivative/core. Full65x67/rank3
H/G, both weighted raw sums and all maxima match independent Python sums; final
short tile, checkpoint counts/context/progress and fresh rerun rejection pass.
Partial64 pilot preserves both kernel controls and explicit coverage. Malformed/
trailing control, old candidate/seed, invalid boundary, changed native gap,
truncated C and non-nearest mode cannot commit a checkpoint. Actual make-n
plan selects new source/dependencies, omits P checkpoint/streamed-P objects,
retains no-FMA flags and noAccelerate. Focused4PASS7.114s. These are synthetic
regressions, not a real SCTK build/runtime or measured material resource claim.

Next required: pinned source build owner and exact-source CI; fresh public
build admission/readback/cache checks; material pilot owner linking accepted
2K U/C/state/context; independent complete pilot contractions/maxima/kernel
checks and actual memory/time forecast; then value review before any full pass.
Formation enclosures for normalization/factors and H/G/raw/Y, imperfect inverse
and old C remain needed. Full conditioned root/4K/current/1% grids/reference/
public cold-start goal stays incomplete. No native study or cap increase here.

Final local gate: python3.13 research/macos_research_checks_v2.py
PASS894tests156.414s including native build fixtures;642researchPythonfiles
compiled via py_compile(doraise=True), moment_refinement.py and git diff --check
PASS. No separate typecheck configured; no new native study cost/admission.
