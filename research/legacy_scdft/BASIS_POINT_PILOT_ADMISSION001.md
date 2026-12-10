# Saved-material point conversion pilot

Sourcef1a7db0/CI46438834410SUCCESS,1096local/publictests and739compile/moment qualified. Process first/middle/last128states each side,58directions, total768states; no kernel or native helper. Persist rank-fast binary64 native point tiles, row pointmax/formationerror for eachtile. These are NOT global maxima or nativeoperator adoption. Bound all reads/shape/ranges and verify direct manifest pins plus unchanged complete inherited Gram pins before/after. Reference the frozen parent manifest rather than copying its3810entries. Verify parent formed hash/size, public recipe/manifest bytes before execution.

Forecast<15s/<64MiB, extra saved-data cost; report worst measured tile-perstate linear fullconversion projection, explicitly not a guarantee. Fulloutputwould62550448B. Independent every-entry midpoint/error/serialization check required before using forecast. Guard346total41616.82373191463/cap42000 unchanged; no native regeneration or capincrease admitted.

```python
from pathlib import Path
from array import array
import sys,json,time,resource,struct
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from native_basis_points import point_tile
start=time.perf_counter();mp=R/'basis_point_pilot001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__);parent=json.loads(Path(m['parent_manifest']).read_text());inherited=check_pins(parent);result=json.loads(Path(m['parent_result']).read_text());assert result['manifest']==identity(m['parent_manifest']) and result['persisted_full_covariance_replay_matches'];formed=Path(result['formed']['path']);assert identity(formed)==result['formed']
counts=parent['counts'];rank=parent['rank'];assert formed.stat().st_size==16*sum(counts)*rank;root=Path(m['cwd']);outpath=root/'pilot-points.bin';assert not outpath.exists();records=[];seen=0
with formed.open('rb') as source,outpath.open('xb') as output:
 for side,first,last in m['ranges']:
  lower=0 if side==0 else counts[0];assert lower<=first<last<=lower+counts[side] and last-first==128;began=time.perf_counter();source.seek(first*rank*16);raw=source.read((last-first)*rank*16);assert len(raw)==(last-first)*rank*16
  intervals=[[list(struct.unpack_from('<dd',raw,(j*rank+k)*16)) for j in range(last-first)] for k in range(rank)];tile=point_tile(intervals);array('d',[tile['points'][k][j] for j in range(last-first) for k in range(rank)]).tofile(output);seen+=last-first
  records.append(dict(side=side+1,first=first,last=last,point_maxima=tile['maxima'],formation_error_maxima=tile['formation_errors'],tile_wall_s=time.perf_counter()-began))
assert seen==768 and outpath.stat().st_size==8*seen*rank;assert check_pins(m)==pins and check_pins(parent)==inherited and identity(formed)==result['formed']
conversion=sum(r['tile_wall_s'] for r in records);forecast=max(r['tile_wall_s']/128 for r in records)*sum(counts)
out=dict(manifest=identity(mp),parent=identity(m['parent_result']),points=identity(outpath),records=records,states=seen,directions=rank,full_state_coverage=False,pilot_maxima_are_not_global=True,conversion_wall_s=conversion,worst_tile_linear_full_conversion_forecast_s=forecast,forecast_is_not_a_guarantee=True,full_point_file_bytes=8*sum(counts)*rank,checked_direct_pins=len(pins),checked_inherited_pins=len(inherited),new_kernel_calls=0,material_operator_certified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'basis_point_pilot001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(states=seen,conversion_s=conversion,forecast_s=forecast,cost=out['cost']),indent=2))
```
