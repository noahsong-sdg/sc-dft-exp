# Original saved-U Gram: prospective roundoff-enclosed component

The projected-subspace bound needs an actual Gram enclosure. A point SVD Gram
with nine passing entries does not supply it. Inverting the full U Gram is
unsafe for the observed~1e14 singular ratios. This new component computes
K_s=U_s^T U_s directly from the ORIGINAL binary64 factor, supplies rounding
intervals for every entry, and adopts no inverse or physical response.

## Owning path and arithmetic domain

saved_u_gram.f90 strictly loads original-u-gram-v1 control and n-by-r U with
exact byte size, finite entries, nonempty sides and rank1..64. It checks binary64
format, nearest rounding and gradual underflow support, then dynamically checks
that a volatile half-minimum-normal value survives. It does not alter the
rounding mode or other system settings. Each Gram center uses an explicit
product/add recurrence over the complete side. Compile-O2 -ffp-contract=off
-fcheck=all, no fast-math, extra precision, BLAS substitution or extra threads.
It saves both full Gram matrices, exact per-column max-absolute values, and the
arithmetic/protocol record. Nonfinite output fails, so intermediate overflow
cannot be accepted by the unchanged finite recurrence. No kernel is evaluated.

For n terms and k=2n rounded operations, u=2^-53 and eta=2^-1075, each permitted
rounding obeys absolute error <=u*abs(exact result)+eta. Standard propagation
through at most k operations gives the conservative dot radius

    radius = [k*u*(n*max_abs_x*max_abs_y) + k*eta] / (1-k*u).

Here n*max_abs_x*max_abs_y bounds sum abs(x_i*y_i). One way to see the propagation
is bound all product/add error factors by(1+u)^k<=1/(1-ku), and each absolute
underflow error by that same factor. The bound includes gradual underflow and
requires ku<1 and finite intermediates. Inputs are exact stored binary64 values;
there is no claim that U itself equals an exact physical operator action.

The denominator and radius in gram_dot_enclosure.py are exact Fractions. Each
center+-radius endpoint is rounded outward after exact comparison; max radius
metadata also rounds upward. This deliberately conservative component bound
avoids assuming a well-conditioned full Gram or trusting SVD digits. It may be
too wide for weak directions; a nonpositive projected-Gram lower bound cannot
be used. No direction is silently dropped from the full error remainder.

## Closure and independent readback

temperature_u_gram.py accepts the matched combined benchmark with independent
terminal recheck and successful source CI; replays its original-factor chain;
pins all sources/runtime/compiler/U/control; requires a fresh root, exact cwd/
command/limits and single-thread environment. It returns raw terminalPASS=False.
Only separate terminal receipt/output/input/parent recheck may accept a result.

saved_u_gram_readback.py independently scans original U to verify EVERY native
maximum exactly, then builds all3364 intervals per side. It independently sums
nine selected dots per side with exact Fraction products and sums over ALL
states and requires exact rational containment, not a floating tolerance.
Those18 controls check material execution; all-entry coverage additionally rests
on the inspected same recurrence/maxima and arithmetic theorem. They are not
18 samples relabeled as all-entry numerical re-evaluation.

Tests compile/run the ACTUAL producer on unequal sides and compare EVERY Gram
entry against exact original-factor rational dots; exact maxima checked.
Random signed/canceling/subnormal dots, zero factors, invalid operation bounds,
changed payload shape, corrupted Gram/maxima, stale U/control, fresh-root and
owner/cwd/terminal boundaries are tested. No native source/input/history changed.

## Prospective cost and value

No material run is admitted here. After exact source CI and public prospective
manifest/admission, one60s guard may cover fresh compile/run/exact readback,
quiet120normal-pressure seconds,3GiB RSS/workspace,one owned job,scoped caffeinate
and existing file/disk/log stops. Fixed work is134807*58² dot terms,~62.6MB U,
small matrices and18 exact rational controls. Forecast<30s/256MiB is provisional,
not measured material runtime; use60s hard limit and charge the full guard.
No retry/resume/extension/cap increase. Leave Brave/unrelated workloads alone.

Current native35859.99018979058s/cap36500; worst one60s35919.99018979058s leaves
580.00981020942s. Historical11357.646588s separate; preparation/tests/postprocessing/
quiet/model/publication additional. Success supplies ONE missing bound component
for a conditioned output subspace and later H/G projection. It does not qualify
H/G/kernel/old C errors, full norm/root,4K, response/current/grids/reference or
public cold start. If intervals are unusably wide, record it without replacing
them by point values. Scientific goal incomplete.

Source gate: final3Gram tests PASS0.343s/2owner PASS0.005s; full
`python3.13 research/macos_research_checks_v2.py` PASS875 tests156.726s.
Final634 top-level research Python files compiled with py_compile(doraise=True);
moment_refinement.py and git diff --check PASS. No separate typecheck configured.
Parent preflight3499pins15.347714208066463s/39174144B additional. Earlier
projected-bound source CI46310944204 PASS; it does not qualify this new source.

Review corrected a new report-boundary issue before material execution:
interval tuples serialize to JSON arrays and would compare unequal on terminal
replay. Return lists at this boundary; a full report JSON round-trip regression
passes. Arithmetic and the scalar interval API are unchanged. A custom global
serializer or migrating old artifacts is unnecessary: this new protocol has no
prior material result, and historical files remain frozen.
