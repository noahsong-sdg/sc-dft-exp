# Independent saved-column validation001

Prospective complete replay of all134807 column enclosures, with independently
spelled normalization/squared-sum rational formulas and manual outward endpoint
conversion. Also rederive every ell from xi/beta, compare payload bits, exact
maxima and maximizing indices. It shares raw data/accepted analytic premises;
it is not a second microscopic kernel computation. Forecast<120s/<128MiB,
additional unguarded analysis. No production source or native allocation.
Primary17.15s/52084736B/zero swaps is provisional until this passes. Verify
this public recipe byte for byte before running.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
began=time.perf_counter();x=json.loads((R/'a_curvature_budget001_result.json').read_text());m=json.loads((R/'native_joint_full001_manifest.json').read_text());curv=json.loads((R/'occupation_curvature_input001_result.json').read_text());n=sum(m['counts'])
for item in x['inputs']+[x['payload']]:assert identity(item['path'])==item
read=lambda p:array.array('d',Path(p).read_bytes())
state=read(m['statepath']);ell=read(curv['payload']['path']);sq=read(Path(m['cwd'])/'cross-column-square.bin');maximum=read(Path(m['cwd'])/'cross-amax.bin');saved=read(x['payload']['path']);assert len(state)==5*n and len(ell)==len(sq)==len(maximum)==n and len(saved)==2*n

def endpoint(value,up):
 result=float(value)
 if (up and F(result)<value) or (not up and F(result)>value):result=math.nextafter(result,math.inf if up else -math.inf)
 return result
q=F(x['minimum_stored_Z_denominator_lower']);assert 0<q<=min(F(1)+F(v) for v in state[3*n:4*n]);eps=F(x['relative_thermal_weight_error_upper']);unit=F(1,2**53);tiny=F(1,2**1075);normal_gamma=3*unit/(1-3*unit)
block_results=[];start=0
for side,count in enumerate(m['counts']):
 outputs=m['counts'][1-side];operations=2*outputs;u=operations*unit;gamma=u/(1-u);absolute=operations*tiny/(1-u);best=F(0);best_j=None
 for j in range(start,start+count):
  xi=abs(F(state[n+j]));formula=F(m['beta'])/2 if not xi else min(F(m['beta'])/2,F(3)/(2*xi));assert ell[j]==endpoint(formula,True)
  M=F(maximum[j]);alpha=tiny*((1+unit)/(q*(1-unit))+1);normal_error=((normal_gamma+eps/(1-eps))*M+alpha/(1-eps))/(1-normal_gamma);error=F(endpoint(normal_error,True))
  perturb=outputs*((M+error)**2-M*M);center=F(sq[j]);lo=max(F(0),(center-absolute)/(1+gamma)-perturb);hi=(center+absolute)/(1-gamma)+perturb
  assert list(saved[2*j:2*j+2])==[endpoint(lo,False),endpoint(hi,True)]
  weighted=F(saved[2*j+1])*F(ell[j])**2
  if weighted>best:best=weighted;best_j=j
 recorded=x['blocks'][side];assert recorded['maximizing_global_column']==best_j
 assert recorded['maximum_weighted_column_square_upper_exact']==dict(numerator=best.numerator,denominator=best.denominator)
 assert F(recorded['nonlinear_column_bound_upper'])**2>=best
 block_results.append(dict(input_side=side,all_enclosure_endpoints_equal=True,all_curvature_bounds_rederived=True,maximizing_column=best_j));start+=count
for item in x['inputs']+[x['payload']]:assert identity(item['path'])==item
out=R/'a_curvature_budget001_validation.json';assert not out.exists();report=dict(independent_scalar_enclosure_replay=True,complete_input_columns=n,blocks=block_results,formula_scope='Exact stored kernels and state; original scalar-enclosure premises retained',new_inverse_K_certified=False,conditioned_equilibrium_verified=False,cost=dict(wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True));out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
```
