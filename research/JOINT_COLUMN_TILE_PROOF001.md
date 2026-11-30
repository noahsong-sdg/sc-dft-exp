# Bounded corrected/preconditioned column proof001

The earlier material proof recipe covered only64LEFTinput columns. Its same-side
C subtraction and opposite-side H/G/raw terms were written for that orientation.
Reusing those branches for RIGHTinputs would evaluate the wrong operator. In
simple terms, swapping the input side also swaps which output block receives
each correction; this cannot be inferred from a passing LEFT-only pilot.

joint_column_tile_proof.py implements the explicit chosen operator from
JOINT_COLUMN_ALGEBRA001.md for either input side t, one bounded tile at a time.
It accepts qualified H/G/rawP/raw-square intervals, chosen C_input*D0/Q_input*D0,
mathematical derivative D, chosen W0/Ws, certified Ns and original-U Grams.
All shapes/endpoints and required block matrices are checked. It does not load
or hash material files, infer provenance or complete input/output coverage.

    P=W0*rawP; V=W0*(Q_input^T*D0)
    L_s=N_s*P + W_s*H when s != t, else N_s*P
    Z_s=L_s*D - N_s*V - W_s*(C_input*D0) when s == t
        L_s*D - N_s*V otherwise.

For Bnew*A, each signed block expression is raw+2L^T G+L^T Gram L. For defect
E=I-Bnew*(I-A*D), replace raw by raw*D², G by G*D and L by Z. Same-side raw/G
are exact zeros from the bipartite-A premise. Both block expressions remain
signed. Only their sum is intersected with nonnegativity; a negative combined
upper endpoint is rejected as inconsistent supplied squared-norm bounds.

Native bounded interval products carry matrix transport and Gram*L. Exact
rational scalar interval arithmetic carries column scaling, subtraction and
final block sums before outward endpoint conversion. No inverse identity,
U=AQ identity, D=D0 substitution or same-side term omission is used. W0/Ns are
explicit inputs; rawP is never silently treated as already multiplied by W0.
Neither a small residual nor Gram positivity is inferred from the supplied data.

This is the smallest shared calculation replacing orientation-specific proof
branches. Existing material recipes and accepted artifacts remain unchanged.
It returns per-column Bnew*A and corrected-defect squared bounds with signed
block terms for review. Global K/q0 need all input columns and separately
qualified curvature/projected bounds; missing uncertainty cannot be supplied by
this module. Kernel construction, application-error eta, physical current and
functional/model errors remain outside its qualification.

## Independent verification

The test builds arbitrary dyadic A/U/Q/C and chosen noninverse W0/Ws with2+3
states/rank2, different D and D0, and no U=AQ assumption. It constructs dense
B0=I+U W0 Q^T D0 and block T directly, then evaluates Bnew*A and
I-Bnew*(I-A*D). For BOTH input orientations, every signed block square interval
and every combined column square must contain the independent exact rational
dense squared norm. This detects orientation, same-side correction, fresh-P
and derivative substitutions. A separate case verifies signed block combination
before nonnegativity and rejects invalid input sides/raw squared bounds.
Focused2testsPASS0.373s; native strict interval executable compiled/executed in
the tests. Full gate and any fixture timing are recorded below after completion.

Next actual saved-pilot replay compares BOTH Bnew*A and corrected-defect results
with their accepted64LEFTinput reports. That pilot cannot qualify actual RIGHT
material coverage, because complete RIGHTinputs are not yet generated; the
unequal-block dense fixture covers the algorithmic RIGHT branch. Full native
reader already retains3complete RIGHTkernel controls for eventual complete-run
checks. Full pass still needs a measured owner/closure/cost/budget admission.

## Qualified local source gate

macos_research_checks_v2.py1015testsPASS209.376s, including strict native fixture
compilation/execution;702research Pythonfiles py_compile(doraise=True)PASS;
moment_refinement.py exit0; git diff --check PASS. No separate typecheck is
configured. Prior actual-summary publicationCI46355857982SUCCESS. New exact
sourceCI follows publication; no actual material replay relies on pending CI.

No new material kernels, guard or native compute-cap change; ledger unchanged
at36004.44660149794s/cap36500s and historical ledger separate. All tests/build/
publication/model work is additional validation overhead. No owned job/watcher
remains and unrelated Brave/Docker/OrbStack processes were untouched. No material
runtime/memory forecast is made from the tiny dense fixture. Scientific goal,
complete q0/K/conditioned equilibrium and physical response remain incomplete.
