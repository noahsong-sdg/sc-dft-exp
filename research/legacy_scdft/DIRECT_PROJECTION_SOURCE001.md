# Direct point projection source qualification 001

The legacy native pass contracts three factors and retains H/G/P plus raw
summaries. Its U factor has state-fast storage; the newly qualified point file
has direction-fast storage. Equal byte counts do not establish layout identity.
In simple terms, reading the new file as the old matrix scrambles its entries.

`direct_projection_v1.f90` adds a separate direct-G-only contraction. It requires
an explicit `direction-fast-points-v1` declaration, rank 1–64, tile width 1–32,
finite matching shapes, positive normalization denominators, zero initial output,
and contiguous LEFT coverage. It preserves the original two stored kernel
orientations and `-K*w/(1+Z)` expression. Each column reduces over output states
in increasing order with floating-point contraction disabled by the caller.
No legacy source or public behavior changes.

This is the smallest separate computation needed by the direct basis. It avoids
allocating the unrelated factors and three output matrices. No speedup or full
material memory peak is claimed: the caller still owns its kernel and state.
The implementation uses scalar ordered reductions; performance must be measured
before choosing blocking or admitting a material run.

The module produces point summaries, not interval enclosures. A layout tag is a
protocol declaration, not file authentication. A future owner must verify the
actual point-file hash, counts, state and kernel identities, complete coverage,
global formation-error maxima and normalization-error premises. It must propagate
these errors through qualified enclosure arithmetic. No reader, material driver,
physical kernel run, norm certificate or scientific acceptance is introduced.

Independent Python fixtures compare every native output bit with ordered scalar
contractions on asymmetric counts, both orientations, nondyadic inputs, ranks
1/58/64, a full 32-row tile and tails. Regressions reject legacy layout tags,
stale initial output, skipped coverage, invalid denominators, nonfinite points
and a truncated point shape before output publication. These verify arithmetic
and protocol boundaries; they do not independently validate material input
provenance or prove the enclosure premises.

Source checks and exact public CI are recorded in the campaign continuation.
No additional guarded allocation or material admission is implied.
