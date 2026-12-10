# Saved same-side block spectral diagnostic

The matched fixed inverse fails unweighted and fixed gap-scaled infinity
criteria. The saved term breakdown shows same-side corrections alone above1.
That does not establish a failed operator2-norm: absolute row sums can be much
larger than singular norms. A global same-side test can use all saved rows at
rank58 without recomputing any SCTK kernels. In simple terms, we can test a
different error measure using data already paid for.

For positive diagonal scaling h, the same-side block is

    diag(1/h_s) E_ss diag(h_s) = F G,
    F = diag(1/h_s) U_s,
    G = C_s diag(D_s*h_s).

Thin SVD F=L Sigma V^T reduces its singular norms to those of
Sigma V^T G because L has orthonormal columns. The new standalone
block_factor_spectrum.f90 computes these two SVDs with pinned reference LAPACK,
including rank-deficient/zero F. It retains no dense nside-square matrix. A top
right input direction is reconstructed from the second SVD, then the ORIGINAL
U/C/D/h factors are applied to it independently of that SVD transformation.
A zero block has singular norm zero and a defined unit coordinate witness.
No singular-value truncation, assumed symmetry, kernel evaluation or inverse
adoption occurs.

The new block_factor_readback.py independently checks singular ordering,
first-factor singular-vector orthogonality, nine original-factor Gram entries,
unit witness norm, the original-factor action at EVERY output state and its norm
against the largest singular value. It uses streamed columns/chunks and retains
ordinary-binary64 control bounds; it does not claim outward rounding or a full
backward-error theorem for LAPACK.

The matched temperature_block_spectrum.py first replays accepted defect001 and
its published verdict, binds all parent outputs and the exact2K/rank58 state,
configured compiler and reference BLAS/LAPACK archives. Fresh staging derives D
and three fixed positive h arrays from that state:

- unit: h_i=1;
- gap_thermal: h_i=hypot(gap_i,2/beta), the previous fixed relative-gap scale;
- quadrature_derivative: h_i=1/sqrt((1+Z_i)*w_i*D_i), with
  w_i=dk_i/2*tanh(beta*abs(xi_i)/2)/abs(xi_i), limit beta/2 at xi_i=0.

The quadrature/derivative choice is a diagonal change of variables only; no
self-adjointness or reciprocity of the two kernels is assumed. It requires a
strictly positive measure at every active state, with explicit rejection rather
than clipping zero/negative measures or fitting a floor to E. No scaling is
optimized against the observed defect. Parent replay rederives these arrays
bitwise and checks the complete closure before terminal result acceptance.

The fresh native owner pins input/control/compiler/library/source files,
compiles the one diagnostic program, runs all three modes and independently
checks outputs. Its prospective guard is90s, quiet120s,3GiB caps and one-thread
BLAS/OpenMP, with no automatic retry/extension. It records native compilation,
outputs and source identities. This document admits no native run or cap change.
The historical source, runtime and accepted results remain frozen. New source
and exact public admission are required before launching.

A same-side singular norm above1 numerically excludes that full operator2-norm
criterion: restricting input to that side and projecting output onto it cannot
increase the norm. A block norm below1 says nothing sufficient about the missing
cross blocks or nonlinear radius. This is a diagnostic, not a full-space norm,
conditioned equilibrium or physical response certificate. It is preferable to
another64-row sample because it uses EVERY row in both saved same-side blocks,
and preferable to a dense matrix or new kernel sweep because their cost buys no
additional information for these low-rank blocks.

Tests use closed-form nonsymmetric rank-one, full-rank weighted permutation and
zero-block norms, plus independent original-factor witnesses. Corrupted witness
or singular-vector payload, stale shape/control and nonpositive scaling reject.
Owner tests isolate current-parent/fresh-root, positive-measure, derived-input
replay, exact owner/cwd and output freshness contracts. The owner fixture mocks
compilation/parent acceptance; numerical core tests really compile and run LAPACK.
Four focused tests PASS0.421s. Final gate:
`python3.13 research/macos_research_checks_v2.py`:828tests PASS130.117s,
including real native fixture builds. All598research Python files compiled with
`py_compile.compile(..., doraise=True)`; `python3.13 research/moment_refinement.py`
and `git diff --check` PASS. No separate typecheck is configured.
Real accepted-parent preflight passed3346pins/counts66867,67940/rank58 in
47.39018112514168s, peak91734016B. Positive quadrature-derivative h ranges
4.145655265486943..824841.1576775669; gap-thermal h ranges
2.533451001277588e-5..2.153660906556103e-4. This is additional preparation, not
a native cost or material spectrum. Public source CI is required before launch.

Memory remains O(n*rank), with at most factor-sized arrays, not O(n^2). Actual
material peak/time must be measured under the guard; no estimate is an accepted
resource result. The native ledger remains35767.339713748865s/cap36500,
732.6602862511354s remaining; historical11357.646588s separate. Readbacks,
preparation/tests/model/publication costs remain additional. Brave/Docker and
unrelated studies remain untouched. Reliable response at2/4/8.05K,1% uncertainty,
physical current and public cold start remain open: the goal is incomplete.
