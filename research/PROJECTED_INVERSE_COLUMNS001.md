# Two-block inverse column arithmetic001

The planned116-direction basis cannot be passed directly to the existing native
interval product: its row and inner dimensions are limited to64. The exact
replacement-inverse formulas also need both BA and defect columns, not just the
previous32-direction Frobenius moments. In simple terms, the larger basis needs
explicit small blocks and complete scalar expressions; changing a limit alone
would bypass the qualified arithmetic protocol.

projected_inverse_columns_v1.bounds supplies that missing arithmetic layer.
It accepts two equal1..64-direction blocks and1..256 input columns, a true
block-diagonal Gram enclosure, explicit projection/basis/derivative enclosures,
raw column-square enclosures and ONE exact stored binary64 K. Four native
products form each K action, and two form each block-diagonal Gram action.
Both BA and defect expressions therefore use12native calls, each with inner
and row dimension at most64. Scalar contractions and block sums use the existing
exact rational interval operations and outward binary64 conversion.

This is explicit composition of the existing native protocol. The native source,
old helpers, accepted material artifacts and public behavior are unchanged.
Gram off-diagonal zeros enforce disjoint side support; negative square uppers
reject contradictory premises. Nonnegative lower clipping uses the true square
invariant, not a repair of a negative upper. Gram positivity and every scientific
formation/context/coverage premise remain the caller's responsibility. Timeout
is per product; a future owner must impose a whole-run guard separately.

The implementation follows PROJECTED_INVERSE_DESIGN001.md:

    BA_j = a_j+Z K v_j,
    E_j = d_j*a_j+Z K (d_j*v_j-z_j).

Each squared norm uses its raw square, cross term and Gram term. No symmetry
of A or K, exact whitening, perfect inverse or U=AQ relation is used. The helper
loads no microscopic data, selects no K and certifies no material norm/root.
It does not transfer the old eta or K. This is the smallest extension because
it reuses the qualified native executable and scalar interval algebra and
leaves all frozen dimension/protocol boundaries intact.

Five focused regressions compile/run the actual strict native interval kernel:
unequal3+4-state/nonorthogonal/nonsymmetric dense B,A,J controls; a real116-rank
case checked against independent dense B/J columns with all12calls58-wide;
interval-corner and zero-correction controls; actual128-rank boundary and
oversized130-rank/257-column rejection; invalid shapes/nonfinite coefficients,
nonzero off-side Gram/negative derivative and impossible square rejection.
Initial test expectations incorrectly required exact zero-product widths; the
existing native kernel deliberately rounds zero products outward. Corrected
assertions require exact-value containment and small width, preserving that
frozen arithmetic. This was a test expectation error, not an arithmetic change.

No material use before the exact source commit passes local final gate and
public CI. Then prospectively register a saved complete-column pilot with
formation errors and independent original-column controls, source/input pins,
measured wall/RSS and public receipt-before-readback accounting. A diagnostic K
can measure arithmetic width/cost but is not a fitted or accepted Nb inverse.
Both orientations and full input coverage remain mandatory before a full norm.
No new material guard/full run, build or cap increase is admitted here. The
scientific goal remains incomplete.

Local final gate PASS:1135tests236.853s (whole237.11s),175767552B peak RSS/zero
swaps;757Python files py_compile with doraise;moment_refinement.py exit0. All
5newtests ran. Native C build/execution is included in those fixture checks;
no separate application build/typecheck configured. git diff --cached --check
is the final publication whitespace gate. These are additional workflow costs,
not material native ledger time. Exact-source public CI follows publication.

Exact source379bd7a5a7c6bcfbd668e1714757b97dde66a5e9 passed public CI
46468986770:1135tests199.486s,10platform skips; all5new tests ran and moment
refinement passed. See projected_inverse_columns001_ci.json.

A separate synthetic arithmetic cost check used116directions and the pinned
qualified native executable. Eight columns took0.155752958s at31571968B
cumulative peak RSS;256columns took2.154347541s at60440576B. Whole process
2.51s/60440576B/zero swaps. Input construction was outside each helper timer.
These figures establish fixture cost only: actual material interval widths,
input loading/formation and whole-study cost remain unmeasured. See
projected_inverse_columns001_fixture_cost.json. No material pilot admitted.
