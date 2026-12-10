# Next bounded test: band7 thermal reconstruction

Planning only; no native admission/launch or source qualification in this file.
The goal remains reliable physical superconducting response, not a selected
slice sensitivity. The accepted slice001 result motivates testing interpolation
order over the entire band7 thermal contribution before spending on more local
field probes. Current guarded budget786.810418706536s remains unchanged.

## Fixed scope and independent checks

The metadata-only support audit band7_angular_support001.json finds53 energies
with all512 positive-weight native gap cells on both grids. Its35 incomplete
resolved energies have minimum beta*abs(xi)=202.09587269115173; original thermal
contributions sum to zero in binary64. Band7 has no native single-state branch.
Do not treat that observed zero as an error bound or infer band6 behavior.

Extract fine native band7 DOS for all100 original energy rows in one startup;
retain the qualified64-velocity/original32-DOS and curvature context. Retain
signs. Save the velocity field once; stream energy rows in Python so only one
fine slice and its nodal fields are resident during contraction. No full
interaction payload or repeated solver state, no additional angular mesh or
energy interpolation. A band7 DOS payload is100*32768*8=26214400B; this is a
payload-size forecast, not a measured process peak. Native calc_dosk also
requires its original band6 workspace; include that in memory estimates.

First reproduce every energy's native coarse moment projection against the
accepted raw cache with the existing fixed comparison rule. On all53 complete
energies replay the original coefficient-first contribution before accepting
any gap-first reconstruction. Sum both methods over energies with compensated
summation; compare the original sum to the independent diagnostic. Report the
signed change on each grid and paired difference/spread without a smallness
or improvement target. Include thermal-absolute-sum roundoff allowances.

For unsupported energies use the pointwise bound, valid for any real finite
Delta and positive beta:

    0 <= C(xi,Delta) <= beta*sech^2(beta*xi/2).

Multiply that upper bound by the SUM OF ABSOLUTE fine thermal quadrature weights
at each energy, with conservative floating-point allowance. Both reconstructive
choices lie inside this bound when nodal gaps are unavailable; do not invent
them. Verify that all incomplete energies, including energies absent from the
resolved diagnostic, are accounted for. Report the resulting absolute interval,
not a fabricated reconstructed value. Audit native single-state coverage again.

## Resource admission still required

Fresh source/build/fixtures and owner checks before pinning a run. Proposed
extraction forecast<45s/256MiB, hard90s/3GiB; contraction forecast<60s/256MiB,
hard120s/3GiB. These are estimates, not authorization to launch an unqualified
implementation. Both must fit the remaining ledger at admission.120continuous
normal-pressure seconds, one owned job/watcher, fresh directories, scoped
caffeinate, immutable sources and no automatic retry or enlarged deadline.
Charge terminal actuals including failures. Tests/build/staging/model use are
outside the guarded ledger and must not be described as zero compute cost.

## Interpretation

This can qualify the size of interpolation-order sensitivity for the dominant
band7 thermal term in the fixed nodal model. It cannot certify the native field
between nodes, the physical current functional, full-space conditioning, band6
response, curvature, other temperatures or a <=1% whole-response error. If the
spread persists, do not repeat more one-edge probes hoping for a correction.
The next decision must concern affordable angular field convergence and the
remaining physical/conditioning gates, with an explicit cost forecast.
