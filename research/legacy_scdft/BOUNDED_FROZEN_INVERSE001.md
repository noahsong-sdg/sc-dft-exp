# Bounded frozen preconditioner application001

The next powered-conditioning test must apply the exact chosen stored
Bnew=T B0. Tracing compact_defect_state.actions and block_resolvent.f90 shows
B0=I+U W0 Q^T D0 and each T_s=I+U_s Ws C_s D0_s. Re-solving a small system
would change that chosen operator and omit T. In plain terms, we must multiply
by the saved correction, rather than construct a different correction that
happens to have a similar name. JOINT_COLUMN_ALGEBRA001.md fixes this contract.

New bounded_frozen_inverse_v1.f90 applies those two stages in place in an
h-by-n output array,1<=h<=138,1<=rank<=64, with two nonempty unequal state blocks.
U/Q are n-by-rank,C rank-by-n,W0 rank-by-rank and Ws rank-by-rank-by-2.
All Q^T D0 y coefficients are finished before updating y for B0; each local
C_s D0_s y contraction is finished before updating that block for T. Each
scalar state reduction follows ascending state order; factor sums ascend rank.
The stored matrices may be arbitrary noninverse factors: no U=AQ, exact inverse,
C formation identity, or D0=mathematical phi derivative is assumed. D0 is the
fixed nonnegative stored diagonal defining B, not the true D used in J.

Only two fixed138-by-64 scratch arrays are used:141312B (~138KiB); no state-by-RHS
copy or dense operator is allocated. This avoids another148826928B (~142MiB)
array at the planned138RHS/134807state dimensions. That is a source-level
allocation comparison, not measured whole-solver peak memory or a guaranteed
RSS saving. Frozen old sources/APIs stay unchanged. Inputs must not alias y;
a future owning driver must enforce its immutable factor/output lifetimes.

Shapes, finite inputs/intermediates/results, nonnegative D0 and bounded dimensions
are checked. Failure stops before a success payload; y is not transactional and
must not be adopted after failure. Completion of the forward A sweep remains the
forward owner's obligation. This module neither loads material factors nor
validates their provenance, provides rounding/error enclosures, forms E/powers,
chooses probes, or certifies a norm/root/physical response. Strict single-thread
nearest/gradual/no-contraction arithmetic is still a future material-owner gate.

The separate module is the smallest coherent implementation: it preserves the
chosen frozen operator, avoids full trial copies, and separates the ordinary
multiplication contract from material IO/error qualification. Reusing
stream_inverse_action.solve_small would implement a different B; refitting or
widening historical action protocols has no requirement here.

Five tests compile the actual module with gfortran -O2 -ffp-contract=off
-fcheck=all. Independent exact Fraction dense Bnew=T B0 controls use distinct,
signed, nonsymmetric noninverse W0/Ws factors, nonidentical Q/C, unequal3/4blocks,
and arbitrary RHS. An absolute-factor majorant and conservative gamma bound on
every product/sum path enclose fixture roundoff without fitting a tolerance.
Actual rank64/RHS138 and rank1/RHS1 pass; zero D0 gives exact identity. Empty,
oversize/mismatched factor/output/block shapes, negative D0, NaNs in every input
family and overflow reject without publishing output. Focused5PASS1.309s.
Full local and exact-source public CI remain required before material use.
No material job/build/guard/cap increase admitted;351receiptledger unchanged.
Physical response objective remains incomplete.

Verification scope correction: an initial recursive Python compilation traversed
ignored raw upstream sources and failed on the retained vendor Python2 script
qe/external/fox/wkml/rgb2wkml.py (`print header`). That command was overly broad;
no vendor source was changed. The corrected gate enumerates git-owned plus new,
nonignored research Python files:759py_compile(doraise=True) PASS. The separate
moment_refinement.py replay exits0. This is preserved as a verification failure
and scope correction, not a source bug or a hidden retry. There is no separate
application build/typecheck configured; native compile/run occurs in the tests.

Full local gate PASS:1145tests403.070s (whole403.40s),180387840B peak RSS
(~172.03MiB),zero swaps; all5newnativefixtures ran.759projectPython compile,
moment replay and publication whitespace PASS. Exact-source CI pending.

Exact-source6c8039e public CI46479926420 PASS:1145tests204.089s/10platform
skips,all5nativefixtures ran,momentPASS. Separate saved-factor rounding-price
analysis is documented in FROZEN_ACTION_ERROR_PRICE_RESULT001.md; no material
use admitted by this source gate.
