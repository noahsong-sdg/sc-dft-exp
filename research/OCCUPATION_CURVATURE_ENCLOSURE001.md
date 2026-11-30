# Uniform curvature of normalized occupation001

## Owning equation and root-cause requirement

The real native occupation factor is phi(d)=d*h(sqrt(xi²+d²))/h(abs(xi)),
h(E)=tanh(beta*E/2)/E, h(0)=beta/2. Checked owning source:
temperature_candidate_readback.occupation and temperature_inverse_inputs.derivative.
This normalization is part of A*phi, not an optional current/mass factor.
A bound on plain tanh'' would miss its energy normalization and would not bound
J(g)-J(g0). The new separate scalar helper preserves those frozen owners and
supplies only a mathematical upper on sup_real_d|phi''(d)|. It does NOT enclose
the native stored D error or supply a kernel/operator norm or root certificate.

## Primary starting identity and our derivation

NIST DLMF4.36.2 gives the cosh infinite product:
[primary identity](https://dlmf.nist.gov/4.36.E2). The following normalized
occupation argument and bound are our derivation, not a quoted NIST theorem.
Log differentiation of that product, with z=beta*E/2, gives

    h(E)=(4/beta)*sum_{n>=0}1/(E²+omega_n²),
    omega_n=(2n+1)*pi/beta.

For x=abs(xi), put a_n²=x²+omega_n² and positive weights
mu_n=a_n^-2/(sum_k a_k^-2). They sum to1. Then

    phi(d)=sum_n mu_n*g_a_n(d),
    g_a(d)=d*a²/(a²+d²).

Direct differentiation gives

    g_a''(d)=2*a²*d*(d²-3a²)/(a²+d²)^3.

For t=d/a, the dimensionless derivative is2t(t²-3)/(1+t²)^3.
Its derivative is-6(t^4-6t²+1)/(1+t²)^4; critical magnitudes occur at
abs(t)=sqrt(2)-1 andsqrt(2)+1. The larger absolute value is
(3+2sqrt(2))/4<3/2, since sqrt(2)<3/2. Endpoints0/infinity vanish.
Consequently |g_a''|<=3/(2a), uniformly in all real d. Termwise differentiation
is justified on compact real intervals by the positive summable mu weights,
|g_a'|<=1 and |g_a''|<=3/(2a0), a0=sqrt(x²+(pi/beta)²)>0.
Taking the weighted sum gives |phi''|<=3/(2a0).

A cheap rational envelope suffices: a0>=x and a0>3/beta because pi>3.
Hence BOTH beta/2 and3/(2x) (x>0) are upper bounds. Their minimum is an upper:

    ell(x,beta)=min(beta/2,3/(2x)) for x>0,
    ell(0,beta)=beta/2.

This keeps all gap magnitudes/sign changes, not just a local linearization or
candidate interval. It is slightly looser than3/(2a0), chosen to avoid any
numerical pi/sqrt/truncated-series dependency when pricing the first nonlinear
operator bound. It already improves the older provisional3/a0 envelope; do not
claim a measured kernel/runtime improvement. Further refinement needs evidence.

## Implementation and verification

occupation_curvature_enclosure.curvature_upper treats finite stored binary64
xi/beta exactly as Fractions, takes exact rational min, and rounds one endpoint
outward. beta positive. Zero energy handled analytically. Positive underflowed
bounds become the least positive float, never exact0. Extreme finite binary64
beta/xi require no overflow-prone intermediate beta² or xi². Boolean/string/
nonfinite/invalid-temperature contexts reject. No production arithmetic changes.

Three focused tests PASS0.020s:240finite changes of the independently evaluated
80-digit Decimal normalized derivative, including zero/small energies, low/high
beta, sign-changing perturbations; exact envelope/outward/negative-energy and
extreme subnormal/huge binary64 cases; invalid contexts. The derivative uses
Decimal exp and sqrt instead of the helper's rational mixture argument.
These falsification checks support implementation; the infinite-product proof
establishes the global mathematical inequality. No sampled finite differences
are substituted for an operator-wide bound. Full source gate recorded below.

For a fixed Bnew, K<=||Bnew A diag(ell)||F bounds Jacobian variation in a
Euclidean ball: each occupation-derivative difference is at mostell_j*|e_j|.
This is an inequality, not a measured/certified K. Actual A/Bnew norms, true
kernel/normalization and residual/derivative evaluation errors must be bounded
separately before using the root feasibility thresholds. Existing D-weighted
raw squares cannot silently be relabeled ell-weighted squares. No material
run, cap increase or root/physical acceptance admitted by this source.

Final local gate:955tests PASS169.885s via macos_research_checks_v2.py;
673research Python files compile; moment_refinement.py and git diff --check PASS.
No native study launched or native compute ledger change. Saved-state application
will be reported separately; source publication alone certifies no material K.
