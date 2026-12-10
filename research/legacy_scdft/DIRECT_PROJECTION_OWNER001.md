# Direct point projection input and native pass 001

## Problem and chosen change

The frozen v4 joint pass reads Q/U from the legacy compact layout and retains
three factors and H/G/P. The new qualified point factors have a different layout,
include formation uncertainty, and need only a direct G contraction. Reusing the
old reader would allocate unrelated matrices; treating the new file as old U
would silently rearrange entries. In plain terms, equal file sizes do not mean
the numbers occupy the same places.

The separate v1 input writer/reader and native pass preserve the existing native
startup, both kernel orientations and normalization. They use one point matrix
and one projection matrix, retaining raw square/max summaries and the original
first64 LEFT and three complete RIGHT kernel controls. They do not change the
frozen joint pass or the source-qualified direct contraction. This is smaller
than modifying legacy formats or reconstructing three unused factor arrays.
There is no material speedup or whole-run memory claim yet.

A fixture demonstrates the authentication limit: a same-size legacy reordering
can preserve all declared point maxima and pass native shape/max checks, while
changing the projections. The Python writer therefore requires the exact hash
of the independently qualified point-result JSON, then streaming-verifies its
point-file identity and the caller's independently qualified state-file identity
before creating control outputs. Hashing uses 64KiB buffers. Hash identity does
not independently establish the scientific validity of the parent or context.

## Protocol and execution path

`direct_point_input_v1.prepare(root, parent=..., state=..., counts=...,
beta=..., identities=..., stopat=...)` requires a fresh existing run directory.
Parent/state are exact `{path, bytes, sha256}` records with canonical absolute
paths. Identities are operator/candidate/source digests from the qualified native
context. The complete parent must carry both side counts, rank, point maxima and
formation errors. Partial parent coverage or missing errors is rejected. Zero
formation error is allowed only as a supplied qualified premise; the writer does
not infer it. The caller remains responsible for validating the original basis
formation and native context and pinning all returned files before/after a run.

The native input has eleven records: protocol, counts(left/right/max)+rank,
beta, operator/candidate/source/fingerprint, state/point/bounds paths, stop row.
Protocol is `direct-point-input-v1; little-endian binary64 direction-fast`.
State is Fortran `state(n,5)` in legacy state-column order; points are
`points(rank,n)` LEFT then RIGHT. Bounds are `bounds(rank,2,2)`: all LEFT maxima,
all RIGHT maxima, all LEFT errors, all RIGHT errors. The fingerprint covers
canonical JSON of the explicit context and input identities, and is echoed into
the checkpoint. Native code checks format, dimensions, beta, seed operator,
finite values, nonnegative bounds, exact actual side maxima, and byte counts.
The metadata is at most32KiB; each record is shorter than4096 characters.
Native code does not implement SHA256 authentication or rederive basis errors.

`temperature_direct_projection_native_v1.mk` links the unchanged 2K startup with
`direct_projection_native_pass_v1.f90`, `direct_point_input_v1.f90` and the
qualified `direct_projection_v1.f90`, using the existing source-only reference
library path. It does not enable4K or change physical approximations. The pass
matches all native delta/xi/dk/Z entries and occupation derivatives, checks
nearest binary64/gradual underflow, forms the same native thermal weights, then
regenerates tiled kernels. It records actual per-column A maxima/squares and
raw D-weighted summaries in original reduction order. Checkpoint metadata is
last, retaining every supplied maximum/error. A checkpoint alone is never an
acceptance marker. Failed or partial directories cannot be resumed or reused.
A partial pass explicitly reports incomplete RIGHT input-column coverage.

## Verification and limits

Independent ordered fixtures check complete G, weights, A maxima, squares, raw
summaries, retained controls, tails and partial prefixes. Exact rational sums
with perturbed factors and exact normalization test the existing `coefficients`
and `entry_error` bounds around native centers. These tests take the stored
native weights as exact (relative weight error zero); they do not qualify the
material thermal-weight or kernel-construction error. All nonzero formation
errors survive the Python-writer/native-reader/checkpoint integration test.
Stale same-size files, legacy protocol, missing errors, malformed/truncated
records, invalid dimensions/temperature/coverage, nonfinite values, stale maxima,
native state/derivative mismatches, rounding mode and old outputs are rejected.

The first integration fixture exposed a runtime parser error: mixing
non-advancing record reads with an advancing EOF read produced an empty record.
A minimal native program reproduced it. Both readers now use non-advancing EOF
checks; valid and trailing-record fixtures cover the corrected boundary.
Source fixtures compile the actual reader/pass against synthetic native modules;
a dry-run Make plan checks the source closure. Fresh public-QE material linkage,
input staging/provenance, a measured runtime pilot and full persisted readback
remain required. A complete run must propagate point formation and normalization
errors using actual full-coverage maxima and qualified denominator/thermal
weight premises before any projected moment/norm interpretation. No material
run, guarded allocation, cap increase, contraction/root or response is accepted
by this source work. Exact source checks and CI are recorded separately.
