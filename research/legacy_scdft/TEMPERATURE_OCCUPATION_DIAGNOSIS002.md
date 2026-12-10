# Rank52 saved occupation defect and next-action value assessment

The complete-row native screen already rejects rank52. This diagnostic asks a
separate question: does the rejected root still have a resolved nonlinear
occupation component outside the current Q space, making another measured
operator action a plausible basis update? It does not test a new equilibrium.

`temperature_occupation_diagnostic002.py` independently replays accepted
preparation ancestry, streams the52 Q columns, checks the saved coefficient
equation and reconstructs the occupation. It also checks the identity between
linear-weight times occupation and the nonlinear native weights. The original
rank51 diagnostic and all pinned source/results are preserved. No native
operator evaluation, interpolation, new tolerance or physical assumption is used.

Measured2K occupation norm0.028129367416920615; discarded Euclidean norm
0.0005633415036469003; relative defect0.02002681024771408 (2.002681%). The prior
rank51 relative defect was15.606537%. Saved coefficient residual
2.255140518769849e-16; normalization identity error4.235164736271502e-22.
The exact result, source identity and2508input bindings are in the adjacent JSON.

Runtime21.94076916668564s, peak67420160B (~64.30MiB), native0s. This is additional
Python cost, not free workflow time. The calculation is bounded by a few state
vectors and one streamed column; it never loads the full113MB Q/U basis at once.
Full regression/compile/moment results are recorded in the source-gate JSON.
No separate typecheck is configured; no native source changed.

The two measured improvements support one more targeted action: the unresolved
occupation shrank15.6%->2.0%, and the complete LEFT1 residual fell roughly9.91x.
Neither is a global contraction factor, conditioning certificate or response
error bound. The rank52 gap remains rejected at1.73e-6Ry vs1e-10Ry. There is no
basis for extrapolating these two steps to convergence or claiming1% accuracy.

Decision: prepare a separately source-qualified complete action **for basis
enrichment only**, preserving this negative result. Do not buy a full image to
retest whether this candidate passes. With the previous full action costing
~769guarded seconds including interruption and completion, a prospective900s
single-action envelope is reasonable; the faster latest128row pilot is not a
reliable whole-sweep guarantee. Current441.4985215409288s remaining is too small
for that envelope. Any launch needs a new public expected-return/budget decision
under the conditional16hour campaign ceiling, explicit prospective cap and
manifest, source CI, normal-pressure window, unchanged3GiB resource limits and
terminal charge. This document does not raise the cap or admit a native job.

If that action is obtained, require full uncached/prefix controls and use it to
add exactly the unresolved occupation direction with its matched image. Then
run the same two-start solve and native rejection screen before allocating any
acceptance sweep. Reassess after each measured step; no automatic retries,
tolerance changes or large screening campaign. Current native total
29858.50147845907s of30300s; no owned heavy scientific job remains.

The full objective remains open: accepted full gaps, conditioning/error
transport, grids,2/4/8.05K response, physical current/units/vertex assumptions,
matched isotropic comparison,1% numerical qualification and public cold start.
