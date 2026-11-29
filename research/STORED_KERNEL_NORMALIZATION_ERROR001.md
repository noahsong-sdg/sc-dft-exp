# Native normalization error for frozen stored kernel entries

## Root cause and exact target

The actual native weight comparison bounds |what-w|/w, but an A entry is formed
with additional arithmetic: p=fl(-Khat*what), qhat=fl(1+Z), ahat=fl(p/qhat).
Using the weight bound alone as an A bound would omit product, denominator and
division errors. In simple terms, accurate weights still pass through rounded
arithmetic before they become matrix entries.

stored_kernel_normalization_error.entry_error combines that missing arithmetic
with the measured weight bound. It consumes mandatory coverage maximum|ahat|,
lower bound q_min on exact1+storedZ and epsilon with |what-w|<=epsilon*w,
w>0 and0<=epsilon<1. It targets a=-Khat*w/(1+storedZ), where Khat and Z are
EXACT STORED binary64 inputs. Kernel construction/uncertain xi/dk/Z/beta and
D errors remain outside this result. This is not a claim that physical kernel
uncertainty is zero. A uses INPUTweight_j and OUTPUTZ_i; separate output-side
q_min and coverage maxima are required for the two orientations.

## Bound derivation

Assume the qualified native binary64 nearest/gradual/noFMA path and finite
intermediates. Let u=2^-53, eta=2^-1075 and a0=-Khat*what/q. Since finite stored
binary64 Z>-1 has1+Z>=2^-53, the denominator sum is normal. Its relative error
is at most u. Product/division errors each have relative part<=u and absolute
underflow allowance<=eta. Bounding the two numerator factors and denominator
factor by gamma=3u/(1-3u) gives

    |ahat-a0| <= gamma*|a0| + alpha,
    alpha = eta*((1+u)/(q_min*(1-u))+1).

The upward relative extremum is(1+u)^2/(1-u)-1<=gamma; the downward one is
1-(1-u)^2/(1+u)<=gamma. The product's absolute underflow error is amplified by
at most(1+u)/(q_min*(1-u)); division contributes eta. No relative-only
underflow argument is used.

The weight premise implies |w-what|<=t*what with t=epsilon/(1-epsilon).
Consequently |a-a0|<=t*|a0|. Also
|a0|<=(|ahat|+alpha)/(1-gamma). Combining yields

    |ahat-a| <= ((gamma+t)*max|ahat|+(1+t)*alpha)/(1-gamma).

Exact Fraction arithmetic and final outward binary64 rounding implement this
formula. Nonfinite inputs, negative maxima/errors, impossible stored-Z lower
bounds, epsilon>=1 and finite-endpoint overflow reject. No silent error defaults
or kernel/input assumptions added. This scalar a posteriori bound is chosen
over another tile pass because accepted maxima and actual weight errors already
supply its inputs; no change to the native operator or precision is necessary.

## Independent evidence and remaining work

Four tests PASS0.003s: actual rounded multiply/add/divide compared to exact
rational targets with both weight-error signs, signed kernels, near-singular
storedZ denominator and subnormal products; all64independent relative/absolute
rounding sign combinations; retained underflow when computed A=0; invalid
bounds and overflow. The exact corner test exercises the mathematical error
model independently of the native simulation. No Nb bound from fixtures alone.

Apply to accepted pilot coverage, then include A formation in G dot intervals
and raw weighted-square bounds. CD/H/M/Y and true derivative/kernel/input
uncertainties remain required for the full conditioned-root/current/1%response.
No material run, budget extension, physical prediction or complete-coverage
claim is admitted by this source. Actual scientific goal remains incomplete.

Local final gate: 940 tests PASS178.251s using macos_research_checks_v2.py;
663 research Python files compile; moment_refinement self-check PASS;
git diff --check PASS. No separate typecheck configured.
