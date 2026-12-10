# Complete angular slice reconstruction — protocol001

This experiment distinguishes interpolating a nonlinear thermal coefficient from
applying that coefficient after gap interpolation. Existing native response
projects nodal coefficients onto fine DOS/velocity weights. Those operations
need not commute: averaging gaps before a nonlinear formula can change the
weighted contribution even with exactly the same nodal gap solution.

Use the accepted fine_response_slice001 weights, frozen rank51 candidate and
native32-to8 trilinear stencil (including shifted periodic boundaries). Fix
band7, xi=6.239331689122935e-5Ry, beta=19613.355577892344. Contract all32768 fine
nodes on each response grid; all512 nodal values must be present at that exact
energy with positive native state weight. Retain negative fine quadrature
weights. No support filling, clipping, fitting, energy selection changes or
extra solver runs.

For A, interpolate thermal coefficients from the512 nodes. For B, interpolate
the gaps, then apply the same thermal coefficient. First A must reproduce the
previously saved paired_coefficient_moments001 row on both grids; independently
contract the native coarse moment projection against the same coefficients.
Each absolute replay error must be <=128*binary64epsilon*sum(abs(fine terms)),
fixed before inspecting B. Report both totals, signed differences and relative
paired spreads abs(left-right)/mean(abs(left),abs(right)); no acceptance target
on B's size or whether it narrows the spread.

This is a complete-angular, single-energy thermal contribution. It cannot
bound the full response, establish native offgrid equilibrium or validate the
physical response functional. Earlier deliberately selected edge evaluations
are separate evidence. The original whole-response paired spread2.8415% cannot
be replaced with this slice's spread.

Forecast <10s/256MiB; hard30s/3GiB,120continuous normal-pressure seconds before
launch; one owned job/watcher. Hash-check accepted input closure before/after,
fresh result root and immutable public protocol. Charge actual guarded wall,
including failure; no automatic retry. Existing cap26100s, prior guarded wall
25310.625120584704s; historical11357.646588s separate. Build/test/staging and
model work remain outside that guarded ledger, not free end-to-end compute.

A small Python reconstruction avoids loading full interaction arrays or solving
another gap. It follows the native stencil directly rather than adding a new
native response path. Tests cover periodic mapping, signed weights, constant
fields, noncommutativity, missing support and stale/nonfinite replay rejection.
