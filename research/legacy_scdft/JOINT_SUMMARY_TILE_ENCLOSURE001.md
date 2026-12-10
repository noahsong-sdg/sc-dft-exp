# Bounded joint-summary enclosure001

The full proof path needs complete H/G/rawP/column-square endpoints before
preconditioner transport. The historical scalar dot_interval helper recomputes
an identical count/factor roundoff expression for every input column. Existing
one-off material recipes also mix accepted-parent reconstruction with a64column
calculation. In simple terms, the arithmetic was correct but its setup was
repeated at the wrong granularity for a complete streamed proof.

joint_summary_tile_enclosure.py adds that missing bounded arithmetic stage.
It accepts rank-by-column native H/G/rawP centers, per-column maxima/squares,
the complete output count, denominator/weight bounds and explicit per-rank
factor maxima/formation errors. Rank<=64 and columns<=256 preserve the compact
rank and bounded proof-tile resource invariants. It neither loads nor hashes
parents. A full owner must validate scientific inputs once before processing
and again before accepting the combined result. No identity cache or historical
helper/source change is introduced.

For native factor maximum m, formation error e, native A maximum a and A entry
error d, the established scalar dot error is exactly

    gamma*count*m*a + absolute + count*(m*d + e*a + e*d)
    = alpha*a + beta*d + absolute,
    alpha = gamma*count*m + count*e,
    beta = count*(m+e), gamma=(2*count*u)/(1-2*count*u), u=2^-53.

All coefficients and their evaluation remain exact rational arithmetic until
outward conversion of the final center endpoints. The absolute underflow term
comes from the established radius helper. A-normalization and nonnegative
square-sum bounds use the existing independent helpers unchanged. This is
factoring the same formula, not a new roundoff model or relaxed tolerance.

H requires CD0 formation errors; rawP requires QD0 formation errors; G can use
explicit zero errors only when original stored U is the exact factor target.
The API requires all three error vectors and never supplies missing uncertainty.
Returned p is RAW Q^T*D0*A; W0 is still a later preconditioner transport. The
module does not certify native kernel construction, context/provenance, complete
coverage, mathematical D, full norm, conditioned gap or physical response.

Three regression tests compare every factored H/G/P endpoint bit-for-bit in
Python float values against the existing scalar dot_interval oracle, for counts
1,7,67940 and seeded mixed-sign centers/nonzero formation errors. They also
check square-sum equality, zero/subnormal cases, and reject absent error vectors,
invalid shapes/counts/denominator/weight bounds/nonfinite centers. Focused
3PASS0.006s. No material result or full-pass admission is implied by these tests.

Next qualified material check: reconstruct actual accepted pilot maxima and
CD0/QD0/U bounds once, run this function on its native summary tile, and require
identity with the frozen H/G/rawP/square endpoint reports. Then measure multiple
tiles including factor scanning and outward scalar transport, before full-proof
cost and full-native-sweep admission. The existing64input restriction remains.

## Final checks and bounded fixture cost

macos_research_checks_v2.py1013testsPASS288.004s, including native fixture
builds/execution;700research Pythonfiles py_compile(doraise=True)PASS;
moment_refinement.py exit0; git diff --check PASS. No separate typecheck
configured. Prior profiling checkpointCI46345034345SUCCESS. Exact-source CI
for this new module follows publication; no actual scientific pilot is accepted
from pending CI.

joint_summary_tile_fixture001_result.json measures synthetic rank58 summary
formation:64columns0.22682720888406038s,256columns0.8905469160526991s;
process peak37666816B (35.92MiB). The JSON field dot_endpoints counts interval
PAIRS (11136/44544), hence twice as many individual numerical endpoints. Input
construction was outside the timer. This measures only pure-Python summary
arithmetic on synthetic inputs, not factor scanning/IO, material validation,
preconditioner transport, exact controls or complete pipeline cost. No forecast
or full-native-sweep admission is inferred. All fixture/test/publication/model
costs are extra overhead;0material kernels and unchanged native ledger
36004.44660149794s/cap36500s. No owned job/watcher remains, and unrelated
Brave/Docker/OrbStack processes were untouched. Scientific goal incomplete.
