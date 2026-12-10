# Direct transformed-basis formation

The old path bounds the original Gram matrix and then contracts it with a
large whitening transform. It remains mathematically conservative, but the
last directions amplify uncertainty until the bound is unusable. Direct exact
norm audits show selected vectors themselves remain near unit scale.

The new direct_basis_formation.transformed_tile helper instead encloses each
entry of the exact stored product U*S. Its inputs are original factor columns
and the exact stored transform, rather than an already uncertain Gram matrix.
Integer superaccumulation preserves cancellation and subnormal products; only
the final exact entries are rounded outward. These intervals can feed the
existing qualified tile_covariance routine to enclose the full Gram, including
formation error. A point Gram alone would omit that error.

This is a small arithmetic slice. It owns no file layout, provenance, coverage,
Gram positivity, material state or inverse adoption. Existing producers and
accepted artifacts remain unchanged. Its limits match the existing native
protocol: rank/directions at most64, input states per tile at most256. Shape,
finite exact binary64 point and final enclosure checks enforce that boundary.
Cancelling intermediate products may exceed binary64 range because their
arithmetic is exact integers; a nonfinite final enclosure is rejected.

In simple terms, form each cancelling vector accurately before measuring its
length and angles. This avoids making the uncertainty enormous first. Exact
integer dots plus the existing interval product are preferable to a new native
arithmetic implementation or silently treating rounded vectors as exact. The
new helper allocates one bounded tile and adds no persistent worker.

Five focused regressions pass: severe cancellation where the intermediate-Gram
route cannot prove positivity; exact rational Gram controls with unequal state
counts and the64-column native split; signed subnormal rounding and cancelling
overflow; nonzero yet dependent columns; stale shapes/nonpoints/protocol limits.
Two early fixture expectations were corrected: Python3.13 sum uses compensated
summation, so the deliberately lossy comparison now explicitly adds sequentially;
the existing native interval product correctly returns outward endpoints around
one rather than an exact singleton. No production algorithm was changed for
these fixture corrections. Initial focused runs0.690s and0.334s failed only those
expectations; final5tests pass0.331s.

Final local source gates are recorded in the adjacent machine checks artifact.
Exact public CI must pass before material use. Source qualification alone admits no material Gram, extra
kernel/guard allocation or cap increase. A prospective owner must bind actual
U/S, complete both side coverages, include all rounding, preserve fresh output
and validate the persisted full Gram independently. The direct exact selected
norm results supply real-data controls. A positive Gram still would not prove
a contraction, conditioned gap or physical response. Goal remains incomplete.

Verified source gate: exact commit b7298cd8e3f37d3f1f64e7dc5265049d152a62bb,
GitHub run46429703286 SUCCESS. Linux1,092tests passed in190.774s with10platform
skips; all five new tests ran and passed, moment replay passed. Local1,092tests
passed246.901s/no skips, outer247.20s/177848320B (~169.61MiB);737research Python
files compiled with doraise, moment replay and diff passed. No separately
configured typecheck. Both local handles86338/58168 and CI watcher67224terminal0.
The native ledger is unchanged; no actual full basis has been recomputed yet.
