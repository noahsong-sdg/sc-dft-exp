# Prospective saved normal-state periodic sum-rule diagnostic

For a smooth periodic single band, integral d/dkx[v*tanh(beta*xi/2)]=0 implies integral[beta*v²/4*sech²(beta*xi/2)+h/2*tanh(beta*xi/2)]=0. Native conventions a=v/2,b=h/8 give beta*a²*sech²+4*b*tanh. Measure this diagnostic at2K on existing32second/32fourth/64fourth data, not another finite-Q solve.

Include ALL signed raw band6/7 energy nodes and all other24bands native single-state terms. Source trace: velocity_moment_probe dumps raw moments before symmetry; store_d3k uses singleton fallback for otherbands. This hybrid stored quadrature is not an exact derivative/product-rule integral; a defect is neither a proven response error nor physical current vertex. Missing energy support, non-smooth band labels, finite-difference and tetrahedron/energy integration are possible contributors, not identified causes. No scalar renormalization. Exact stored-term summation checks only arithmetic summation; transcendental error remains unenclosed.

Prospective manifest pins source/accepted parents/actual caches before and after; verify produced cache identities against their existing accepted results before execution. One streamed saved-data process, forecast<30s/<96MiB. No kernel/native helper/guard/cap increase, costs additional. Public recipe/manifest byte checks before execution; independent replay before interpreting results.

```python
from pathlib import Path
from array import array
from fractions import Fraction as F
import sys,json,time,resource,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from linear_response import sech2
start=time.perf_counter();mp=R/'normal_sum_rule001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__);beta=157887.51240203338/2;results=[]
def read(f,kind,count):
 a=array(kind);a.fromfile(f,count);assert len(a)==count and (kind!='d' or all(map(math.isfinite,a)));return a
for case in m['cases']:
 root=Path(case['root']);lines=(root/'cell-moments-raw.txt').read_text().splitlines();assert len(lines)==4 and lines[0]=='# response-cell-moments-v1; fixed geometry diagnostic; NOT a physical prediction' and lines[1]=='raw'
 nx,first,last,cells,sides=map(int,lines[2].split());q,volume,*vec=map(float,lines[3].split());assert (first,last,sides)==(6,7,2) and q>0 and volume>0;stride=nx*(last-first+1)*cells;length=2*stride;path=root/'cell-moments-raw.bin';assert path.stat().st_size==8*(2*nx+4*length)
 pieces=[[[],[]],[[],[]]]
 with path.open('rb') as f:
  xi=read(f,'d',nx);dx=read(f,'d',nx)
  for field in (2,3):
   f.seek(8*(2*nx+field*length))
   for side in (0,1):
    terms=[]
    for first_chunk in range(0,stride,4096):
     values=read(f,'d',min(4096,stride-first_chunk))
     for j,v in enumerate(values):
      ix=(first_chunk+j)%nx;thermal=beta*sech2(beta*xi[ix]/2) if field==2 else 4*math.tanh(beta*xi[ix]/2)
      terms.append(dx[ix]*v*thermal/(volume*q*q))
    pieces[side][field-2]=terms
 # Other24 bands use the native single-state branch; keep all signed curvatures.
 lines=(root/'response-assignment.txt').read_text().splitlines();assert len(lines)==3 and lines[0]=='# response-assignment-v1; native geometry only; NOT a gap transfer'
 dims=list(map(int,lines[1].split()));physical=list(map(float,lines[2].split()));maximum=dims[2];assert physical==[q,volume] and dims[3:5]==[nx,cells] and dims[5:]==[1,26]
 path=root/'response-assignment.bin';assert path.stat().st_size==16*nx+80*maximum
 with path.open('rb') as f:
  f.seek(16*nx);assigned={name:read(f,'d',2*maximum) for name in ('xi','dk','dxq','d2xq')};f.seek(16*nx+64*maximum+8*maximum);bands=read(f,'i',2*maximum)
 singles=[[],[]];counts=[]
 for side,count in enumerate(dims[:2]):
  selected=[side*maximum+j for j in range(count) if not first<=bands[side*maximum+j]<=last];assert len(selected)==24*cells;counts.append(len(selected))
  for i in selected:
   x=assigned['xi'][i];w=assigned['dk'][i];a=assigned['dxq'][i]/q;b=assigned['d2xq'][i]/(q*q)
   singles[side].append(w*(beta*a*a*sech2(beta*x/2)+4*b*math.tanh(beta*x/2))/volume)
 rows=[]
 for side in (0,1):
  params=pieces[side][0];diams=pieces[side][1];allterms=params+diams+singles[side];total=math.fsum(allterms);exact=sum(map(F,allterms),F(0));assert abs(F(total)-exact)<=F(math.ulp(total))
  rows.append(dict(side=side+1,paramagnetic=math.fsum(params),curvature=math.fsum(diams),single_state=math.fsum(singles[side]),normal_sum_defect=total,absolute_term_sum=math.fsum(map(abs,allterms)),single_state_count=counts[side],exact_stored_term_sum_rounding_check=True))
 results.append(dict(label=case['label'],root=str(root),beta=beta,rows=rows,cache_bands=[first,last],cache_all_signed_nodes=True))
assert check_pins(m)==pins
out=dict(manifest=identity(mp),cases=results,checked_input_identities=len(pins),scope='Normal periodic-band integration-by-parts diagnostic with full signed raw band6/7 moments and other24 native single-state bands. Finite-difference/energy quadrature need not satisfy continuum product rule. Not an observable error bound, Ward-vertex certificate or physical response.',transcendental_roundoff_enclosed=False,physical_response_verified=False,new_kernel_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'normal_sum_rule001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```

Before execution, route the32second case to the accepted response-moment-cache-001 root (not the older public-response-run-001). All twelve cache/assignment identities match their own accepted result sha256/assignment maps exactly. No diagnostic was executed against the earlier draft.
