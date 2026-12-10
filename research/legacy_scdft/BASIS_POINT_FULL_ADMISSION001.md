# Complete saved-basis native point conversion

Pilot768states/44544entries independently verifies all midpoint/serialization/maxima/errors. Measured0.220333s tileconversion, worsttile fullprojection39.942147s; outer8.52s/35635200B with pinreads. Independentpilot0.34s/30113792B,zeroswaps. Pilot results are pinned/published here before full execution. No globalmaxima inferred from them.

Convert all134807states/58directions in128state tiles, BOTH unequal sides independently, accumulating true global point/error maxima per58rows and side. Fresh rank-fast62550448B pointfile,1054progress receipts, exact source/formparent/count closure and pins before/after. Disk reserve1.5GiB plus output;256MiB fileceiling. Forecast<70s/<64MiB, explicit120s elapsed checks everytile; all costs extra unguarded savedanalysis, not SCTK/nativehelper/guard budget. Native346receipt total/cap unchanged.

Sourcef1a7db0/CI46438834410SUCCESS unchanged; no source gate rerun. Public manifest/admission byte checks first, then independent full persisted file replay required before adoption. No fullnativeprojection/inverse/root/physical acceptance or capincrease.

```python
from pathlib import Path
from array import array
import sys,json,time,resource,struct,shutil
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from native_basis_points import point_tile
start=time.perf_counter();mp=R/'basis_point_full001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__);parent=json.loads(Path(m['parent_manifest']).read_text());inherited=check_pins(parent);g=json.loads(Path(m['parent_result']).read_text());assert g['manifest']==identity(m['parent_manifest']) and g['persisted_full_covariance_replay_matches'];formed=Path(g['formed']['path']);assert identity(formed)==g['formed'];counts=parent['counts'];rank=parent['rank'];n=sum(counts);expected=8*n*rank;assert formed.stat().st_size==2*expected and expected<=256*1024**2
root=Path(m['cwd']);assert shutil.disk_usage(root).free>=1610612736+expected;outputpath=root/'native-basis-points.bin';progresspath=root/'progress.jsonl';assert not outputpath.exists() and not progresspath.exists();blocks=[];seen=0;tiles=0;offset=0;conversion_start=time.perf_counter()
with formed.open('rb') as source,outputpath.open('xb') as output,progresspath.open('x') as progress:
 for side,count in enumerate(counts):
  maxima=[0.]*rank;errors=[0.]*rank;completed=0
  for first in range(0,count,128):
   assert time.perf_counter()-start<120;size=min(128,count-first);raw=source.read(size*rank*16);assert len(raw)==size*rank*16
   intervals=[[list(struct.unpack_from('<dd',raw,(j*rank+k)*16)) for j in range(size)] for k in range(rank)];tile=point_tile(intervals);array('d',[tile['points'][k][j] for j in range(size) for k in range(rank)]).tofile(output)
   maxima=[max(x,y) for x,y in zip(maxima,tile['maxima'])];errors=[max(x,y) for x,y in zip(errors,tile['formation_errors'])];completed+=size;seen+=size;tiles+=1
   progress.write(json.dumps(dict(side=side+1,first=offset+first,last=offset+first+size,completed=seen))+'\n');progress.flush()
  assert completed==count;blocks.append(dict(side=side+1,states=count,point_maxima=maxima,formation_error_maxima=errors));offset+=count
 assert not source.read(1)
conversion_s=time.perf_counter()-conversion_start;assert seen==n and tiles==sum((c+127)//128 for c in counts) and outputpath.stat().st_size==expected
assert check_pins(m)==pins and check_pins(parent)==inherited and identity(formed)==g['formed']
out=dict(manifest=identity(mp),parent=identity(m['parent_result']),points=identity(outputpath),progress=identity(progresspath),counts=counts,directions=rank,states=seen,tiles=tiles,blocks=blocks,full_state_coverage=True,complete_global_point_and_error_maxima=True,conversion_wall_s=conversion_s,checked_direct_pins=len(pins),checked_inherited_pins=len(inherited),new_kernel_calls=0,material_operator_certified=False,conditioned_equilibrium_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'basis_point_full001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(states=seen,tiles=tiles,conversion_s=conversion_s,points=out['points'],cost=out['cost']),indent=2))
```
