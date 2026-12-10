# Saved complete-column screen: the 2 K inverse remains unresolved

The accepted pilot saves64complete LEFTcolumns of P=Q^T D A, while its RIGHT
columns are partial. Tracing accumulate_p shows why: each visited LEFTcolumn
sums over all RIGHTstates with A10 in one tile. RIGHTcolumns accumulate over
visited LEFTrows and still miss the rest. Requiring a complete P before looking
at any defect entry would discard useful saved information. In simple terms,
part of the answer is already complete even though the whole matrix is not.

For complete columns only, form C(:,j)=W(P(:,j)-Q(j,:)^T), then
E0(i,j)=(A0(i,j)+U(i,:)C(:,j))D(j). This agrees with I-B(I-A0D), including
same-side UC terms. A0 is zero for LEFT-to-LEFT entries; RIGHT-to-LEFT entries
use saved kernel orientation2, input-column finite-T weights and output-row Z.
No symmetry, omitted same-side correction, partial RIGHTcolumn or new kernel
value is used.

New temperature_partial_defect.py replays accepted pilot001 with its frozen
owner, compares the accepted public result, verifies consumed input/output
identities, reads only complete columns and selected Q/U rows, then rechecks
consumed identities. Its result binds public parent records, control file,
actual compact/kernel/P payloads and exact source SHA. It retains no full Q/U/P
matrix. To find promising rows cheaply, it streams U to score the triangle
envelope sum_r |U_ir| sum_j |C_rj D_j|. It selects the largest8scores per side,
plus fixed first/middle/last rows:22unique rows for this material. This screening
score is not an outward norm bound or an exhaustive row search.

Result temperature_partial_defect001_result.json:
- Complete LEFTcolumns1:64 only; no partial RIGHTcolumn used.
-22selected rows; largest partial absolute row sum0.004204065632021645 at
  compact row47248 (LEFT). The fixed six-row maximum was0.0022671407473275214.
- Ordinary partial sum exceeds1:false. Full-space norm measured:false.
- Outward error bound, sufficient contraction, conditioned gap and physical
  response flags:false.

The result does not reject the fixed inverse. It also cannot establish q<1:
missing columns add nonnegative absolute contributions, and most rows were not
evaluated. Scaling this partial sum into a supposed full norm would be invalid.
Even a partial value above1 would be an ordinary-float diagnostic until the
necessary evaluation/rounding error is bounded. Current data provide neither a
conditioned equilibrium nor a reason to assert the route succeeds or fails.

This is the smallest coherent cheap screen: reuse complete saved columns and
tested algebra, rather than evaluating another kernel sweep or calling a replay
an inverse certificate. Streaming the correction envelope prioritizes rows
without storing U. It was added because the initial fixed-row sample was weak;
it improves the screen's coverage, not its mathematical completeness.

Exact Fraction controls independently form the full nonsymmetric B/J identity
with an arbitrary nonsymmetric chosen W; they verify every sampled defect
entry and nonzero same-side correction. Actual native2K thermal-tail fixture
outputs verify saved file orientations/indexing and against an independently
indexed synthetic kernel. Changing incomplete RIGHTcolumns leaves the result
unchanged. Tests reject truncated/stale kernel payloads and nonfinite screening
values. Focused3tests PASS2.321s. One initial test expected a locally generated
nonfinite error, but the frozen streaming reader correctly rejected the value
first; the test now asserts the shared nonfinite boundary.

Final source-bound postprocessing took15.17260895902291s, peak RSS58671104B
(~55.95MiB), including accepted-parent replay and identity checks. The prior
fixed-row exploratory read took15.511544291861355s/58245120B; both are additional
postprocessing costs. No native kernel/guard action ran. Native ledger remains
35012.19199429112s/cap35300;287.80800570888096s remain. Test/source/quiet/model/
publication and historical costs remain separate; no energy/dollar claim.

A complete first pass's naive first64CPU scaling is711.85s before later defect/
rounding work, already beyond that remaining allowance. Do not auto-expand the
cap from this non-rejection. Next compare a targeted informative complete-column
probe and a full-pass admission on expected information gain, numerical route
viability and whole cost. No additional native action is admitted by this note.
Physical current/functional interpretation,4K/grids/reference/1% uncertainty and
public cold start remain separate open gates. Scientific goal incomplete.

Final checks: `python3.13 research/macos_research_checks_v2.py` passed813tests
in122.714s, including native builds. All584research Python files passed
`py_compile.compile(..., doraise=True)`. `python3.13 research/moment_refinement.py`
and `git diff --check` passed. No separate typecheck is configured. The focused
command was `python3.13 -m unittest test_temperature_partial_defect -v` from
research cwd. No production source changed after the source-bound final read.
