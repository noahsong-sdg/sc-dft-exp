# A one-pass bound stronger than full Frobenius

A full Frobenius bound can exceed1 even when the operator2norm is below1.
Stopping the entire conditioning route on that sufficient criterion alone would
be too weak. Conversely, projecting through the inverse of the complete U Gram
matrix is numerically unsafe here: saved unit-U singular ratios are about
1.50e14 LEFT and1.07e14 RIGHT. These are numerical point diagnostics, not exact
rank certificates. Directly forming/inverting U^T U squares that conditioning
in exact arithmetic. Source/input identities and the measured ratios are in
temperature_u_factor_condition001.json; no new factorization was run.

## Exact inequality, without assuming an exactly orthonormal computed basis

Let E be any finite rectangular real error block, and Z any full-column-rank
matrix in its output space. Suppose INDEPENDENTLY JUSTIFIED bounds establish

    a I <= H=Z^T Z <= b I,     0<a<=b.

Define Y=Z^T E and X=H^(-1/2)Y. Then Q=Z H^(-1/2) is orthonormal,
X=Q^T E, and P=Q Q^T is an orthogonal projector. Orthogonal output decomposition
gives, for every unit input v,

    ||E v||² = ||X v||² + ||(I-P)E v||²
             <= ||X||2² + ||(I-P)E||F².

Also ||(I-P)E||F²=||E||F²-||X||F². Positive-definite H bounds imply

    ||X||2² <= ||Y||2²/a,       ||X||F² >= ||Y||F²/b.

Consequently

    ||E||2² <= ||E||F² + ||Y||2²/a - ||Y||F²/b.

Take the minimum with the independently justified full Frobenius square upper
bound. This is a bound on the ORIGINAL E. Choosing a smaller well-conditioned
Z subspace does not truncate E or silently discard its omitted U directions;
the full Frobenius remainder retains them. A nonpositive Gram lower bound
cannot be used. A projected scalar expression below zero indicates inconsistent
supplied bounds and must not be clamped into a certificate.

## Reuse of the prospective H/G pass

For a cross block E=(A+U L)D, choose Z=U S using only well-conditioned selected
U directions. No inversion of the full rank58 Gram is needed. With K=U^T U,

    H = S^T K S,
    Y = S^T (G + K L) D,       G=U^T A.

The previously proposed pass already collects G, H_cross=C D A, and weighted
raw kernel squares; K is a saved-factor contraction. H_cross must not be
confused with this small projection Gram H. L and the full Frobenius square
come from that same pass. Thus this stronger inequality needs no second
kernel sweep or third kernel projection. It does add small-system/narrow-matrix
norm work, storage and enclosure formation; those costs must be measured.

For the full corrected inverse, apply it separately to the TWO oriented base
cross blocks. Add the separately bounded V C D imperfect-inverse residual and
previous C/projection/formation errors per TEMPERATURE_ONE_PASS_BOUND_ALGEBRA001.md.
Do not forget same-side residuals. The restricted screen instead included its
stored R C in the one cross block; neither convention permits dropping error.

Selecting S from leading saved singular directions is a prospective construction,
not a material-qualified orthogonality claim. H must be bounded from the actual
Z/factors; a stored SVD point or nominal identity is not an eigenvalue enclosure.
Small singular directions remain in E's Frobenius remainder. Do not divide by
all58 singular values or announce exact rank from floating-point SVD output.

## Implementation and independent evidence

projected_error_bound.operator_bound consumes FIVE independently justified
scalar bounds: full Frobenius square upper, Y operator square upper, Y Frobenius
square lower, and Gram eigenvalue lower/upper. Exact Fraction arithmetic
combines their binary64 endpoint values; final square and sqrt round outward
using the previously tested endpoint helper. It supplies no missing material
input errors and explicitly leaves material_norm_certified=False.

Four focused tests PASS0.001s. Exact dyadic E=diag(13/16,13/16,1/64) has full
Frobenius square>1, yet the projected bound is<1. A separate nonorthogonal Z
example derives Gram endpoints by exact Gershgorin sums and Y spectral upper
by induced1/infinity norms, without assuming Z^T Z=I. Full/loose subspaces,
underflow, invalid Gram bounds and inconsistent negative squares are covered.
This demonstrates a stronger sufficient criterion, not a niobium norm result.
No material operator bound is evaluated by these tests.

Final verification: `python3.13 research/macos_research_checks_v2.py` PASS870
 tests167.433s; focused `python3.13 -m unittest discover -s research -p
 test_projected_error_bound.py -v` PASS4 tests0.001s. All629 top-level research
Python files compiled with py_compile(doraise=True); moment_refinement.py and
git diff --check PASS. No separate typecheck configured. Native build fixtures
are included in the full suite; this scalar Python implementation launches none.
