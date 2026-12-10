# Outward global gap sensitivity for signed moment response001

## Traced need and smallest change

The actual2K response uses raw signed SECOND moments. The older
response_gap_transport.infinity_gap_lipschitz accepts states with a velocity
coefficient squared; it cannot represent an arbitrary signed moment without
altering its meaning. The measured negative mean-velocity closure confirms that
substituting a squared mean would change this diagnostic. The new separate
moment_response_gap_transport.lipschitz_upper accepts exact absolute summaries,
leaving both historical helpers and the production response unchanged.

In plain terms, a bound on the wrong velocity representation cannot certify the
observable we actually computed. The summary form retains signed quadrature
via absolute values and costs no new kernels, optimizer or interval dependency.

## Derivation in exact arithmetic

For fixed real xi,d, E=hypot(xi,d), u=beta*E/2, let
T=beta*(sech²(beta*xi/2)-sech²(u)) and
H=4*(tanh(beta*xi/2)-xi/E*tanh(u)). The continuous extension is used at E=0.
The declared fixed-moment functional is

    S(d) = sum w*(T*m2+H*h)/(V*Q²).

For real gaps of either sign,

    |dT/dd| <= beta²*2/(3sqrt(3)) < (2/5)*beta²,
    |dH/dd| <= beta.

First, derivativeT=beta²*(d/E)*sech²(u)*tanh(u); |d|/E<=1 and
max_{0<=t<=1}t(1-t²)=2/(3sqrt(3)). The rational2/5 is larger since27>25.
Second, derivativeH=4*xi*d/E³*g(u), g=tanh(u)-u*sech²(u).
g(0)=0,g'=2u*sech²(u)*tanh(u)>=0 and g<=tanh(u)<=u.
Using |xi*d|<=E²/2 gives the beta bound, including the continuous zero limit.
Triangle inequality and mean value theorem therefore give

    |S(d+e)-S(d)| <= L*||e||inf,
    L = [(2/5)*beta²*sum|w*m2| + beta*sum|w*h|]/(V*Q²).

V,Q,beta must be positive; sums nonnegative and must cover the declared support
in exact arithmetic or from independently justified upper bounds. All constants,
summary combinations and normalization are exact Fractions, followed by one
outward binary64 endpoint. No rounded sqrt, transcendental evaluations or
assumed positive signed quadrature enter this coefficient. Finite endpoint
overflow and invalid domains reject. Empty support permits L=0.

Resolved native terms use w=dx0,m2=raw second,h=raw curvature. The separate
single-state branch uses w=dk,m2=dxq²,h=d2xq BEFORE division by Q, so its same
V*Q² normalization is retained. The functional fixes these stored moment/band/
assignment arrays and temperature. Perturbations of weights, bands, moments,
Q/volume, temperature, current functional and omitted support are not included.

This gives a finite-ball global bound, not a local derivative estimate or a
conditioned gap radius. The actual binary64 response center also needs an
independent response-evaluation error allowance before certification. Physical
current/vertex/geometric and continuum uncertainties remain separate. No1%
whole-response or physical-material acceptance follows from this source.

## Verification

Three focused tests PASS0.022s:240finite perturbations against independent
80-digit Decimal exponential/square-root response, with signed second moments,
signed weights/curvatures, xi=0 and finite perturbations through zero; exact
rational summary/scaling/outward endpoint and subnormal checks; invalid domain/
nonfinite/type/overflow rejection. No regression mirrors only the formula.
Full suite/compile/moment/diff gates recorded after terminal completion.
No material calculation or budget extension admitted by this helper.

Final local gate: macos_research_checks_v2.py948tests PASS170.255s including
compiled native fixtures; all669research Python files compile; moment_refinement
and git diff --check PASS. No separate configured typecheck.
