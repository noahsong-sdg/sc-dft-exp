# Saved block-correction feasibility

The accepted fixed inverse B has E=I-BJ and same-side blocks
E_ss=U_s C_s D_s. Their measured singular norms exceed one. In plain terms,
the current inverse leaves too much error even within each side independently.
This is a numerical qualification failure, not evidence against a physical
superconducting solution.

The smallest targeted candidate is a block correction. Form the two small
58 by 58 matrices M_s=I-C_s D_s U_s. When invertible,

    T_s=(I-U_s C_s D_s)^-1=I+U_s M_s^-1 C_s D_s,
    Bnew=diag(T_LEFT,T_RIGHT) B,
    I-Bnew J=diag(T_LEFT,T_RIGHT) E_off.

This cancels diagonal error in exact arithmetic while retaining transformed
cross-side error. It does not delete a legitimate term or assume symmetry.
The saved C/P are not a qualified new cross-side defect. Further independent
full-action/norm and nonlinear error-transport checks remain necessary.

The standalone block_resolvent.f90 loads saved factors, forms each M with
reference BLAS, records LU singular status or LAPACK condition estimate and
inverse, and applies T to the saved B R. It evaluates no SCTK kernels and
allocates factor-sized arrays, never a dense state-square matrix. A singular
block produces no inverse or combined corrected residual. A condition estimate
is diagnostic, not a rigorous bound; no inverse is adopted by this program.

block_resolvent_readback.py independently recomputes M using streamed factors
and fsum, checks both matrix inverse products, and reapplies the original
factors to the corrected residual at every state. Inside the native guard,
nine entries per M are checked. Terminal acceptance MUST additionally replay
all 3364 entries per M and record that independent full check separately.
The sampled raw report must remain unchanged. Ordinary binary64 control bounds
are implementation checks, not an outward-rounded mathematical certificate.

The matched owner replays the accepted spectrum parent and its complete
closure, derives active B R from the pinned padded correction, requires fresh
outputs and exact owner/control/compiler/library/source identities. Historical
source and accepted results remain frozen. Source publication and exact CI
must precede any separate prospective material admission.

Exact nonsymmetric rational fixtures verify inverse/correction, diagonal
cancellation and preservation of transformed cross-side error. Deficient
factors, singular matrices and corrupted output are covered. Owner tests
isolate fresh-root, parent acceptance and control contracts; they mock parent
and subprocess work, while core tests really compile and run LAPACK.

Checks: four focused tests PASS (0.600s); full
`/opt/homebrew/opt/python@3.13/bin/python3.13 research/macos_research_checks_v2.py`
832 tests PASS (130.616s). All 602 research Python files compiled using
py_compile with doraise=True; moment_refinement.py and git diff --check PASS.
No separate typecheck is configured. Real parent preflight: 3398 pins,
66867/67940 states, rank58, B R infinity norm 1.6824954557284406e-11 Ry,
52.72381179081276s and 95207424B peak process RSS (about90.8MiB).
Preparation, tests, postprocessing, model and publication costs are additional.

This bounded saved-data diagnostic is preferable to a new kernel sweep because
it tests whether the proposed correction is usable before paying for new
cross-side actions. It is preferable to norm fitting because it addresses the
measured algebraic error directly. Actual material memory/time remain unmeasured.
Native total remains35781.29081608247s/cap36500;718.7091839175264s remain.
No launch, budget increase, retry or inverse adoption is admitted here.
Brave, Docker/OrbStack and unrelated studies are untouched. Physical current,
4K, grids,1% response uncertainty and public cold start remain open.
