# Signed projected-norm enclosure oracle

The exact identity in TEMPERATURE_ONE_PASS_BOUND_ALGEBRA001.md contains a signed
cross term. Ordinary binary64 totals can lose a near-zero remainder; silently
clamping a negative squared norm would hide missing rounding control. This is
the root mathematical problem addressed here, not a claim of an observed bug
in the frozen material programs (which explicitly disclaim certification).

New block_frobenius_enclosure.py supplies a small reference oracle for

    raw + 2 sum_kj v_j² L_kj G_kj + sum_jkl v_j² L_kj K_kl L_lj.

Every leaf is an ordered finite binary64 interval supplied by the caller.
Each endpoint is converted to an exact Fraction; interval addition,
multiplication and squaring then use exact rational arithmetic. Conversion of
the FINAL signed endpoints to binary64 is checked against the exact rational
and adjusted by nextafter only when inward. Overflow is rejected. An interval
straddling zero is preserved; a wholly negative interval remains negative and
is evidence of incompatible supplied data if a squared norm was intended.
The oracle does not repair or reinterpret inputs.

For a nonnegative squared upper endpoint, sqrt_upper checks the returned
binary64 root by an exact rational square and steps upward if necessary. Its
postcondition is checked explicitly. No unverified transcendental interval
implementation or global rounding-mode mutation is introduced.

This is preferable for small independent controls to borrowing the material
BLAS reduction order or inserting an unexplained relative tolerance: neither
would establish the signed enclosure. It deliberately supplies no bulk runner,
material loading, general interval solver or changes to pinned historical code.
Exact endpoint propagation is too expensive for the intended rank58 whole
material workload; a compiled/bounded aggregate implementation must be checked
against this reference before use, with its cost measured separately.

## Evidence and remaining assumptions

Tests enumerate scalar interval corners and interiors against an independently
written rational polynomial, compare the projected formula with a separately
assembled dense rank2 squared norm, exercise a nonsymmetric Gram input without
silently enforcing symmetry, and cover signed/zero-crossing weights. Exact
cancellation, a negative signed result, product underflow, upward square-root
minimality, invalid shapes, nonfinite/reversed endpoints and overflow are tested.
The dense comparison uses dyadic data so no assumed input conversion error is
hidden in point intervals. Interval corner controls exercise nondyadic
binary64 endpoints as their exact stored values.

This oracle encloses ONLY the expression of the supplied intervals. Point
intervals around computed H/G/K/L/raw do NOT cover their formation error.
The streamed protocol still needs input/kernel error, H/G projection error,
Gram/small-inverse arithmetic, previous C formation error and nonlinear
residual transport. The V C D imperfect-inverse correction is a separate
required term; it is not included in this projected-cross-block function.
An upper bound above1 remains inconclusive for operator2norm contraction.

No material result, new native pass, full norm, conditioned root or physical
response is claimed. Native ledger35827.97162920688s/cap36500 unchanged;
672.02837079312s headroom. Tests/preparation/model/publication are additional.
The preceding exact-algebra source CI46293830522 was observed in progress;
this new source requires its own CI. No owned material job/watcher is live.


## Budget correction and decision

TEMPERATURE_ONE_PASS_BOUND_ALGEBRA001.md incorrectly wrote632.02837079312s
remaining; the correct subtraction36500-35827.97162920688 is
**672.02837079312s**. The accepted result/receipt ledger total is unchanged.
Preserve the historical document and read this explicit correction alongside it.

An illustrative use of historical cumulative kernel CPU443.021856s and
projection CPU241.801075s gives443.021856+2*241.801075/2.1522819239705107
=667.7146086612546s. This mixes different workloads and CPU/wall conditions;
it is NOT a qualified forecast. Even that arithmetic leaves only4.313762s
before build, guard, output and other work. It does not justify a new full
pass. A measured combined saved-tile implementation must establish a credible
whole-guard margin before spending native budget on another material pilot.
The source algebra CI46293830522 subsequently completed successfully.

Verification: `python3.13 research/macos_research_checks_v2.py` PASS852 tests
258.906s. The sixth dense-integration test was added after that suite's discovery;
final `python3.13 -m unittest discover -s research -p test_block_frobenius_enclosure.py -v`
PASS all6 tests0.005s. All618 top-level research Python files compiled using
py_compile(doraise=True); moment_refinement.py and git diff --check PASS.
No separate build/typecheck configured for this Python-only reference change;
the full suite includes native build fixtures. No historical source changed.
