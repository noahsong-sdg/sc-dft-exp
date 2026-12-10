# Four-column saved-kernel cross projection

The accepted rank-major layout is1.58× faster for the saved-tile contraction,
not the whole material path. The reference NN implementation still traverses
the entire roughly31.5MB RIGHT test factor separately for each of32 LEFT output
columns. This source-level repeated-memory traversal motivates a four-column
blocking hypothesis. No hardware-counter diagnosis or speedup is assumed.

cross_projection_blocked.f90 keeps the accepted oriented A construction and
rank-major C D weights. It updates four output columns before advancing the
reduction index, reusing each loaded test-factor value. Every output coefficient
still accumulates in ascending reduction order, as in the prior rank-major
loops. The one-to-three-column remainder is explicit because the real final
tile has19 rows, and other side sizes need remainders. Private array views are
contiguous complete-row column ranges; no state-square or packed factor copy.
No reduced precision, approximation, extra thread, vendor library substitution
or changed tolerance. Historical accepted source/runtime/results remain frozen.

The standalone benchmark compares original reference TT/TN against blocked
loops,8 ordered repeats each on the SAME saved64-row real kernel input. Input
normalization, two different kernel planes, signed weights, C/D/state and
compiler flags remain identical. It writes a DISTINCT protocol/report and
blocked output, with the unchanged reference output retained for numerical
comparison. Timings include finite/domain/repeat checks but exclude output IO;
whole guarded cost includes compile, IO and readback. Fixed reference-first
order and short duration limit speedup precision and extrapolation.

The independently versioned readback compares every output coefficient,
unvisited zeros and18 original-factor oriented fsum controls with the same
bounds as the accepted layout benchmark. Parent replay requires the accepted
old benchmark, qualified source CI, full independent recorded readback and
matching original resolvent/kernel/state/fingerprint closure. Fresh staging,
exact owner/cwd/limits, immutable pins and terminal receipt/output checks remain.
No complete H, inverse, norm, conditioned equilibrium or physical response is
accepted by this benchmark.

Exact Fraction fixtures compare every coefficient for33/37,34/38 and35/39
sides, rank3, signed C/integration weights, zero derivatives, nontrivial Z,
nonsymmetric kernel planes and every1/2/3-column remainder. Corruption/stale
protocol/coverage checks and isolated owner/freshness controls pass. A separate
nondyadic rank5 fixture matches an explicit ascending-sum original-kernel oracle
BITWISE. That fixture does not compare bits against arbitrary installed BLAS.

An initial nondyadic test against generic -lblas failed bitwise equality on this
Mac. The SDK libblas.tbd explicitly resolves to Accelerate/vecLib, which need
not reproduce the reference reduction order. We corrected the test's premise
by using an independently written explicit ascending oracle, not by weakening
its equality assertion. Real material benchmark still links the pinned static
reference BLAS archive and uses original-factor error controls. No failed
material run, new tolerance or silent library swap occurred.

Focused5tests PASS3.001s. Full source gate, Python compilation, moment replay,
diff checks and exact public source CI precede any real benchmark admission.
Owner tests mock parent/subprocess work; core/oracle fixtures really compile
and execute. No separate typecheck. Actual real benchmark memory/time unknown
until the guard. Preparation/tests/model/publication/quiet/post-readback costs
are additional. Native before35801.910440623615s/cap36500;698.089559376385s remain;
historical11357.646588s separate. No native admission/cap increase here.
Brave/Docker/OrbStack and unrelated studies untouched. Scientific goal incomplete.

Final gate:843tests PASS253.935s;614Python files compile with
py_compile(doraise=True);moment_refinement.py and git diff --check PASS.
Real parent preflight3449pins,15.342077750246972s/35389440B (~33.75MiB),additional.
No owned native job/watcher;no real benchmark yet. Public exact-source CI next.
