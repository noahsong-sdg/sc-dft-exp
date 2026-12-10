# Independent complete native point-file replay

Reopen all7818806points and original formed intervals using different71state chunks, no source helper. Verify midpoint rounding/intervalmembership at EVERYentry, actual per-side pointmax and MINIMALoutward global formationerrors, both fileends and all1054exactprogressrecords including finalshort51/100state tiles. Parent result/point/formed/progress hashes and direct+inherited pins before/after. Shared qualified parent intervals remain explicit: this does not independently repeat every original U*S source dot. Forecast<90s/<64MiB; extra unguarded cost, no kernel/helper/guard/cap change. Public recipe bytes checked first. No inverse/operator/root/response adoption from a pointfile.

```python
from pathlib import Path
from fractions import Fraction as Q
import sys,json,struct,math,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
start=time.perf_counter();m=json.loads((R/'basis_point_full001_manifest.json').read_text());pins=check_pins(m);up=json.loads(Path(m['parent_manifest']).read_text());inherited=check_pins(up);p=json.loads((R/'basis_point_full001_result.json').read_text());parent=identity(R/'basis_point_full001_result.json');g=json.loads(Path(m['parent_result']).read_text());assert identity(g['formed']['path'])==g['formed'] and identity(p['points']['path'])==p['points'] and identity(p['progress']['path'])==p['progress'];rank=p['directions'];counts=p['counts'];assert counts==up['counts'] and rank==up['rank'];checked=0;blocks=[]
with Path(g['formed']['path']).open('rb') as original,Path(p['points']['path']).open('rb') as points:
 for side,count in enumerate(counts):
  maxima=[0.]*rank;errors=[Q(0)]*rank
  # Deliberately use71-state chunks, distinct from the producer's128.
  for first in range(0,count,71):
   width=min(71,count-first);src=original.read(width*rank*16);dst=points.read(width*rank*8);assert len(src)==width*rank*16 and len(dst)==width*rank*8
   for j in range(width):
    for k in range(rank):
     lo,hi=map(Q,struct.unpack_from('<dd',src,(j*rank+k)*16));x=struct.unpack_from('<d',dst,(j*rank+k)*8)[0];assert lo<=Q(x)<=hi and x==float((lo+hi)/2);maxima[k]=max(maxima[k],abs(x));errors[k]=max(errors[k],abs(Q(x)-lo),abs(Q(x)-hi));checked+=1
  rec=p['blocks'][side];assert rec['side']==side+1 and rec['states']==count and maxima==rec['point_maxima']
  for exact,stored in zip(errors,rec['formation_error_maxima']):assert Q(stored)>=exact and (stored==0 or Q(math.nextafter(stored,-math.inf))<exact)
  blocks.append(dict(side=side+1,states=count,point_maxima_match=True,minimal_outward_formation_errors_match=True))
 assert not points.read(1) and not original.read(1)
lines=[json.loads(x) for x in Path(p['progress']['path']).read_text().splitlines()];expected=[];offset=seen=0
for side,count in enumerate(counts):
 for first in range(0,count,128):
  last=min(first+128,count);seen+=last-first;expected.append(dict(side=side+1,first=offset+first,last=offset+last,completed=seen))
 offset+=count
assert lines==expected and len(lines)==p['tiles']==1054 and checked==sum(counts)*rank==7818806
assert check_pins(m)==pins and check_pins(up)==inherited and parent==identity(R/'basis_point_full001_result.json')
out=dict(parent=parent,points=p['points'],all_entries_checked=checked,blocks=blocks,complete_progress_records_checked=len(lines),serialization_midpoints_global_maxima_and_minimal_outward_errors_pass=True,source_helper_not_called=True,complete_source_basis_formation_independently_repeated=False,full_state_coverage=True,material_operator_certified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
f=R/'basis_point_full001_validation.json';assert not f.exists();f.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
