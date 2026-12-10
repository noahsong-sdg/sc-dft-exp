# Saved real-kernel test of rank-major cross projection

The corrected inverse requires H_st=C_s D_s A_st. Its mathematical identity
and why old P cannot supply H are in TEMPERATURE_TRANSFORMED_CROSS_OPERATOR001.md.
The previous complete P pass recorded about242s of contraction CPU versus443s
kernel CPU. The native ceiling has only709.28s left. This motivates testing
contraction layout before regenerating kernels or widening the budget.

The old streamed_defect_core.accumulate_p stores test weights as n×rank and
calls reference DGEMM with TT and TN operands. The candidate cross_projection_core
stores the same signed weights as rank×n, already the layout of C. Its NT and
NN products compute identical finite algebra. In simple terms, the candidate
changes how weights are laid out for multiplication, without changing their
values or using a different mathematical approximation. Better speed is a
hypothesis until measured. Historical source and native results remain frozen.

The benchmark loads C into the rank-major array and scales it by the accepted
D in place, avoiding a separate C copy. It builds a transposed copy only for
the reference comparison. Both variants use the SAME pinned reference BLAS,
compiler flags and two saved kernel planes. No vendor substitution or extra
threading. Matrix dimensions stay rank58×134807; no dense state-square matrix.
The scalar A01/A10 normalization is preserved exactly, including signed
integration weights, input-column w and output-row1/(1+Z). The two kernel planes
are independent; no reciprocity assumption or extra D is introduced.

Each variant runs the same saved first64-row workload eight times, zeros its
own outputs and requires repeated outputs to be bitwise identical within that
variant. Timing includes clearing, finite/domain and repeat checks; output IO
is outside each recorded variant timing but remains inside the native guard.
All8 repeats are one serialized saved-data microbenchmark, not8 independent
material calculations. The fixed reference-first order and short workload
limit precision and extrapolation of any speedup.

The independent readback compares EVERY coefficient (including zero unvisited
LEFT columns). A conservative global absolute scale bounds the reference-versus-
candidate tolerance, derived from absolute signed-test sums and oriented kernel/
weight/Z maxima. It separately reconstructs18 coefficients using original kernel
planes, C,D,w,Z and fsum with their actual absolute-term bounds. These independent
controls distinguish normalization/orientation mistakes from roundoff. They are
ordinary binary64 controls, not outward rounding or a full H certificate.

The owner requires the accepted block-resolvent closure and full3364-entry
matrix replay, then matches the saved pilot and C-owner fingerprint,2K/rank58
context, state/derivative bytes, compiler/libraries and both saved kernel hashes.
Fresh staging pins control/source and exact derived context. Run requires exact
cwd/owner/resource limits and fresh outputs. Terminal acceptance requires a
matching PASS receipt, complete source/input/output identities, replayed parent
and control, independently persisted readback and architecture/library records.
All benchmark variants and compile/readback inside the guard count as native
cost despite no newly evaluated SCTK kernels. A separate exact public admission
and qualified source CI are required before real-data execution.

Tests really compile both variants and compare ALL coefficients to exact
Fraction values for unequal35/39 sides, rank3, signed weights/C, zero derivatives,
nontrivial Z, distinct kernel orientations and a short final3-row tile. They also
exercise stale protocol, invalid coverage and corrupted output. Owner tests
isolate parent rejection, fresh staging, consumed-control changes, exact owner,
output freshness and no false full-H/inverse acceptance; subprocess and material
parent acceptance are mocked there. Core fixtures are actual native runs.

Real final parent preflight:3427pins/counts66867,67940/rank58/stop64/repeats8,
3.15461662504822s/37814272B (~36.06MiB). Earlierpreflight3.7456984161399305s/
31801344B is additional too. Focused4tests PASS0.876s. Full source gate and
public CI must pass before admission. No separate typecheck is configured.

This is the smallest demonstrated-bottleneck candidate: test data layout using
existing reference arithmetic before adding a vendor dependency or threading.
A real speedup would qualify only this saved-tile contraction, not total kernel,
solve, full H, response or upstream compute. A failure/slowdown ends this layout
candidate without more kernels. Native total currently35790.71774099892s/
cap36500;historical11357.646588s separate. Preparation/tests/model/publication/
quiet/post-readback costs additional. No cap increase, fresh kernel, inverse
adoption, physical result or full pass admitted. Brave/Docker/OrbStack untouched.

Final local gate:838tests PASS132.152s;finalfocused4tests PASS0.767s after
context-binding refinement (earlier0.876s). All610research Python files compile
with py_compile(doraise=True);moment_refinement.py and git diff --check PASS.
Public exact-source CI remains required before material staging/admission.
