# Matched 2 K streamed inverse owner

The missing link after input extraction was a fresh, pinned run producing a
consistent M, correction and chosen compact inverse. The new
`temperature_inverse_run.py` stages the accepted full-residual input closure,
its own source dependencies and interpreter. At execution it replays the
matched inputs, checks contexts and pins, forms M with streamed basis columns,
and applies B to the residual. The existing streamed inverse routine checks
`(I-UQ^T D) correction = residual` independently.

The owner then writes the compact active-state Q/U, gap/xi/dk/Z/D and chosen W
using the existing compact-state format. It compares that compact inverse's
action with the padded streamed correction. This provides a matched state for
future full-operator checks; it does not supply a native Jacobian probe or
replace a full-space defect bound. The correction infinity norm is a compressed
model diagnostic, not a bound on the physical gap error.

This preserves the historical native inverse driver and avoids its incompatible
four-vector map format. It also avoids the full Q/U/D*U allocations. Streaming
is chosen to lower working memory; repeated reads and scalar contractions can
cost more time. No measured real-material speed or memory reduction is claimed.

The prospective run is one fresh root with hard 180 s, 120 continuous normal
pressure seconds, 3 GiB group/workspace limits, scoped caffeinate and one-thread
BLAS/OpenMP. Source publication alone does not launch or allocate a job. Before
launch, publish the exact manifest and admission under the existing 35300 s
campaign cap; charge the complete guard duration conservatively even though no
new kernel sweep occurs. Current total is 34926.579662707954 s, leaving
373.420337292046 s. A 180 s attempt fits without extending that cap. Failure,
timeout or pressure stop must be retained and charged, with no automatic retry,
resume or deadline expansion.

Tests run actual streamed matrix/inverse/compact roundtrip algebra through a
fresh owner while isolating parent replay. They reject existing output roots,
changed input pins, consumed contexts/closures and widened deadlines before
producing outputs. The input and matrix tests separately cover stale data,
padding, nonsymmetric rational controls and allocation behavior.

Source qualification: 16 focused owner/input/matrix/inverse/compact-state tests
passed in 1.136 s. The required macOS runner passed all 788 tests in 99.293 s,
including native fixture builds. All 573 Python sources compiled; moment replay
and diff whitespace checks passed. No separate typecheck is configured.
Input-loader source 60422499508edb36697b1aca7917cd4a4bce32fd passed public CI
[46266598289](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46266598289).
No material execution or measured conditioning result is claimed here.
