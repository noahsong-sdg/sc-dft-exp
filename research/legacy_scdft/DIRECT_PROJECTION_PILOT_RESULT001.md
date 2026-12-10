# Direct point-basis material pilot 001

The fresh direct executable completed its admitted 64-LEFT pilot and passed
separate numerical readback and persisted recheck. This establishes a working
partial material path with authenticated point factors. It does not establish
a complete operator bound, conditioned equilibrium, or superconducting response.

| Measurement | Actual result |
|---|---:|
| Whole terminal guard | 30.8854442085 s / 60 s limit |
| Maximum native descendant RSS | 1,035,796,480 B (987.81 MiB) |
| Sampled group RSS | 906,264,576 B |
| Kernel CPU | 0.454156 s |
| Direct projection and summaries CPU | 0.203630 s |
| Staging, whole process | 18.79 s / 43,892,736 B RSS / 0 swaps |
| Launcher including quiet window/setup/guard | 157.125992083 s |
| First readback, whole process | 23.66 s / 210,223,104 B RSS / 0 swaps |
| Persisted recheck, whole process | 27.35 s / 210,386,944 B RSS / 0 swaps |

The earlier v2 pilot used 33.8304 s and 1,170,046,976 B RSS. The new pilot's
observed peak is lower by134,250,496 B (~128.03 MiB). These different passes are
not a controlled performance comparison. The complete owner/readback peaked
at about200.5 MiB, exceeding the prospective160 MiB estimate; this is measured
rather than hidden behind the streaming helper's smaller working arrays.
No memory limit was imposed on unrelated workloads.

Both newly generated kernel tiles and all134,807 native weights match the
accepted full material parent by hash. Every A maximum, column-square and raw
D summary matches an independent reconstruction in native operation order.
All G entries are finite; every uncomputed LEFT suffix and retained RIGHT
kernel suffix is zero; all384 retained RIGHT overlaps match. Eighteen selected
G coefficients agree with independent fsum diagnostics. Checkpoint fingerprint,
operator/candidate/source IDs, beta, all116 point maxima/error pairs, partial
coverage and both CPU progress records match the authenticated controls.

All thermal weights were compared again to the inherited qualified intervals:
maximum relative error upper4.428254511642619e-16, maximum absolute error upper
6.938893903907228e-18, zero lower endpoints0. As before,3448 native points lie
outside the reference intervals; the explicit error bound covers that difference.
This does not bound kernel construction error. LEFT input columns0..63 are
complete; RIGHT input columns contain contributions from only64 LEFT output
rows. The numerical helper retains its provenance-not-checked flag; the owner
separately verifies the manifest/receipt/lineage and unchanged files.

Whole-receipt accounting was published at3b93ac9 and downloaded-byte-verified
BEFORE reading numerical outputs. The raw report retains terminal_guard_pass
false. A separate process replayed the qualified checker against persisted
outputs and passed the standard accepted-parent check with3904 merged bindings.
Result and measurement records are `direct_projection_pilot001_result.json` and
`direct_projection_pilot001_acceptance.json`.
Exact prospective scripts are in DIRECT_PROJECTION_PILOT_ADMISSION001.md.
Launcher99371, guard99685, scopedcaffeinate99686 and observed child4070 were all
absent after terminal session27842/exit0. Readback81185 and recheck94676 exited0.

The campaign now has348 terminal receipts: new41661.403493497986 /42000 s,
remaining338.59650650201365 s. Historical11357.646588291973 s remains separately
accounted; cumulative53019.05008178996 s. No retry, full sweep or cap increase.
Accounting itself added0.12 s/~29.83 MiB; tests/CI, publication, model work and
other postchecks are additional costs, not part of the native guard charge.

Interpretation: only0.658 s of measured pilot CPU falls inside the timed kernel
and contraction sections, while the whole guard took30.89 s. Their difference
is not an independently measured setup timer, but warns that short pilot wall
time is dominated by work outside those timed sections. Do not advertise a
large end-to-end acceleration from contraction timing alone. A simple row-linear
extrapolation gives kernel474.50 s plus direct/summary212.75 s, already exceeding
the remaining338.60 s allowance before startup/readback. This is a forecast from
the first64 rows, not a lower bound or a full-runtime qualification.

Next scientific decision: inspect the actual kernel execution path and decide
whether the required complete, error-controlled projection can be obtained
within a defensible allocation or whether existing saved quantities support a
strong enough alternative certificate. Further wrapper changes alone do not
resolve this computational question. No additional material run is admitted.
The remaining equilibrium/current-functional/4 K/grid/error/public cold-start
gates still prevent acceptance of reliable superconducting response.
