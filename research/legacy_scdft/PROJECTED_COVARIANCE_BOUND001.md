# Small covariance summaries for projected operator bounds

## Traced missing evidence

The accepted stable projectedGram supplies a,b but not the other arguments
to projected_error_bound.operator_bound. cross_projection_combined.accumulate_hg
produces ordinary H/G/raw floats; it supplies neither their rounding errors
nor the subsequent Y=S^T(G+K L)D formation error. Treating those values as exact
would hide the load-bearing numerical uncertainty. In simple terms, a stable
basis is useful only if the projected numbers are accurate enough too.

projected_covariance_bound.covariance_bounds adds the two projected norm inputs
from a small direct-dot covariance summary and explicit per-row error bounds.
This is conditional arithmetic support, not a material result or new producer.
Historical sources/manifests/results stay unchanged. No material computation
or source admission is implied.

## Exact perturbation and roundoff accounting

Let stored computed Yhat have ncolumns and prows. Independently establish
max_j|Yhat_ij|<=m_i and |Y_ij-Yhat_ij|<=e_i for the TRUE intended projection.
The e_i must include all relevant upstream H/G/K/L/D/S arithmetic/input errors;
this helper does not derive them. They are mandatory arguments, including an
explicit zero only when independently justified.

Compute each covariance center by ascending finite binary64 product/add
recurrence, nearest rounding with gradual underflow, no contraction/reordering
and at most2nrounded operations. The previously qualified gram_dot_enclosure
radius bounds the difference from exact sum_j Yhat_ij Yhat_kj. Additionally,

 |sum_j Y_ij Y_kj - sum_j Yhat_ij Yhat_kj|
    <= n*(m_i*e_k + e_i*m_k + e_i*e_k).

The proof expands (Yhat_i+Delta_i)(Yhat_k+Delta_k) and sums absolute bounds.
The helper combines both radii exactly as rational numbers and rounds interval
endpoints outward. Symmetry intersections and Gershgorin give an upper bound
on lambda_max(Y Y^T)=||Y||2². The lower diagonal trace bounds ||Y||F² from below.
PSD supplies an independent zero trace lower bound if interval uncertainty
makes the raw lower trace negative. This is not clamping a negative computed
squared norm into a certificate. Negative upper diagonal or eigenvalue bounds
contradict a covariance and are rejected. No positivity of its smallest
eigenvalue is required: projected Y may be rank deficient.

Only p-by-p covariance centers and two p-vectors are needed as input to the
helper. A future producer can accumulate these small summaries while streaming
Yhat columns, avoiding retention of all p*n interval entries. This design does
NOT establish how those summaries/row maxima/error bounds will be produced,
measured memory savings or complete-pass runtime. n remains the number of
projected INPUT columns, not the original output-state count.

## Why this choice and its limits

A covariance norm bound reuses a rank-scale matrix and the already tested
direct-dot roundoff model. Exact endpoint contractions of every projected
entry would retain much more data/work; a full factor inverse remains unsafe.
Gershgorin can be conservative and need not improve every bound. A better
rotation or spectral enclosure would require its own demonstrated need and
qualification; no fallback eigenvalue/SVD point is substituted.

Five focused tests pass: independently exact nondyadic/cancellation covariance
entries, exact2x2PSD check of spectral upper and trace lower; all16signed
formation-error corners of a2x2input; absolute-underflow enclosure andzero
trace bound; invalid counts/shapes/errors/nonfinite/negative covariance; and
an end-to-end operator_bound fixture with fullFrobenius>1 but corrected bound<1.
The last test covers scalar wiring without claiming any material certificate.

Material gate: actual H/G/raw enclosure instrumentation, Y formation bounds
and covariance producer/readback still needed. Old C, stored inverse residual,
A/kernel/input formation, full orientations and same-side terms remain required.
A good norm bound would then support nonlinear error transport, not alone the
current functional,4K,reference,1% grids or public cold start. Goal incomplete.

Final local verification: focused5testsPASS0.004s; full
python3.13 research/macos_research_checks_v2.py PASS884tests150.627s, including
native build fixtures. All638researchPythonfiles compile via
py_compile(doraise=True); moment_refinement.py and git diff --check PASS.
No separate typecheck configured. No new native study cost/admission.
