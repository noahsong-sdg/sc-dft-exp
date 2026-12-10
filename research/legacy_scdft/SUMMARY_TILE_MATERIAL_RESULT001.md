# Bounded summary material replay001 — exact frozen endpoint identity

The admitted saved-Python replay completed successfully after publicc9b0d31
and exact source9aa4cd4/CI46351803622SUCCESS. Fresh raw/summary-tile-material-001;
session30666terminal0. No native kernels, guard, retry, cap increase or changes
to Brave/Docker/OrbStack.

All3712interval pairs for EACH H/G/rawP (11136pairs total), all64unweighted
column-square pairs and all64A-normalization errors matched the frozen scalar
reports byte-for-byte as binary64 arrays. The tile is first64LEFTinputs with
complete67940RIGHToutputs for the bipartite A block. It is not all134807inputs
or the corrected/preconditioned operator over both output blocks. Existing
qualified CD0/QD0 maxima/errors were reused with their frozen input/source
identities, not independently recomputed by this replay. Original-U maxima came
from the accepted Gram payload. W0 and mathematical D remain later stages.

## Evidence and cost

3641merged pins checked, then rechecked after computation; independent persisted
validation repeats the complete closure and verifies recorded scope/timing/source/
recipe identities. Public summary_tile_material001_result.json retains the full
input closure, CI, source/recipe hashes and separate timing fields. Public
summary_tile_material001_validation.json records the independent postcheck.

Actual observed phases:

- Parent/component validation20.98146920884028s.
- Summary/state loading0.15067745791748166s.
- Bounded enclosure arithmetic0.23315087519586086s.
- Binary endpoint comparison0.002602625172585249s.
- Final closure recheck6.726315457839519s.

Total28.80769604211673s includes CI/source preflight and small unpartitioned
setup; peak53444608B (50.97MiB). The total is not comparable as an isolated
speedup to the prior14.26s proof pilot: the accepted-parent/component sets differ.
It confirms that actual summary arithmetic is small and fixed validation should
remain outside the full owner's column-tile loop. It does not measure full
factor scanning, both-orientation transport, full-norm/projected bounds or all
certification, and cannot alone admit a full sweep.

Scientific arithmetic source unchanged from9aa4cd4:1013local testsPASS288.004s,
700compile/momentPASS, public exact-sourceCI SUCCESS. git diff --check PASS;
fullsuite not repeated for result/docs. All replay/check/serialization/publication/
model costs are extra saved-data validation overhead; new-native ledger remains
36004.44660149794s/cap36500s, historical separate. No owned job/watcher remains.

Next implement the bounded corrected/preconditioned column proof for BOTH input
orientations with explicit chosen matrices, independent mathematical D and signed
block combination; verify with unequal-block exact dense fixtures, then replay
the accepted pilot. A full owner can then validate once, stream tiles and recheck
the closure before acceptance. Fullnorm/root/physical/temperature/grid/rights-
cleared cold-start requirements and actual scientific goal remain incomplete.

## Exact recorded analysis recipe

This is the executed saved-analysis recipe, recorded verbatim for review and
reproduction (paths as executed). It requires the existing accepted local raw
artifacts; it is not a rights-cleared public cold start. Existing outputs/root
must be preserved; reproduction needs new versioned artifact names.

```python
import json,resource,subprocess,sys,time
from array import array
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from stream_inverse_action import column
from block_frobenius_enclosure import outward
from joint_summary_tile_enclosure import enclose
start=time.perf_counter();out=R/'summary_tile_material001_result.json';root=R/'raw/summary-tile-material-001'
assert not out.exists() and not root.exists()
ci=json.loads(subprocess.check_output(['gh','run','view','46351803622','--json','status,conclusion,headSha,url']))
assert ci['status']=='completed' and ci['conclusion']=='success' and ci['headSha']=='9aa4cd468516cd0159e6424947f4e7967c50c6f8'
source=R/'joint_summary_tile_enclosure.py'
assert subprocess.check_output(['git','show',ci['headSha']+':research/'+source.name])==source.read_bytes()
root.mkdir();(root/'recipe.py').write_bytes(Path(__file__).read_bytes());timings={};t=time.perf_counter();pins={};parents={}
for stem,label,readback in [('native_cross_pilot_v2_001','material','native-cross-pilot-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json')]:
 m,r,p=accepted(R/(stem+'_manifest.json'),R/(stem+'_result.json'),label,readback);parents[label]=(m,r)
 for path,item in p.items():
  assert path not in pins or pins[path]==item
  pins[path]=item
pm,pr=parents['material'];jm,jr=parents['projection'];gm,gr=parents['gram']
for name in ('normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json'):
 p=R/name;pins[str(p)]=identity(p)
 for key in ('inputs','sources','archived_source_evidence'):
  for item in json.loads(p.read_text()).get(key,[]):
   assert identity(Path(item['path']))==item
   assert item['path'] not in pins or pins[item['path']]==item
   pins[item['path']]=item
for p in (source,R/'contraction_summary_enclosure.py',R/'stored_kernel_normalization_error.py',R/'gram_dot_enclosure.py',root/'recipe.py'):
 item=identity(p);assert str(p) not in pins or pins[str(p)]==item;pins[str(p)]=item
h,g,p=[json.loads((R/name).read_text()) for name in ('normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json')]
assert pm['counts']==jm['counts']==gm['counts']==[66867,67940] and pm['rank']==jm['rank']==gm['rank']==58
assert pm['temperature_kelvin']==2 and pr['measured']['completed_left_rows']==64 and jm['stopat']==64
assert jm['statepath']==pm['statepath'] and jm['cpath']==pm['cpath']
assert jm['parent_manifest']==str(R/'native_cross_pilot_v2_001_manifest.json')
assert gm['upath']==str(Path(pm['compact'])/'compact-u.bin') and jm['qpath']==str(Path(pm['compact'])/'compact-q.bin')
timings['parent_and_component_validation_s']=time.perf_counter()-t;t=time.perf_counter()
rank,width,n,left,right=58,64,134807,66867,67940
pilot=Path(pm['cwd']);joint=Path(jm['cwd']);gram=Path(gm['cwd'])
def read(path):
 assert pins[str(path)]==identity(path)
 with path.open('rb') as stream:flat=column(stream,rank*width)
 return [[flat[j*rank+k] for j in range(width)] for k in range(rank)]
centers=[read(pilot/'cross-h.bin'),read(pilot/'cross-g.bin'),read(joint/'joint-p.bin')]
maxima=vector(joint/'joint-amax.bin',n)[:width];squares=vector(joint/'joint-column-square.bin',n)[:width]
assert maxima.tobytes()==vector(pilot/'cross-amax.bin',n)[:width].tobytes()
umax=vector(gram/'block-2-maxima.bin',rank)
state=vector(Path(pm['statepath']),5*n);qmin=outward(1+F(min(state[3*n+left:4*n])),False)
assert qmin==g['minimum_right_output_denominator']
weight=pr['measured']['native_weight_error_bound'];assert weight['all_native_weights_compared']==n and weight['reference_zero_lower_count']==0
epsilon=weight['maximum_relative_error_upper']
assert epsilon==h['actual_native_weight_relative_error_upper']==g['actual_native_weight_relative_error_upper']==p['actual_native_weight_relative_error_upper']
fm=dict(h=h['right_native_CD_row_maxima'],g=list(umax),p=p['right_native_QD_row_maxima'])
fe=dict(h=h['right_CD_formation_errors'],g=[0.]*rank,p=p['right_QD_formation_errors'])
timings['summary_and_state_loading_s']=time.perf_counter()-t;t=time.perf_counter()
result=enclose(*centers,maxima,squares,count=right,denominator_min=qmin,weight_relative_error=epsilon,factor_maxima=fm,factor_errors=fe)
timings['bounded_summary_enclosure_s']=time.perf_counter()-t;t=time.perf_counter()
for label,reference,key in [('h',h,'h_intervals_fortran_order'),('g',g,'g_intervals_fortran_order'),('p',p,'raw_projection_intervals_fortran_order')]:
 pairs=[result['projections'][label][k][j] for j in range(width) for k in range(rank)]
 assert array('d',[v for pair in pairs for v in pair]).tobytes()==array('d',[v for pair in reference[key] for v in pair]).tobytes()
assert array('d',[v for pair in result['column_square_intervals'] for v in pair]).tobytes()==array('d',[v for pair in p['column_square_intervals'] for v in pair]).tobytes()
for reference in (h,g,p):assert array('d',result['A_formation_errors']).tobytes()==array('d',reference['A_formation_errors_by_left_input']).tobytes()
timings['binary_endpoint_comparison_s']=time.perf_counter()-t;t=time.perf_counter();check_pins(dict(files=list(pins.values())));timings['final_complete_closure_recheck_s']=time.perf_counter()-t
report=dict(source_ci=ci,source=identity(source),recipe=identity(root/'recipe.py'),input_columns=width,complete_output_states=right,total_state_count=n,projection_interval_pairs_equal_per_label=rank*width,labels=['h','g','raw_p'],column_square_pairs_equal=width,A_error_floats_equal=width,all_endpoints_binary64_byte_equal=True,factor_maxima_reused_from_qualified_hash_bound_reports=True,checked_pin_count=len(pins),timings=timings,wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,inputs=list(pins.values()),new_material_kernel_calls=0,full_input_coverage=False,full_space_norm_certified=False,conditioned_equilibrium_verified=False,physical_response_verified=False)
out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='inputs'},indent=2))
```

Independent persisted postcheck6.808818333316594s, additional to the replay total
and to serialization/publication/model overhead.
