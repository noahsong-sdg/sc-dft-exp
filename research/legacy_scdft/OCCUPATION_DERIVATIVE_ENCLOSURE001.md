# Mathematical occupation derivative enclosure001

## Gap being closed

The fixed preconditioner uses exact chosen stored D0, but the mathematical
Jacobian contains D=phi'(g0). Stored D0 must not be substituted for D without
an evaluation-error enclosure. Native tanh correctness and nearest rounding
of a historical derivative are not supplied by a residual test. This helper
independently encloses the derivative of the same normalized occupation from
exact stored xi/gap/beta. It neither changes the solver nor qualifies uncertain
microscopic inputs, kernel construction, full q0, eta or a physical response.

## Traced formula and positive transport

With E=sqrt(xi²+d²), h(E)=tanh(beta E/2)/E and h(0)=beta/2,
phi(d)=d h(E)/h(|xi|). Direct differentiation gives

    phi'(d) h(|xi|)
       = xi²/E³ tanh(beta E/2)
         + beta*d²/(2E²) sech²(beta E/2).

Both terms are nonnegative. This formula avoids subtracting nearly equal
pieces of h+ d² h'/E. At d=0 the derivative is exactly1, including xi=0;
that analytic branch also avoids a removable E=0 singularity. For xi=0,d!=0
the formula reduces to sech²(beta*|d|/2), an independent tested limit.
Signs of xi/d do not affect the derivative. No stored D0 is an input.

Everything except square root and tanh uses exact Fraction arithmetic.
A60digit Decimal square-root candidate is widened by two adjacent decimal
values in each direction; BOTH resulting rational squares must bracket exact
xi²+d² before use. The exact square checks establish enclosure independently
of the candidate's rounding error. Failure raises instead of accepting an
unqualified root. _tanh_half from thermal_weight_enclosure encloses monotone
tanh at the two positive E endpoints. It uses adjacent correctly-rounded
Decimal.exp results or analytic small/large argument inequalities. Its
large-argument branch supplies a positive-tail allowance, not an assumption
that saturated tanh equals1. Positive factor interval products and the positive
h(|xi|) denominator produce exact rational derivative endpoints; only final
binary64 conversion is outward. No platform-libm tanh premise is introduced.

The existing general interval helpers and thermal enclosure are reused; a new
native derivative implementation or a global precision change would add more
execution paths without addressing the mathematical-versus-stored distinction.
The helper defines one small pure computation, with no material loading or
coverage inference. Adjacent invariants: beta>0; finite inputs; exact zeros;
underflow tails; signs; rational E² without binary64 overflow; final finite
binary64 endpoints enforced by outward. Nonfinite/bool inputs reject.

## Verification and next use

Focused3tests PASS0.007s:60 combinations compared with an independent110digit
Decimal derivative (sech² evaluated through exp to avoid cancellation), exact
zero-gap limits, sign invariance, xi=0 analytic sech², rational square checks
from1e-1200 to1e1200 and invalid-domain cases. The material derivative is not
yet evaluated/adopted by this source change. Full source gate recorded below.

After source publication, use pinned compact gap/xi/beta to enclose D, compare
stored D0 without assuming equality, and feed the intervals into the corrected
column-defect identity. First64input coverage still cannot imply full q0. Any
larger native action requires its own complete coverage/control/cost admission.
No new native run or cap increase is admitted here.

Final gate: macos_research_checks_v2.py971tests PASS173.508s; all684Python
sources py_compile(doraise=True)PASS; moment_refinement.py exit0;
git diff --check PASS. Previous material checkpoint CI46334762034SUCCESS.
Source CI for this helper will run after push and must be green before any
native admission; this source publication admits none.
