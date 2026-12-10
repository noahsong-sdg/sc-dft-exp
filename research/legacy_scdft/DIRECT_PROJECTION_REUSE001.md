# Reuse RIGHT factor rows during LEFT projections

The accepted direct pass's LEFT-input-column reduction loops over each of up to
32 input columns, then over every RIGHT output state. Each column scans the same
RIGHT point-factor array. On the registered rank58/67940RIGHT geometry this array
is31,524,160 bytes. It can exceed CPU cache; repeated scans are a plausible memory
traffic cost. This is an execution-path finding, not a measured bandwidth profile.
The RIGHT-input-column path already groups independent columns appropriately.

Versioned candidate `direct_projection_reuse_v1.f90` interchanges only the two
LEFT-side loops and zeros their output columns first. For each RIGHT state it
updates the independent LEFT columns before proceeding. Each scalar output still
receives the same multiply/add contributions in strictly increasing RIGHT-state
order, with the same normalization expression. Rank order, RIGHT-column updates,
layout/shape/coverage/finite checks, and nearest non-FMA arithmetic are unchanged.
There is no new scratch allocation or changed reduction tree.

In plain terms, reuse a point row while it is in cache instead of fetching the
whole array again for each output. This targets data movement while preserving
the required numerical operation order; a library contraction or parallel sum
would introduce a different reduction and need separate rounding qualification.
This is the smallest local change that addresses these repeated scans. Actual
cache residency and speed remain compiler/hardware dependent.

A native regression compiles both versions withO2/ffp-contract=off/fcheck=all.
All output bytes agree across ranks1/58/64, widths1/32, multi-tile/tail cases,
and257RIGHT states. An independent Python ordered contraction also agrees with
the entire output. Six stale-layout/state/coverage/normalization/shape boundaries
remain rejected without committed output. Focused1testPASS1.057s; its initial
Python oracle had redundant overwritten assignments removed before final gate.
Frozen direct_projection_v1.f90 and the accepted material executable are unchanged.

This and cached_kel_workspace_v1.f90 are candidate hot-path changes, not an
accepted material speedup. Before another material run, require exact-source CI,
a fresh source build with the candidate module selections, existing qualification
controls and a priced controlled-measurement admission. Do not infer that reduced
memory traffic or allocation sites proves a full116-direction pass fits the
remaining338.59650650201365guardedseconds. No cap increase, full sweep, root
certificate or reliable response is admitted by these source checks.

The saved-projection alternative still loses information in marginal interval
boxes when transformed; the accepted direct pilot gives accurate partial data.
Neither source optimization closes the response-functional, conditioning,4K,
grid/error or public cold-start gates. A physical-model mapping and scientific
value decision remain necessary before a larger conditioning allocation.

Final local gate:1121testsPASS221.172s; whole221.30s/RSS180371456B/0swaps.
All751research Pythonfiles py_compile(doraise=True)PASS; moment_refinement.pyPASS;
staged diff whitespace PASS. No separate typecheck configured. Exactsource CI
pending publication. Scratchcandidate42fdf8b CI46458236983SUCCESS:1120tests
262.404s/10platform skips, newworkspacebitwisetest ran, momentPASS.
