# Independent pilot point serialization/error check

Do not call the new source helper. Independently read all44544 persisted points and original interval endpoints; verify exact midpoint rounding, interval membership, complete native layout, row pointmax and smallest outward row error. Check result/formed/point identities and all direct pins before/after. Pilot maxima remain nonglobal. Forecast<15s/<64MiB, zero kernel/helper/guard/cap change; public recipe bytes verified first.

```python
from pathlib import Path
from fractions import Fraction as Q
import sys,json,struct,math,time,resource
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
start=time.perf_counter();m=json.loads((R/'basis_point_pilot001_manifest.json').read_text());pins=check_pins(m);p=json.loads((R/'basis_point_pilot001_result.json').read_text());parent=identity(R/'basis_point_pilot001_result.json');g=json.loads(Path(m['parent_result']).read_text());assert identity(g['formed']['path'])==g['formed'] and identity(p['points']['path'])==p['points'];rank=p['directions'];checked=0
with Path(g['formed']['path']).open('rb') as original,Path(p['points']['path']).open('rb') as points:
 for rec in p['records']:
  width=rec['last']-rec['first'];original.seek(rec['first']*rank*16);src=original.read(width*rank*16);dst=points.read(width*rank*8);assert len(src)==width*rank*16 and len(dst)==width*rank*8;maxima=[0.]*rank;errors=[Q(0)]*rank
  for j in range(width):
   for k in range(rank):
    lo,hi=map(Q,struct.unpack_from('<dd',src,(j*rank+k)*16));x=struct.unpack_from('<d',dst,(j*rank+k)*8)[0];assert lo<=Q(x)<=hi and x==float((lo+hi)/2);maxima[k]=max(maxima[k],abs(x));errors[k]=max(errors[k],abs(Q(x)-lo),abs(Q(x)-hi));checked+=1
  assert maxima==rec['point_maxima']
  for exact,stored in zip(errors,rec['formation_error_maxima']):assert Q(stored)>=exact and (stored==0 or Q(math.nextafter(stored,-math.inf))<exact)
 assert not points.read(1)
assert checked==768*rank and check_pins(m)==pins and parent==identity(R/'basis_point_pilot001_result.json')
out=dict(parent=parent,all_entries_checked=checked,serialization_midpoints_maxima_and_minimal_outward_errors_pass=True,source_helper_not_called=True,full_state_coverage=False,pilot_maxima_are_not_global=True,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'basis_point_pilot001_validation.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
