# Energy-aware global-in-gap moment sensitivity001

The measured global sensitivity coefficient~3.8e7 loses the native energy
information: it assigns the largest thermal/curvature derivatives to all states.
The smallest targeted refinement retains fixed xi while still allowing EVERY
gap coordinate to change arbitrarily, including sign changes. No solver radius,
local linearization, guessed gap cutoff or physical approximation is introduced.
Old accepted sources/results remain unchanged.

For the same exact fixed-moment functional S=sum w*(T*m2+H*h)/(V*Q²), put
x=abs(xi), u=beta*sqrt(x²+d²)/2. Previously established bounds are
|T'| <=(2/5)beta² and |H'|<=beta. In addition:

    |T'| <=4beta² exp(-beta*x),
    |H'| <=8/(5x) for x>0.

First use |d|/E<=1, tanh(u)<=1 and sech²(u)<=4exp(-2u), E>=x.
Second use g(u)=tanh(u)-u sech²(u)<=1 and maximize
x*abs(d)/(x²+d²)^(3/2) over abs(d)>=0. Its maximum is
2/(3sqrt(3)*x), at abs(d)=x/sqrt(2); multiplying by4 and using27>25
bounds8/(3sqrt(3)*x) by8/(5x). At x=0 retain beta.
These are uniform finite-ball bounds, not derivatives just at the candidate.

No library exp is needed. With n=floor(beta*x), e>2 yields
exp(-beta*x)<=2^-n. Define ncap=min(n,1075): weakening the upper bound
keeps denominators computationally bounded; it NEVER discards a tail or turns
its positive bound into exact zero. All products, floor, min and constants are
exact Fractions. The smaller global/energy bound for each derivative is rounded
outward to binary64. Then each signed term's abs(w*m2)*Tupper+abs(w*h)*Hupper
is summed exactly and divided by exact V*Q², with final outward rounding.
Intermediate derivative endpoints must fit finite binary64; overflow rejects.

Streaming terms avoids a second state-sized copy. Rounding each derivative
bound before summation also keeps summary denominators dyadic instead of
accumulating unrelated rational1/x denominators. It conservatively enlarges the
bound; no undocumented cancellation, signed-weight positivity or factor switch.
Resolved terms and the separate native single-state branch use their unchanged
stored moments. Bands, temperature, geometry, moments and support stay fixed.

Four focused tests PASS0.022s:240independent80-digit finite perturbations over
signed moments/weights, zero/small/large energies and gap sign changes; exact
outward floor-boundary/sign/tail checks including x=1e308; exact streamed-sum/
normalization containment; invalid/nonfinite/overflow cases. The huge-energy
case verifies a positive retained thermal tail. Full regression/build/moment/
compile gates are recorded after completion. No response-evaluation error,
actual gap radius, grid/physical uncertainty or numerical1%acceptance supplied.
No kernel calculation or new allocation admitted by this source.

Final local gate: macos_research_checks_v2.py952tests PASS169.758s including
compiled native fixtures; all671research Python files compile; moment_refinement
and git diff --check PASS. No separate typecheck configured. Prior global-bound
source CI46327681445 independently verified SUCCESS.
