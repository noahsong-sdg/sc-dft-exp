# Saved proof cost profile001 — fixed hashing dominates this pilot

The admitted diagnostic completed after public62e96aa, using the accepted
strict executable and numerical source from b32f843/CI46342266734SUCCESS.
Session23434 terminal0; no owned job/watch remains. Fresh raw/proof-profile-001.
Only the explicitly admitted output filename literal changed in the derived
recipe; its source/hash and original source/hash are recorded separately.
The original accepted result and recipe were preserved. cProfile instrumentation
is explicit; the derived source is not claimed to be the source that ran CI.

The instrumented replay took15.40438525006175s and78020608B peak (74.41MiB).
All128 signed block intervals and64 combined intervals match the accepted pilot
byte-for-byte as binary64 arrays; norms/native product controls also match.
Independent persisted validation rechecked source/derived-source transformation,
executable and input identities; postcheck0.002698249649256468s extra.

## Measured execution path

Of15.404profiled seconds, identity() consumed13.01136418s cumulative (84.47%).
14303identity calls led to14309digest calls. Hash updates alone consumed9.738s
own time and file reads2.822s. Four check_pins calls took12.498s cumulative;
three accepted-parent reconstructions took9.800s. These nested times overlap:
do not add them to the identity time or to each other.

By comparison, nine interval product wrappers together took0.456s cumulative;
seven transport calls including conversions and exact endpoint spot checks
0.740s; two regrouped signed-norm calls0.492s. Six selected unregrouped exact
oracle controls took0.75836621s. Total time outside identity13.011s was2.393s;
excluding those selected oracle controls left1.63465s. These are instrumented
pilot observations, not isolated benchmark or full-run upper bounds.

Technical cause: each accepted parent validates its complete transitive files,
including overlapping large native artifacts, and the final closure is checked
again after computation. In simple terms, most of this small pilot's time was
spent rereading evidence that its inputs had not changed. The exact pilot used
this intentionally cautious admission structure; it was not wrong to validate
those inputs. Repeating this whole admission for every64-column tile would
multiply fixed work and give a misleading multi-hour cost estimate.

## Decision changed by this evidence

Do not optimize the already-small native product further or cache identities
across scientific run boundaries. The full proof owner should reconstruct its
accepted context once, process bounded column tiles under that immutable input
closure, then revalidate the full closure before acceptance. Historical owners
and accepted artifacts remain unchanged. This retains the real invariant that
the accepted result used the same frozen inputs, without redoing an entire
admission for each tile. No global hash cache or weakened changed-file check is
introduced by this diagnostic.

The remaining full-analysis work is now concrete: form complete H/G/rawP/raw
square enclosures from native summaries and per-column arithmetic errors, bind
mathematical D and curvature, transport both orientations, accumulate signed
complete Frobenius/projected-norm and nonlinear bounds, and measure that owner
across multiple tiles. This profile only locates the present pilot cost; it
excludes full upstream enclosure formation and full coverage and cannot itself
admit a full sweep or price all certification. Avoid extrapolating either the
14-second unprofiled total or the synthetic native microbenchmark alone.

## Public evidence and verification

proof_profile001_result.json records top cumulative calls, source/derived/
executable hashes, CI and actual instrumented cost. proof_profile001_validation.json
records independent binary equality/identity checks and non-overlapping residual
cost calculations. interval_transport_defect_profile001_result.json preserves
the profiled replay output, distinct from the accepted uninstrumented pilot.
Raw pstats/text/derived recipe remain in the fresh local root; the one-literal
transformation and cProfile method are specified in PROOF_PROFILE_ADMISSION001.md.
No scientific-source edits from qualified b32f843; its1010tests/698compile/moment
and successful sourceCI apply. git diff --check PASS; fullsuite not repeated for
result/docs. No material kernels/guard/cap increase. All profiling, rechecks,
serialization/publication/model work is extra validation cost; native ledger
36004.44660149794s/cap36500s and historical ledger unchanged. Brave/Docker/OrbStack
untouched. Full norm, conditioned gap and physical scientific target incomplete.
