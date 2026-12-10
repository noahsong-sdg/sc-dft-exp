# Normalized stored-kernel G and partial raw bounds: result001

## Accepted scope and finding

Using accepted native cross pilot v2 and original stored-U Gram002, all3712
RIGHT-output/first64LEFT-input G entries now enclose exact thermal normalization
of frozen stored kernels. Stored U, Z and D are exact binary64 inputs to this
conditional target. Kernel construction and mathematical derivative errors are
NOT included. Both orientations cover4348160pairs each: first64LEFT outputs
against allRIGHT inputs, and allRIGHT outputs against first64LEFT inputs.
Unvisited rows cannot be extrapolated. No full-space norm, conditioned root or
physical response is certified.

Root cause of the earlier missing error: stored A dots bounded summation only;
native tanh weights and multiply/add/divide normalization also round. In plain
terms, precisely adding approximate entries does not make the entries exact.
The scalar a posteriori normalization bound uses measured native weight error,
accepted A maxima and output-Z denominator minima. This avoids another native
sweep while retaining underflow and denominator rounding. Exact rational corner
checks independently test the bound; they do not substitute for Nb provenance.

Actual native relative weight error upper4.428254511642619e-16;
maximum A formation error for complete G columns6.733879728282331e-18.
Largest reported G interval width3.0813324114475904e-10 (diagnostic binary64
width, not a separate outward certificate). Partial raw squared sums:

- LEFT-output/RIGHT-input: [0.03051212441373795,0.03051212447412734].
- RIGHT-output/first64LEFT-input: [0.01917512211800265,0.019175122156336617].

All3597merged input identities checked before/after. Public machine result
normalized_g_raw001_result.json includes every G interval, scalar formation
bounds, raw intervals and exact input/source identities. Parent manifests and
independent readbacks establish counts/rank/coverage/native arithmetic. Raw
binaries remain local; public cold-start rights/input ancestry are still open.

## Cost and verification

Saved-data Python wall11.384153707884252s, process peak41304064B (~39.39MiB).
Timing ends before JSON serialization/publication; source checks, full tests,
hashing/publication outside this measurement are additional. Zero new native
kernel calls; native total35965.964857998624s unchanged, cap36500, remaining
534.0351420013758s. This is a small-memory analysis, not a measured reduction
against an equivalent predecessor workload or a system memory-pressure claim.
Brave/Docker/OrbStack and unrelated jobs untouched; no study/watcher launched.

Source445e16999a650d203bd8a6d7b49b1856b0a8e5ab published before analysis.
Local940tests PASS178.251s; all663research Python files compile; moment_refinement
self-check PASS; git diff --check PASS. No separate typecheck configured. Source
CI46324981422 was in progress at analysis time; no claim of green until verified.

Next: CD/H/M/Y error transport, kernel and true derivative uncertainty,
complete-coverage cost/value decision, and independent physical-current/4K/grid/
reference/public-cold-start gates. No automatic full sweep or cap increase.

## Exact saved-data recipe

Run from repository root using Python3.13. Output must not already exist.

```python
import json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'research'))
from compact_tile_material import accepted
from block_factor_readback import vector
from stream_inverse_action import column
from inverse_material_run import identity,check_pins
from block_frobenius_enclosure import outward
from stored_kernel_normalization_error import entry_error
from contraction_summary_enclosure import dot_interval,square_sum_interval
from gram_dot_enclosure import radius
R=Path.cwd()/'research';start=time.perf_counter();out=R/'normalized_g_raw001_result.json';assert not out.exists()
pm,pr,pins=accepted(R/'native_cross_pilot_v2_001_manifest.json',R/'native_cross_pilot_v2_001_result.json','material','native-cross-pilot-readback.json')
gm,gr,gpins=accepted(R/'original_u_gram002_manifest.json',R/'original_u_gram002_result.json','gram','original-u-gram-readback.json')
for k,v in gpins.items():
 if k in pins and pins[k]!=v:raise ValueError('Conflicting factor identities')
 pins[k]=v
left,right=pm['counts'];n=left+right;rank=pm['rank'];width=pr['measured']['completed_left_rows']
assert [left,right,rank,width]==[66867,67940,58,64]
assert gm['counts']==pm['counts'] and gm['rank']==rank and gm['upath']==str(Path(pm['compact'])/'compact-u.bin')
assert gr['measured']['input_factor_treated_as_exact_binary64'] is True
assert pr['measured']['all_h_coefficients_bitwise_equal']==rank*n and pr['measured']['all_g_coefficients_bitwise_equal']==rank*n
root=Path(pm['cwd']);groot=Path(gm['cwd']);state=vector(Path(pm['statepath']),5*n)
paths=[root/'cross-g.bin',root/'cross-amax.bin',root/'cross-summary.bin',groot/'block-2-maxima.bin',Path(pm['statepath'])]
for p in paths:assert pins[str(p)]==identity(p)
amax=vector(paths[1],n);summary=vector(paths[2],6);umax=vector(paths[3],rank)
with paths[0].open('rb') as stream:centers=column(stream,rank*width)
weight=pr['measured']['native_weight_error_bound'];assert weight['all_native_weights_compared']==n and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper'];assert epsilon is not None and 0<=epsilon<1
qleft=outward(1+F(min(state[3*n:3*n+width])),False)
qright=outward(1+F(min(state[3*n+left:4*n])),False)
aerrors=[entry_error(amax[j],qright,epsilon) for j in range(width)]
gintervals=[dot_interval(centers[j*rank+k],right,umax[k],amax[j],0.,aerrors[j]) for j in range(width) for k in range(rank)]
raw=[]
for plane,(maximum,q,diagonal) in enumerate(((max(amax[left:]),qleft,max(state[4*n+left:5*n])),(max(amax[:width]),qright,max(state[4*n:4*n+width])))):
 ae=entry_error(maximum,q,epsilon)
 ve=outward(radius(1,maximum,diagonal)+F(ae)*F(diagonal),True)
 raw.append(dict(orientation=('LEFT-output/RIGHT-input','RIGHT-output/first64LEFT-input')[plane],
                 pairs=width*right,maximum_native_A=maximum,minimum_output_denominator=q,
                 A_formation_error_upper=ae,weighted_entry_error_upper=ve,
                 squared_sum_interval=square_sum_interval(summary[plane],width*right,summary[plane+2],ve)))
check_pins(dict(files=list(pins.values())))
r=dict(target='stored kernels normalized with exact thermal weights and stored Z; stored U/D exact',
       g_orientation='RIGHT-output/first64LEFT-input',g_rows=rank,g_columns=width,
       all_g_entries_enclosed=rank*width,g_intervals_fortran_order=gintervals,
       A_formation_errors_by_left_input=aerrors,maximum_A_formation_error_upper=max(aerrors),raw=raw,
       actual_native_weight_relative_error_upper=epsilon,minimum_right_output_denominator=qright,
       kernel_error_enclosed=False,mathematical_derivative_error_enclosed=False,
       full_space_norm_certified=False,physical_response_verified=False,
       inputs=[identity(p) for p in paths],sources=[identity(R/p) for p in ('stored_kernel_normalization_error.py','contraction_summary_enclosure.py','gram_dot_enclosure.py')],
       checked_input_identities=len(pins),wall_s=time.perf_counter()-start,
       process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ('g_intervals_fortran_order','A_formation_errors_by_left_input')},indent=2))
```

Post-publication verification: source CI46324981422 and result CI46325064220
both completed SUCCESS (offline regression suite/native fixtures and committed
moment refinement). Verified remote runs; local worktree clean before recording.
