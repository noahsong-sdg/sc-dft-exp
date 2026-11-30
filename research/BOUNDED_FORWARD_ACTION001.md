# Bounded forward-action arithmetic001

The powered-inverse design needs137fixed norm probes and one residual/phi RHS.
The historical enrichment action path caps13RHS and computes an extra P output.
It cannot supply the required batch as-is. In simple terms, the existing routine
is for a smaller, different calculation; changing its limit would alter a frozen
qualified protocol without separating the new scientific contract.

bounded_forward_action_v1.f90 is a separate56line ordinary-arithmetic module.
accumulate_forward accepts1..138RHS in direction-fast r-by-n storage, both
independent kernel planes, exact supplied weights/Z centers and ascending LEFT
tiles of width1..32. It applies A to arbitrary vectors; no D/D0, inverse or
projection is implicitly introduced. RIGHT outputs accumulate ascending LEFT
inputs; each LEFT output reduces ascending RIGHT inputs once. The scalar
normalization matches the native kernel convention. Calls advance next only on
success; require_complete requires next=left+1 before any full action is adopted.

The interface rejects mismatched shapes, nonfinite data/results, negative
thermal weights, invalid denominators, stale initial outputs, repeated/skipped
coverage and partial completion. These enforce actual data/coverage invariants.
It allocates no dense operator or trial copy and calls no BLAS/interval kernel.
The ordinary binary64 arithmetic still needs error enclosure and immutable
material ownership before use as a certified action. No parent/input loading,
compiler/build owner, material execution, norm adoption or residual acceptance
is supplied. The old13RHS routine and every accepted native source stay intact.

This is the smallest first implementation split: a bounded A-action kernel with
an explicit138limit, independent of historical P and inverse logic. Reusing a
small-system solve would implement a different B; widening enrichment would
couple unneeded P work and its frozen13RHS protocol. Frozen Bnew=T B0 application,
D-vs-D0 errors, action interval transport and material ownership are separate
required steps. No new API claims those prerequisites are fulfilled.

Five focused regression tests compile/run the strict native module and compare
outputs to independently constructed nonsymmetric dense A products, using exact
rational dot sums plus an explicit ordered-roundoff allowance. Unequal35/37
blocks exercise32+3tiles and a tail;1/3and1RHS test the small boundary. The
actual138RHS boundary passes and0/139reject. Zero coupling completes with zeros.
Stale/repeated/skipped/partial coverage, invalid shapes/normalization, empty
sides, nonfinite inputs and overflow must fail before a success payload is
written. Test compilation uses -O2 -ffp-contract=off -fcheck=all. These are
synthetic arithmetic checks, not material timing or error qualification.

Final focused gate5PASS.610s. Full local regression/compile/moment checks and
exact-source public CI must pass before any material use. No new native guard,
material study, build or cap increase admitted.351receiptledger unchanged;
new41706.9638246228/42000s,remaining293.0361753772013s. Scientificgoal incomplete.

Local final gate PASS:1140tests290.352s (whole290.68s),179666944B peak RSS,
zero swaps; all5newtests ran.758Python files py_compile(doraise=True)PASS;
moment_refinement.py exit0; native strict compile/run included in fixture suite.
No separate application build/typecheck configured. Publication whitespace check
PASS. These are additional workflow costs; no material guard charge. Public
exact-source CI remains required before material use.

Exact-source GitHub CI46477299413 PASS at39e81ff:1140tests,10platform skips;
all5newnativefixtures ran, moment replay PASS. Source qualification is arithmetic
only. Synthetic full-state-size partial64LEFT fixture:138RHS,336494592B peak
(~320.91MiB),zero swaps,.64151CPU s accumulation,1.34621s wholecompile/run.
Independent constant-kernel outputs match exactly. Two full RHS arrays use
148826928B each; one32column kernel tile34785280B. No actual kernel generation,
B application, full coverage, error enclosure or complete-study timing measured.
No material run admitted or ledger change.
