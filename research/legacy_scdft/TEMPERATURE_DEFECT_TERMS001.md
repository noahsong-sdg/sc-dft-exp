# Why the matched 2 K unweighted defect criterion fails

The accepted native/readback result has complete LEFT row sums above1. The
historical readback reports total absolute sums, which cannot distinguish an
original cross-side kernel term from the inverse correction. Interpreting the
failure from totals alone could lead to dropping a required same-side term,
assuming sign cancellation is a bound, or spending on another failing sweep.
In simple terms, the size alone does not tell us what to change.

The new compact_defect_terms.py replays the accepted selected-defect owner,
checks its published result, then streams the saved C/U/state/three complete
LEFT kernel rows. It computes E=(A+UC)D and disjoint same-side/cross-side absolute
sums, retaining signed E*1 only as a one-direction diagnostic. Each decomposed
sum must reproduce the independently checked parent row within its original
control bound. Input/source identities are recorded and rechecked. No native
kernel evaluation or dense matrix is used; historical producers/readbacks stay
frozen. This is the smallest coherent change: explain the actual saved failure
without changing the inverse, deleting legitimate terms or adding a new sweep.

Real saved-data result:

| LEFT row | same-side abs(UCD) | cross-side abs((A+UC)D) | total | signed E*1 |
|---|---:|---:|---:|---:|
|1|1.83254845718|1.82697642530|3.65952488248|-0.04076576710|
|32|1.08749971142|1.59363194665|2.68113165807|0.03955313278|
|64|1.60016471497|2.24175108222|3.84191579719|-0.04076446617|

Each same-side term already exceeds1. A itself is zero in that block, so cross
orientation/sign choices cannot cancel it across a disjoint absolute row sum.
That does not make the same-side correction a bug: it follows from the tested
B/J algebra. Deleting it would change the tested inverse identity. The signed
row actions are much smaller, showing cancellation on the constant direction;
they are not an operator norm or evidence all directions are controlled.

A fixed relative-gap norm was also screened with positive weights
h_i=hypot(gap_i,2/beta), determined entirely by the accepted state and thermal
scale, without fitting to E. Its row sums are sum_j abs(E_ij)*h_j/h_i,
not the reversed ratio. Values are2.95903346641,2.69797966402,6.13906907178 for
rows1/32/64. This particular weighted-infinity sufficient criterion also fails
these rows. Do not claim every weighted norm or inverse is excluded.

The accepted active state has no zero gap, dk or D; observed min dk is
8.696249089342758e-15 and min D7.880864707166704e-5. These observations are
context, not permission to ignore quadrature conditioning. The helper's chosen
h is strictly positive even at gap zero. A future norm must transport residual,
inverse/roundoff and nonlinear-radius bounds consistently across every state.

The retained result temperature_defect_terms001_result.json binds exact files,
records every component and reconstruction error. Full parent/decomposition
readback46.331935834139585s, peak90406912B (~86.22MiB); additional postprocessing.
Initial exploratory saved-data decomposition1.6117273750714958s/34914304B is
additional preparation. No guarded native cost: total35767.339713748865s/cap36500,
remaining732.6602862511354s; historical11357.646588s separate. Memory pressure
remained normal. No owned native job/watcher or new native admission.

Tests compare nonsymmetric binary-exact Fraction products for same/cross/signed
terms and weighted ratio direction, demonstrate cancellation without dropping
absolute terms, reject nonpositive weights/stale shapes/wrong-side rows and
stale accepted results, and verify once-only output-Z/input-weight normalization
in an isolated owner fixture. The owner fixture mocks parent acceptance; it is
not a full real-QE run. Two focused tests PASS0.004s. Final source gate:
`python3.13 research/macos_research_checks_v2.py`:824tests PASS129.974s,
including native fixture builds; all594research Python files compiled via
`py_compile.compile(..., doraise=True)`;
`python3.13 research/moment_refinement.py` and `git diff --check` PASS.
No separate typecheck is configured. Public CI will run on this publication.

Next assess a different inverse or norm from saved evidence, with explicit
full-space/error-transport requirements, before any native expenditure. Do not
repeat a complete sweep of either demonstrated failing infinity criterion.
Full-space norm, outward rounding, conditioned gap and physical response remain
unaccepted. The objective remains reliable response at2/4/8.05K, justified1%
uncertainty and public cold start; this diagnostic is not completion.

The next cheapest discriminating calculation is a same-side block 2-norm from
all saved U/C/D rows: E_ss=U_s C_s D_s has rank at most58. Thin QR/SVD and a
58-dimensional Gram problem can diagnose that entire block without evaluating
new native kernels or constructing the full dense E. For any fixed positive h,
use F=diag(1/h_s)U_s and G=C_s diag(D_s*h_s); the block is FG. A block singular
norm above1 excludes the corresponding full operator 2-norm criterion; below1
does not control cross-side blocks or nonlinear radius. Rank deficiency,
conditioning, accumulation and eigenpair residuals must be independently
checked. This is a proposed read-only numerical diagnostic, not an admitted
native run or a sufficient bound. No need to rerun a 64-row kernel sample first.
