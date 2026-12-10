# Thermal normalization arithmetic enclosure

## Traced missing uncertainty

cross_projection_native_pass forms each thermal quadrature weight as
w=dk/2*tanh(beta*abs(xi)/2)/abs(xi), with xi=0 limit dk*beta/4.
cross_projection_summary forms A_ij=-kernel_ij*w_j/(1+Z_i). The saved-entry G
rounding enclosure treats the already rounded A as exact; it does not cover
these operations. Ordinary agreement with another libm tanh call cannot bound
its error. In simple terms, two matching numerical answers may share the same
unmeasured rounding uncertainty.

thermal_weight_enclosure supplies independent outward weight and -w/(1+Z)
intervals for EXACT stored finite binary64 xi/dk/beta/Z. It does not change
native execution or assume libm correctly rounded. Kernel/input/interpolation
uncertainties remain separate. Do not equate the same-state scalar normalization
with all matrix entries: A uses input xi/dk and OUTPUT Z, often different states.
normalization_interval therefore accepts those arguments explicitly.

## Endpoint construction and evidence

All input binary64 values become exact Fractions. Let x=beta*abs(xi).
For0<x<=2^-40, tanh(x/2) lies between x/2-x^3/24 and x/2. The lower inequality
follows by differentiating tanh(y)-y+y^3/3 and using0<=tanh(y)<=y. At xi=0 the
limit is evaluated exactly. These branches avoid catastrophic subtraction for
subnormal/tiny arguments. For x>=128, e>2 implies exp(-x)<=2^-128; hence
(1-q)/(1+q)<=tanh(x/2)<=1 with q=2^-128. No uncontrolled decimal exponent or
silently exact saturation is assumed.

For middle arguments, the exact rational x is rounded down/up to50-digit
Decimal arguments. Correctly rounded exp at the negated endpoints is expanded
by one adjacent decimal value in each direction. Monotonicity brackets exact
q=exp(-x); rational (1-q)/(1+q) then brackets tanh(x/2). Subsequent division,
quadrature scaling and1+Z normalization are exact rational operations with
binary64 endpoints rounded outward. Normalization uses already outward-rounded
weight endpoints, so their rounding is included. Nonfinite endpoints/overflow,
nonpositive beta, negative dk or1+Z<=0 reject. No guessed error constants.

The library premise is Python3.13's documented correctly rounded exp and
adjacent-representable next_minus/next_plus semantics:
[decimal documentation](https://docs.python.org/3.13/library/decimal.html#decimal.Decimal.exp).
This is a declared software arithmetic dependency, not experimental validation.
The explicit Decimal contexts isolate the evaluator from caller precision and
rounding settings. No global context is changed.

Four focused tests PASS0.001s. An independent positive rational Taylor series
bounds exp(1), with tail<=2/81!, then bounds the thermal result and negative
normalizer; sign symmetry, zero xi/dk, subnormal inputs, threshold values,
large-argument tail, huge beta/xi product without binary overflow, hostile
ambient Decimal context, domain violations and finite-endpoint overflow tested.
Historical source/pinned artifacts untouched. No material norm or physical
response accepted and no native study/budget extension admitted.

## Next actual input use

A saved-state scan can now compare native-rounded weights to these intervals
and supply actual per-input weight errors. Combining that with exact output
1+Z denominators, kernel bounds and individual multiplication/division rounding
is still necessary before upgrading saved-entry G intervals to mathematical-A
intervals. Derivative D and CD/H/raw/M formation uncertainties and full coverage
remain required, as do nonlinear error transport and the physical-response gates.

## Thermal weight interval source qualified locally

New thermal_weight_enclosure gives outward w and-w/(1+Z) for exact stored
xi/dk/beta/Z, without assuming native libm tanh correctly rounded. Explicit
50-digit Decimal exp endpoint/adjacent-value bounds, exact rational arithmetic,
analytic tiny-argument/large-tail branches. Actual A uses input weight/outputZ;
no kernel or derivative uncertainty silently removed.4focusedPASS0.001s;full
python3.13 research/macos_research_checks_v2.py PASS913tests185.281s including
native build fixtures;652Pythonfiles compiled(doraise=True),moment_refinement.py
and git diff --check PASS. No separate typecheck configured.
See research/THERMAL_WEIGHT_ENCLOSURE001.md. No material application yet;sourceCI
pending. Native35917.76106216558s/cap36500 unchanged;tests/prep additional.
Goal incomplete; no study/admission/cap change.
Previous corrected-cross source8912b7b CI46320365472 PASS909tests160.510s+moment.
