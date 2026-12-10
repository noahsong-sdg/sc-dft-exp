# Temperature-correct full-Z qualification — traced next dependency

This is a plan, not an admission or accepted certificate. Complete the remaining
2K ordered sweep under TEMPERATURE_Z_REMAINING_ADMISSION001.md first.

The existing portable_gap/z_sample_oracle.f90 reconstructs native geometry,
checks compact coefficients, then explicitly assigns beta=1/(8.05*kB).
portable_z_oracle.py additionally requires the older zsweep receipt/schema,
qualified_chain flags, z-sweep.x and macos_native_guard.py identity. Feeding it
a2K segment output cannot produce a valid temperature-correct certificate.
In plain terms, the verifier expects a different physical problem and record
format. Preserve these historical pinned files.

A separate narrowly scoped2K native oracle should reconstruct the same original
geometry/coefficients, set exact2K beta, read the completed checkpoint with
its context/counts/row/beta checks, read full Z with existing native_state_io
and require bitwise agreement between both full arrays. read_full_Z already
recomputes the two Fermi denominators/averages against reconstructed xi/dk,
checks zero_kelvin, beta/emin/Zemin/ef bits, dimensions, padding and1+Z>0.
Do not replace those checks with a Python metadata-only test.

Retain native_oracle_z.make_Z without the ordered-prefix cache. On each grid
select the first, last and first positive-weight native Fermi state using
freeze_samples, temporarily reduce only that side to three target states and
sum over every partner on the other full grid. Compare all six values bitwise
to the completed ordered array and persist both expected/actual doubles.
Restore both complete state grids and read the full array again at termination.
Six independently traversed full sums are a control, not exhaustive independent
recalculation of every array entry or proof of the physical response model.

Before launch: new source/build owner, regression cases for stale8.05K beta,
wrong context/incomplete checkpoint, changed export/sample/metadata and
terminal receipt mismatch; fresh source build, complete local source gate and
public pinned input manifest. Forecast and deadline must be registered from
prior accepted native oracle receipt plus actual2K setup/row measurements.
Charge setup/build/verification/failure to the existing27900s cap; do not
silently extend it. No automatic retry or physical-response acceptance.

Full Z is only the next dependency. A subsequent2K gap needs fresh operator
images at this beta/Z; the8.05K basis may be trial vectors only. Its images,
Jacobian and eigenvalues must not be reused by relabeling temperature.
