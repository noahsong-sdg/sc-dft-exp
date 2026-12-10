# Bounded native interval product001

## Problem and choice

The corrected-defect pilot used exact Python Fraction products for N*P, W*H,
N*V, W*C*D0 and the signed Gram expression. One full58-by58-by134807 product
contains453490748 scalar interval terms. Exact rational numerator growth and
Python loops make a64column pilot an unsafe full-analysis cost forecast. In
simple terms, kernel data can be affordable to generate but too expensive to
turn into a rigorous answer with the current proof implementation.

interval_tile_product.c supplies only the missing bounded interval multiply.
It accepts native binary64 interval endpoint matrices A(m,k),B(k,n), rowmajor,
and returns outward C endpoints. m,k in1..64 match the compact-rank invariant;
n in1..256 limits proof processing to a column tile. It owns a standalone
process and sets nearest rounding; observes binary64 evaluation, gradual
underflow and nextafter from zero; rejects nonfinite/unordered input, malformed
shape, truncated/trailing bytes, overflow and nonfinite bounds. No BLAS or
material interpretation is involved. No scientific loader has been switched.

For each term, form four binary64 endpoint products with contraction disabled.
The minimum rounded product, moved one representable value downward, encloses
the exact minimum; likewise maximum upward. Each lower/upper accumulation is
again moved outward after addition. This encloses the interval expression by
induction, including cancellation and underflow. It deliberately also widens
exact operations: zero does not imply an exact zero-width output. Finite-range
exhaustion is rejected rather than converted to an unbounded certificate.
Compiler flags used by tests and fixture: cc -std=c11 -O2 -fno-fast-math
-ffp-contract=off -frounding-math, linking libm. FLT_EVAL_METHOD must be0;
extended intermediate precision is outside this primitive's accepted model.

This was chosen over immediately introducing a directed-rounding BLAS or
center/radius error model because its operation-level containment is simple to
check against the existing exact rational oracle. It preserves that oracle and
does not change stored scientific results. Whether interval dependency is
sufficiently tight remains a separate material test; speed alone is insufficient.

## Evidence and costs

Two tests compile and execute the actual source. Exact Fraction interval
products/sums independently check every output for seeded mixed-sign interval
matrices, rank58 contractions, cancellation, zero, smallest subnormals and
underflowing products. Separate cases reject invalid dimensions, inverted/NaN/
infinite endpoints, truncation/trailing bytes and overflowing arithmetic. Initial
focused run2PASS0.386s; the final full gate tests the final source as well.

interval_tile_fixture001_result.json measures8 synthetic58x58by58x64 products,
215296 scalar interval terms each. First launch0.17787233320996165s; subsequent
launches0.0039363750256598..0.007516749668866396s, including process launch and
binary IO. Compilation0.045301999896764755s. Input113228B/output59392B; working
matrix arrays require172608B (A+B+C interval endpoints). Parent peak27197440B;
child highwater48971776B INCLUDES compilation and is not a separately measured
runtime peak. This fixture is synthetic and is not a material timing, speedup
comparison, full-proof forecast or native sweep admission. Compilation/tests/
fixture/publication are extra validation costs; new material kernels0 and
campaign native ledger unchanged at36004.44660149794s/cap36500s.

Next use: compare the accelerated interval transport with the exact accepted
pilot, measure complete pipeline cost and interval widening, then decide whether
to use it for complete saved-data enclosure. H/G/rawP construction errors,
mathematical D, original U Gram, signed cancellation and complete input/output
coverage remain mandatory. No full-space norm, conditioned equilibrium,
physical response, functional/current validity or full scientific goal is proved.

Final gate: macos_research_checks_v2.py1007testsPASS205.319s, including final C
compilation/execution;695Pythonfiles py_compile(doraise=True)PASS;
moment_refinement.py exit0; git diff --check PASS. No separate typecheck is
configured. Prior complete-owner publicCI46341117757SUCCESS. This primitive's
exact-source publicCI follows publication; no material launch relies on pendingCI.
