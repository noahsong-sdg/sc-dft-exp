# Explicit2K full nonlinear residual source

The accepted rank51 candidate still needs every native equilibrium equation
checked. The historical full-map driver sets8.05K and applies four vectors for
Jacobian finite differences. Relabeling that calculation would check a different
problem. In simple terms, convergence of the small model does not prove that
the full model is solved.

The new separate driver initializes/verifies the frozen microscopic geometry,
sets beta explicitly to2K, reads qualified2K full Z and the accepted first
candidate, and forms nonlinear occupations. No old AQ/Z/certificate is imported.
Existing native tiled pair arithmetic and both nonsymmetric orientations are
unchanged. One rank1 action uses64row tiles, accumulates unnormalized sums,
and writes internal checkpoints every8192rows plus the final row. It does not
load Q/U or allocate four derivative vectors. This is an allocation reduction,
not yet a measured whole-workflow memory improvement.

A qualification phase uses one initialization for direct128 and64+64 rows;
bitwise equality is required. A separate full phase computes all66867left rows
and both complete map orientations. Each phase independently checks three
uncached left sums and three right increments. Checkpoints precede terminal
controls; a checkpoint alone is never accepted as a completed action.

The Python owner requires accepted candidate and six-sum Z parents, the same
microscopic lineage, matching exact context, fresh objects/root/checkpoint
layout, complete input closure and unchanged pins. Full production additionally
requires a matching accepted direct/split qualification. Python readback checks
all saved occupations using an exponential form, all checkpoint metadata/
padding/preserved left prefixes, selected persisted controls and final complete
residual. It applies exactly R=-Kchi/(1+Z)-delta. Original thresholds remain
Rinf<=1e-10Ry and RMS(R)/RMS(delta)<=1e-5. Full action completion and passing
these thresholds are separate fields. Conditioning and response remain false.

This path is preferred over altering frozen source or reusing low-rank images:
it checks the missing full equations at the correct temperature with fewer
unneeded vectors and repeated initializations. Internal checkpoints retain
partial work on failure; they do not authorize an automatic resume/retry.

Focused controls cover unequal grids, nonsymmetric dense full sums, short last
tile, direct/split bitwise equality,8192row checkpoint cadence, stale temperature/
context, truncated/nonfinite checkpoints, changed computed rows, corrupted saved
controls, failed builds, reused roots, changed terminal manifests, missing
qualification, independently computed occupations and numerical residual pass/
fail separation. Fixture compiler flags now match production -ffp-contract=off:
an initial fixture omitted this flag and fused one bound computation differently
by one ULP. No acceptance bound was loosened. The corrected fixture passes.

No material runtime is admitted by this source record. A separately published
prospective manifest and scientific-value/resource decision must precede any
pilot. Guarded total28849.999364458807s/cap30000 remains unchanged; source tests,
fresh build preparation, model/publication and post-guard reads are additional.
