# Version3 native joint producer

## Root cause and change

The owning native v2 run_full_map reads the compact state and stored C, builds
ordered32-column kernels, and calls accumulate_summary for H/G, weighted raw
squares and maxima. It releases Q and emits no fresh Q^T D0 A or unweighted
column squares. Its kernel controls are emitted only if stopat==64, so a full
run loses the independent first64control payloads. Those outputs cannot support
the fresh BnewA/E identities now used for certification.

In simple terms, running the old driver longer would still omit quantities
needed to check its result. Version3 keeps the same operator/tile/native-weight
path and calls the independently tested cross_projection_joint collector.
It retains/transposes Q, forms rounded QD0 alongside CD0, and writes raw
p=(Q^T D0)A plus each unweighted A-column square. W0 is NOT applied: downstream
outward analysis must bound rounded QD0/A/dots then transport chosen stored W0.
Both directional blocks are included; the collector preserves ascending
reductions and final short tiles. Complete mathematical derivative D is a
separate bound, not substituted for stored preconditioner D0 here.

Version3 saves the first two kernel tiles whenever reached, including a full
sweep; it does not save the whole interaction matrix. All new payload and control
names are checked for freshness before reading/allocating the compact state.
Protocol and metadata are v3; stale v2 controls reject. Metadata remains the last
checkpoint write, and a checkpoint alone never implies guard/result acceptance.
Historical v2 sources/manifests/results are immutable. A separate Makefile selects
joint collector before the new driver against source-built reference libraries.
No Accelerate, fast math, FMA or kernel/basis approximation is introduced.

This reuses the existing qualified joint collector instead of adding a second
native accumulation implementation. Versioning prevents changing a source pinned
by historical receipts. The changes are confined to the missing quantities and
controls; no unrelated native orchestration refactor is included.

## Coverage, resources and verification

Complete coverage requires completed==LEFTcount, next==LEFTcount+1 and a valid
terminal receipt. A partial run's RIGHTinput columns have only partial LEFToutput
coverage. Zero unused LEFTcolumns in p/squares are checked in the fixture and must
not be accepted as computed data. Full65/67-state rank3 fixture independently
checks both projection orientations and every column square, including final
one-column tail; full/pilot first64kernelcontrols match byte-for-byte. Existing
inherited tests check H/G/raw/maxima against independent sums, coverage metadata,
state/shape/control/rounding/truncation boundaries and stale artifacts. New tests
reject old protocol and each new stale payload without overwriting it. Actual
make-n plan checks joint compilation before v3, no old summary/v2 or Accelerate,
and explicit -ffp-contract=off. The exact seven-test final/full results follow.

At actual n134807/r58, QD0 and p each add62550448B; column squares1078456B.
These are storage estimates, not a measured full native peak or host-pressure
reduction. Q/U are released after transpose; no dense n-by-n matrix is allocated.
Existing every1024column checkpoint schedule now writes three rank-by-n arrays,
so extra checkpoint IO/wall cost must be included in a prospective full admission.
The saved joint microbenchmark's1.5034× summary cost is not a whole-run wall
forecast. Native work remains35992.47109883124s/cap36500; no cap increase/run
is admitted by this source change.

Next slice: versioned material owner/readback with full coverage, actual emitted
weights, fresh projection/square controls, preserved kernels, exact source CI,
fresh root/receipt/guard and independent persisted recheck. Price one full sweep
and any prospective campaign-ceiling extension only after that qualification.
No full norm/root/physical response is established by producer fixtures.

## Final gate

macos_research_checks_v2.py (includes all7version3tests, actual compiled native
fixtures and new make-n plan):

```text
----------------------------------------------------------------------
Ran 978 tests in 190.506s

OK
```

All685researchPythonfiles py_compile(doraise=True)PASS; moment_refinement.py
exit0; git diff --check PASS. Prior corrected-defect checkpoint
CI46335716391SUCCESS. Version3sourceCI will run after push; verify exact-source
green before material execution. Pressure level1 observed during regression.
No native material work/new kernel calls/cap change.
