# Actual 2 K velocity stencil isolation

At fixed actual 2 K rank58 state and original 32-node support, fourth-order
velocities change the response by +8.979% versus second order. Refining the
fourth-order velocity spacing from 32 to 64 changes it by -0.46165%. This
separates order from spacing in the prior combined +8.476% sensitivity.
These are code-unit diagnostics, not accepted physical stiffnesses.

| Same-state response | Grid 1 | Grid 2 |
|---|---:|---:|
| 32 second order |0.008147144891834011|0.008145565267962675|
| 32 fourth order |0.008878690350275702|0.008876964744387124|
| 64 fourth order on original support |0.008837701950816316|0.00883598518129944|
| 32 fourth versus 32 second |+8.9791634757%|+8.9791125890%|
| 64 fourth versus 32 fourth |-0.4616491604%|-0.4616393584%|

Paired spread of the 32 fourth-order result is 0.01943725398% of the mean.
Small correlated-grid spread again coexists with a much larger stencil effect.
The two fourth-order spacings do not establish asymptotic convergence or a
continuum error bound; no Richardson extrapolation or allocation of the full
1% uncertainty budget is justified. Energies, DOS, curvature, weights, indices,
state and beta were held fixed. In particular this does not test curvature
accuracy or a finer equilibrium state. Single-state branches use the cache's
own derivatives; the replay algorithm is unchanged.

[Result](stencil_2k001_result.json) and [validation](stencil_2k001_validation.json)
record the complete independent persisted replay, both comparisons and exact
outward omitted-support endpoints. Native constant-gap control maximum error
is 2.914335439641036e-16. All 4,716 pinned identities agree before and after;
the whole saved replay equals original guarded JSON. Actual beta/state/context
and retained counts match the original 2 K result; no 8.05 K substitution.
Omitted-support uppers are 2.901875712761725e-6 and 3.6869985196064365e-6,
for arbitrary finite missing gaps in the exact stored functional only.
No cached-band single-cell exceptions; 12,288 separate other-band states/grid.

## Verification and cost

Preflight strict assignment passed (0.124728s/132759552B). Both raw and averaged
energy/DOS/curvature and assigned energy/weight/curvature/index bytes match
baseline (0.099703s/130809856B). Staging 6.765731s/32423936B additional.
Exact source45b8d6d CI46424379699 completed successfully before stage/use.
Local final source gate: 1,087 tests passed in247.239s, no skips; all735 research
Python files py_compile with doraise; moment_refinement.py and git diff --check
passed. No separately configured typecheck. Three new ownership regressions
include real macOS distinct PID/name/scoped lifetime and failure cleanup.
This numerical replay changes no production sources; no repeated source suite.

Prospective admission/manifest and all three recipe blocks downloaded-byte
verified at e53d04f5539ff3bfbeba566e524e4068bafe43ef before launch. Guard waits
120 continuous normal-pressure seconds. One guarded replay passed1.021347458s,
individual peak171376640B (~163.44MiB); no new native kernels. The sampled group
294912B misses this short child and is not a simultaneous group maximum.
Launcher99758, guard179, scoped assertion180 and numerical7546 all exited;
same tool handle43526 terminal0. Explicit distinct roles work on this Mac.
Whole345th receipt charged and published at c8d3948 BEFORE numerical readback.
New41427.595098789316/cap42000s; historical11357.646588291973s;
combined52785.24168708129s; remaining572.4049012106843s.

Independent full replay/support audit10.691075s internally,10.77s externally,
180125696B (~171.78MiB), zero reported swaps; handle84891 terminal0. Separate
metadata/exact-endpoint validation0.001050s/28246016B. All tests/CI/preflight/
staging/quiet/model/publication are extra workflow costs, not guarded runtime.
No retries, cap increase or unrelated app/process changes. Brave, Docker and
OrbStack were untouched. This phase adds no persistent worker or memory load.

The scientific goal remains incomplete. Next prioritize gap conditioning and
explicit curvature/current uncertainty rather than more correlated-grid spread
or additional stencil runs without a prospective error argument. Matched
isotropic/reference, 4 K, vertices and rights-cleared public cold start remain
open. The smaller measured spacing effect is useful evidence, not acceptance.
