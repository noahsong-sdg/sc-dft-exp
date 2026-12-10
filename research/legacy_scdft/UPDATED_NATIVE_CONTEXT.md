# Bind the saved sixty-column diagnostic for missing-action tests

The updated spectrum's merged Q60/U60 view is sufficient for row analysis but
omits compact-w.bin, which the strict native context reader requires. Adding W
to that already pinned view would invalidate its provenance. The smallest
coherent next step is a separate context assembled from accepted saved inputs.
This is preparation, not a physical state change or adoption of a rejected inverse.

updated_native_context.py accepts the updated three-trial preparation and the
sixty-column inverse diagnostic, requires their exact updated-spectrum ancestry,
and binds every source identity. It verifies the view's Q/U are byte-for-byte
concatenations of original51 and accepted nine trials/actions; state bytes and
all metadata fields except the declared rank agree with the original context.
W60/C60 are exact accepted diagnostic outputs, not recomputed approximations.
The three new trial columns remain exactly their accepted preparation bytes.

Native context files are copied with1MiB buffers. Complete P60 is composed by
interleaving each existing P51/P9 record without floating-point conversion, then
replayed against every source record. Blocks hold at most1024states. It writes
only the P payload, not a fabricated native checkpoint metadata/fingerprint.
That payload is suitable as a later fixed inverse diagnostic input; a checkpoint
consumer would need its own explicit metadata/coverage qualification.

The new root contains Q60/U60/W60/state/meta/C60/P60 and three trials. No full
Jacobian, material kernels, new action, full-space norm or physical response.
All source pins and the consumed manifest are rechecked after copying. Stale
outputs, wrong cwd, shapes, changed source pins and mismatched ancestry reject.
The copied rejected W60 remains a diagnostic input, never a qualified inverse.

Targeted tests round-trip the assembled context through actual Fortran
read_compact_defect and compare echoed Q/U/state/W bytes. They verify P record
interleaving across the1024-state boundary and final short chunk, preserve
signed zero, reject truncated persisted inputs, stale owner/output/input and
changed final source pins. This checks the actual native reader boundary, not
only a mocked Python schema.

## Prospective preparation001 only

90s/120continuous normal-pressure seconds/3GiB group and workspace. Current
charged23196.47209562905s/25200 leaves2003.5279043709495s; worst90 leaves
1913.5279043709495s. No automatic retry, native material pass, inverse adoption,
fullnorm sweep or budget expansion. Brave/Docker/other study untouched.
The producer is fixture-qualified; material native execution remains unqualified.
Source data copied rather than resident duplicate matrices; actual RSS and runtime
remain unmeasured until this preparation. Future action drivers must retain the
fresh indices registered in UPDATED_TRAINING_SPECTRUM.md and pass their own gates.

Staged preparation0012015pins; parentstage5.193609042093158s separate workflow
cost. Final345testsPASS58.535s including native fixture builds;328Python sources
compilePASS; moment_refinement exit0; git diff --check PASS. No separate configured
typecheck. Previous result04cae1f CI46155235791PASS.

## Preparation001 accepted

TerminalPASS5.344683083705604s/31129600B (~29.69MiB),2015staged/2029closure pins,
exact receipt/watcher/output hashes checked. Q/U composition, physical state and
all134807P60records bitwise checked. Payload-ready=true; material runtime, new A
actions/inverse/full-space norm/physical response remain unqualified.
[Result](updated_native_context001_result.json). Sourcea2b0f3f CI46155593473PASS.
Charge23201.816778712757s/25200 leaves1998.1832212872434s.
Next source build and fresh-validation action protocol in ITERATIVE_ACTION_PASS.md.
