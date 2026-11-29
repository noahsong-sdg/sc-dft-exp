# Shared-tile H/G and weighted-square core

The exact one-pass bound needs H=C_s D_s A_st, G=U_s^T A_st and
sum_ij(A_st[i,j]D_t[j])² for each orientation. Running the old projection core
once per factor constructs and checks the same normalized tile twice; a third
separate scalar pass would reconstruct it again. The new versioned core shares
each normalized tile and four-column traversal between the two projections.
This targets demonstrated repeated work in the prospective execution path,
not an asserted measured whole-study bottleneck or speedup.

## Execution and invariant trace

cross_projection_combined.f90:accumulate_hg accepts rank-major cd=C*D and
ut=transpose(U), state w/Z/D, two independent raw kernel planes and explicit
contiguous LEFT-row coverage. It constructs exactly the accepted A01 and A10
normalizations, including input-side w and output-side1+Z. Neither plane is
inferred from its partner. In the same normalization loop it accumulates
ordinary binary64 squares with INPUT-side D: RIGHT for A01, LEFT for A10.

The paired NN/NT four-column loops load each normalized tile value once for
both factors. Each output retains the old ascending reduction order and
precision. LEFT outputs are set once at their newly visited rows; RIGHT outputs
accumulate over all visited LEFT tiles. Remainder loops cover1/2/3 final output
columns. The core reuses one right-by-width scratch allocation across the two
orientations; it does not store dense A or pack a doubled factor matrix.

Strict domain boundaries preserve rank1..64, width1..32, matching shapes,
nonempty sides, finite data, positive1+Z, D>=0 and nonnegative accumulated
squares. Initial H/G/raw must be zero; first must equal next; completion advances
next by the exact width. It supplies no automatic retry or malformed-data
fallback. There is no checkpoint/owner protocol in this core alone.

This is a small local alternative to two independent accepted-core calls. It
preserves normalization, arithmetic order and public historical behavior while
avoiding duplicate scratch formation; historical pinned sources are untouched.
A faster BLAS/library substitution would require independent qualification and
would not alone eliminate duplicate normalization. No vendor/library/thread
change is introduced. This choice still requires a measured saved-tile timing
comparison; fusion is not automatically faster on the target CPU.

## Independent verification

The compiler fixture uses -O2 -ffp-contract=off -fcheck=all and compares combined
H/G bitwise to TWO calls of the frozen cross_projection_blocked core, one for
each factor. It uses35+39 states/rank3 with nondyadic trigonometric data.
Independent Fraction fixtures compare EVERY coefficient and both scalar sums
on33+37,34+38,35+39 states. They have signed factors and integration weights,
nonidentity Z, zero and nonzero D, distinct nonsymmetric kernel planes and
all three final-tile remainders. Malformed initial G, negative D, changed coverage,
invalid1+Z and negative stored raw sums fail without a persisted output.

Focused three tests PASS2.271s. No material source/input was loaded by these
fixtures. No full H/G, kernel regeneration, inverse adoption, norm bound or
physical response was produced.

## Storage, timing and acceptance still open

The core stores two rank-by-n outputs and receives two factors. Compared with
H alone, G and its test factor require additional storage. Scratch is shared,
but whole-process peak memory is NOT measured here and no reduction is claimed.
A future fixture owner must account for loader/transposition/baseline copies,
not just this core's scratch. Respect3GiB workspace/group RSS and quiet launch.

Before any material kernel pilot: qualify a separate saved-real-tile benchmark
with both factors, both outputs, independent oriented H/G coefficient controls,
scalar-square controls, bitwise repeated/split coverage and a recorded combined
runtime/RSS. Exact source CI, new fingerprint/control/checkpoint/owner and
prospective admission remain required. Reusing old H-only output identity would
be wrong. No new native run is admitted by this document.

The raw sums and H/G remain ordinary binary64 values. The exact-endpoint oracle
can check aggregate enclosure code, but does not supply formation errors for
these new outputs. Streamed rounding/kernel/input/old C errors must be enclosed
before a norm claim. Full proof and physical-response gates remain open.
Native35827.97162920688s/cap36500, headroom672.02837079312s unchanged;
tests/model/preparation/publication additional. No owned material job/watcher.

Final verification: `python3.13 research/macos_research_checks_v2.py` PASS856
 tests258.312s; focused `python3.13 -m unittest discover -s research -p
 test_cross_projection_combined.py -v` PASS3 tests2.271s. All619 top-level
research Python files compiled with py_compile(doraise=True); moment_refinement.py
and git diff --check PASS. The focused tests actually compile/run both Fortran
cores with runtime checks. No separate project typecheck is configured.
Preceding enclosure source CI46294442528 completed successfully; it does not
qualify this newly added source. New exact-source CI is required separately.
