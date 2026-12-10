# Streaming direct pilot controls

The new direct pass writes direction-fast point projections; the legacy joint
readback consumes a different basis layout. Reusing it would not independently
check the new contraction. In plain terms, the saved numbers have a different
arrangement and require their own reader.

`direct_projection_pilot_controls_v1.py` checks a partial 64-LEFT pilot by
reading one retained kernel column at a time and scanning G in 256-state chunks.
It reconstructs every A maximum, column square and raw derivative summary in
native operation order. It checks all retained RIGHT overlaps and uncomputed
suffixes, and independently sums selected G controls with `math.fsum` and a
count-scaled diagnostic tolerance. It rejects wrong lengths and nonfinite data,
including unselected G entries. LEFT columns 0..63 are complete; RIGHT columns
contain only the contributions from those 64 LEFT output rows.

This small reader avoids changing frozen native arithmetic or loading two full
kernel tiles and a second full projection. It still retains point factors,
state, weights, small summaries, selected summands and thin kernel controls.
Actual material peak memory and readback time are not measured yet.

This is a diagnostic helper, not an acceptance owner. The caller must bind the
accepted build, terminal guard, immutable input identities, checkpoint metadata,
progress, independently retained kernels and thermal weight qualification.
Neither its count-scaled tolerance nor bitwise summary agreement is an outward
full-space norm certificate. Formation, thermal and kernel-construction errors
remain separate premises. No material pilot is admitted by this change.

Regression tests compile the actual native pass against the existing synthetic
kernel fixture, then exercise successful partial controls and corrupt/stale
G, maxima, column squares, raw summary, kernel overlap and suffix/shape cases.
