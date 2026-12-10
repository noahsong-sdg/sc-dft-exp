# Joint projection core001

## Problem, path and smallest change

The current ordered cross_projection_summary.accumulate_summary normalizes each
kernel orientation, collects CD0*A and U^T*A, and collapses (A*D0)² into two
raw totals. JOINT_COLUMN_ALGEBRA001.md instead requires fresh Q^T*D0*A and
unweighted squared norms for EVERY input column. The old totals cannot recover
those quantities; old stored P cannot be silently relabeled as fresh P. In
plain terms, the old collector discarded information needed by the new proof.

New separate cross_projection_joint.accumulate_joint extends that exact path.
It accepts the additional rank-major qd=Q^T*D0 factor and returns p=qd*A plus
column_square(j)=sum_output A(output,j)² over VISITED outputs. It retains the
old H/G/weighted raw/maxima, with the same ascending reductions, actual native
normalization expression and four-column blocking/tail order. The three
contractions share the same normalized tile. No frozen producer/helper or
persisted result is changed. No inverse, W0 multiplication or error enclosure
is adopted here; p is the fresh RAW projection, not P=W0*p from the joint algebra.

This route collects the missing information during the existing tile traversal
instead of evaluating all kernels twice or retaining a dense operator. Extra
rank-by-state p storage at rank58/count134807 is62550448bytes (~59.65MiB), plus
1078456bytes (~1.03MiB) column squares. qd also needs62550448bytes unless a later
owner demonstrates safe factor-storage reuse. Do not claim reduced whole-job
memory or a new full-pass fit without measuring its actual working set.
The existing native pilot peak was about1.09GiB; that is not a new memory forecast.

## Domain boundaries and coverage

The routine enforces matching factor/result/column-summary shapes; finite
contexts, positive normalization denominators, nonnegative D0/squares/maxima;
contiguous32-or-shorter LEFT tiles; and zero initial summaries. Negative signed
kernel/factor contributions remain allowed. Updated summaries are checked for
nonfinite overflow. Caller supplies the frozen qd multiplication and its error
bound; the routine does not infer its lineage or accept a missing factor.

For visited first m LEFT inputs, each LEFT input has all RIGHT outputs, while
RIGHT inputs have only first m LEFT outputs. Only m=left supplies full coverage.
No maximum/norm from the incomplete side can be adopted as full. Existing pilot
producer also needs a versioned change to preserve first64 kernel controls when
running beyond64, rather than losing them in full mode. No full producer is
implemented or admitted by this core publication.

## Independent checks

Three focused tests cover unequal1/3 and33/37,34/38,35/39 sizes, tile remainders
and four-column tails. An independent Python ordered calculation checks every
new raw projection coefficient and column square on signed dyadic fixtures.
Native direct/two-call frozen H/G/raw and next index are compared bit for bit;
nondyadic fixture also verifies old output bits. Seventeen rejected contexts
cover old initial-state/order/normalization failures plus new stale p/squares,
negative/nonfinite squares, nonfinite qd and truncated qd/p/column arrays.
No persisted format is altered; truncated shapes model missing old summaries.
The fixtures qualify implementation arithmetic, not Nb input/operator errors.
Final full gate recorded below. No separate typecheck configured.

## Next measured gate

Create a versioned saved-tile owner/driver/readback which loads accepted matched
Q/U/C/state and actual native weights, enforces strict round-to-nearest/gradual
underflow arithmetic, benchmarks old versus new summaries, preserves original
H/G/raw/maxima and independently checks qd/p/column squares. Prospective bounded
admission and exact-source green CI are required before the native benchmark;
whole guarded time including build/failure must be charged. No kernels should
be recomputed. Use actual native weights, not a recomputed first-pass fallback.
Price extra contraction/working-set cost before any full joint-pass admission.
No source-only speedup, full norm, nonlinear K, root or physical claim is made.


## Actual matched-input preflight001

joint_projection_input_preflight001.json rechecks all3575 accepted pilot parent
identities before/after. Matched compact Q/W0/U/state are present with their
accepted bytes and sizes; actual emitted native weights and both first32/next32
kernel controls match accepted result identities. Thus the saved-tile benchmark
can use the actual weights and chosen fixed preconditioner factors, without
recovering an absent Q or recomputing thermal weights. This verifies availability
and identity only; factor multiplication, kernel construction errors, benchmark
runtime/working set, complete output norms and physical validity remain open.
Read-only analysis8.012382166925818s/31326208B (~29.88MiB),0newnative kernels;
serialization/publication extra. Native35966.87766783158s/cap36500 unchanged;
533.1223321684229s headroom. No owned heavy study/watcher or unrelated changes.

Exact one-shot preflight recipe (requires accepted local parent inputs):

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
start=time.perf_counter();out=R/'joint_projection_input_preflight001.json';assert not out.exists()
m,r,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
root=Path(m['compact']);n=sum(m['counts']);rank=m['rank'];job=Path(m['cwd'])
assert m['statepath']==str(root/'compact-state.bin') and m['temperature_kelvin']==2
selected=[]
for name,size in (('compact-q.bin',8*n*rank),('compact-w.bin',8*rank*rank),('compact-u.bin',8*n*rank),('compact-state.bin',40*n)):
 path=root/name;item=identity(path);assert pins[str(path)]==item and item['bytes']==size;selected.append(item)
for name,size in (('cross-weights.bin',8*n),('cross-kernel-1.bin',32*m['counts'][1]*2*8),('cross-kernel-2.bin',32*m['counts'][1]*2*8)):
 path=job/name;item=identity(path);assert item==r['outputs'][name] and item['bytes']==size;selected.append(item)
check_pins(dict(files=list(pins.values())))
report=dict(scope='Read-only matched saved-input lineage preflight; not a benchmark or operator bound',
 counts=m['counts'],rank=rank,beta=m['beta'],temperature_kelvin=2,
 checked_parent_identities=len(pins),selected_inputs=selected,
 matching_Q_and_W0_present_in_accepted_parent=True,actual_native_weights_available=True,
 saved_first64_kernels_available=True,new_native_kernel_calls=0,
 full_space_norm_certified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report,indent=2))
```

Final source gate:3focused tests PASS1.580s; full961tests PASS172.380s via
macos_research_checks_v2.py, including native build fixtures.676research Python
files compile; moment_refinement.py and git diff --check PASS. Prior source
cd005bd CI46330313895 SUCCESS. New source CI must be green before any native
benchmark admission; this publication admits none.
