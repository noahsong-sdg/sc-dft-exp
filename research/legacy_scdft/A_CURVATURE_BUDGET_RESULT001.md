# Complete saved-A nonlinear transport budget001

The same134807-column stored-kernel A now has an independently replayed bound
C_A=4598.870481885312, sufficient for K_B<=||B||2*C_A for any separately bounded
fixed inverse B. This closes the unpreconditioned pricing input for a replacement
inverse; it neither supplies that inverse nor a conditioned gap or response.

| Input side | Complete columns | Maximum ell-weighted column norm upper | Global maximizing index |
| --- | ---: | ---: | ---: |
| LEFT |66867|4497.579081843756|16467|
| RIGHT |67940|4598.870481885312|118348|

Uniform normalized occupation curvature gives |delta D_j|<=ell_j||e_j||.
The Frobenius norm of A diag(delta D) squared is at most
sum_j ||A[:,j]||2² ell_j² e_j², hence at most C_A²||e||2². This maximum-column
bound is sufficient; the much larger ||A diag(ell)||F is unnecessary. The old
fixed-inverse complete proof already used a corrected maximum-column bound;
this result independently computes the unpreconditioned factor for later B.
The old K6576.8774 cannot be copied to a different inverse.

The primary rechecked3701 accepted-parent/input bindings, both full coverage
orientations, same2K state/beta/rank and curvature payload. Native ordered square
recurrence and exact-stored-kernel normalization errors are enclosed, including
relative thermal-weight error4.428254511642619e-16 and common exact-stored-Z
denominator lower1.0108028722358873. No D-weighted raw squares were relabeled
as ell-weighted ones. Derived local lower/upper column payload2156912B,
SHA256 da1e693ab6ecea5f201ccc5a138dd5f9d33d4c2a4751f5926c70a5f40e9080e3.
This is local scientific input, not newly redistributed microscopic data.

Independent saved replay used separate rational normalization and square-sum
formulas and manual outward conversion. This is not a sampled
check: all269614 scalar endpoints match bit for bit, all134807 ell values are
rederived from xi/beta, and both exact maxima and maximizing columns agree.
It shares the accepted analytic premises and raw data, not a second kernel
implementation. Kernel-construction, uncertain xi/Z/beta and physical-current
errors are explicitly outside this stored-functional bound.

Primary exact public recipe verified at9841feb0860b6ca96853d0166cf34af5e093acd3
before execution:17.15s/52084736B (49.67MiB), zero swaps. Independent recipe
verified at6222f2a2d902328c856d35c10c422315ff6f0622:5.99s/49364992B (47.08MiB),
zero swaps. Both are additional unguarded saved-analysis costs, with no new
native kernels/guard/build or persistent worker. No production source changes;
sources remain identical to0b8d9a2's successful CI46461440391,1130tests and
755 local Python compile checks/moment checks. Recipe compile/diff checks pass;
no redundant full source suite or separate typecheck configured.

The [replacement-inverse design](PROJECTED_INVERSE_DESIGN001.md) now explicitly
states B=I+ZKZ^T, the nonorthogonal Galerkin candidate and exact per-column BA
and defect identities. Eight nonsymmetric3+4-state/nonorthogonal fixtures pass
224 exact norm identities and8 Galerkin controls;8 erroneous identity-Gram
shortcuts fail as required. Published exact recipe27e6227dbec8ccc184f71833e940b7fee211cc81
was byte-verified before running;0.08s/18284544B/zero swaps extra. These are
algebra checks, not material inverse acceptance. New B also needs its own eta;
the prior0.9588 planning threshold used a different inverse's stored eta proxy.

Next qualify an explicit block-composed interval prototype on saved complete
material columns, with all formation errors and original-column controls, and
measure cost/interval width. Existing native arithmetic64-wide limits must
remain explicit. New116-basis full projections or fitting are not yet admitted;
the96-prefix Frobenius obstruction remains valid. Do not spend on a full pass
until this demonstrates an adequate route to both q0 and K and accounts for eta.

Guarded ledger350/new41706.7020919146/42000s unchanged;293.2979080853984s remaining.
Goal remains incomplete: equilibrium conditioning/evaluation/kernel errors,
current/functional,4K, grids, reference,1% total numerical uncertainty and public
cold start still require evidence. Brave/Docker/OrbStack and unrelated work
remain untouched.
