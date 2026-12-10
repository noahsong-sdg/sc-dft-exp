# Prospective gap-neighborhood singleton envelope

For x=abs(xi)>0, E=sqrt(x²+g²), beta>0, the corrected coefficients satisfy 0<=T=beta[sech²(beta*x/2)-sech²(beta*E/2)]<=beta*min(1,4exp(-beta*x)). Also tanh(u)/u decreases for u>0, since tanh(u)-u*sech²(u) has nonnegative derivative2u*sech²(u)*tanh(u). Hence |H|=4[tanh(beta*x/2)-x/E*tanh(beta*E/2)]<=4[1-x/E+2exp(-beta*x)]<=2g²/x²+8exp(-beta*x). The last step follows1-(1+y)^(-1/2)<=y/2 for y>=0.

For |g-g0|<=r, insert |g|<=|g0|+r and triangle-bound each single-state response. Summation gives A+B*r+C*r². Compute coefficients with exact Fraction arithmetic, round EACH term outward before summing dyadic values to keep denominators/memory bounded, then round final coefficients upward. Replace exp(-t) by2^-min(floor(t),1075), a weaker positive dyadic upper, never zero. This bound encloses mathematical thermal functions without evaluating them. Require actual singleton energies nonzero; no fallback for a different domain. Gap-radius is conditional, not proved. No derivative uncertainty is enclosed.

Use accepted32fourth2K mapping and all12288 singleton entries/side, exact identity pins and contextual loader. Report r0, earlier illustrativequarterpercent target,1e-5/1e-4/1e-3Ry; these are sensitivity scenarios, not accepted neighborhoods. Independently validate raw coefficient sums before use. One saved process<30s/<96MiB forecast; no native helper/kernel/guard/cap increase. Public bytes checked before execution.

```python
from pathlib import Path
from array import array
from fractions import Fraction as F
import sys,json,time,resource,math
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from compact_response_inputs import load
from block_frobenius_enclosure import outward
from anisotropic_moment_analysis import coefficients
start=time.perf_counter();mp=R/'singleton_envelope001_manifest.json';m=json.loads(mp.read_text());pins=check_pins(m);assert m['recipe']==identity(__file__)
root=Path(m['cache']);gap,context=load(m['statepath'],m['prepare']);beta=F(context['beta']);dims=list(map(int,(root/'response-assignment.txt').read_text().splitlines()[1].split()));q,volume=map(F,map(float,(root/'response-assignment.txt').read_text().splitlines()[2].split()));maximum,nx=dims[2:4]
def read(f,kind,count):
 a=array(kind);a.fromfile(f,count);assert len(a)==count and (kind!='d' or all(map(math.isfinite,a)));return a
with (root/'response-assignment.bin').open('rb') as f:
 f.seek(16*nx);state={k:read(f,'d',2*maximum) for k in ('xi','dk','dxq','d2xq')};f.seek(16*nx+72*maximum);bands=read(f,'i',2*maximum)
assert dims[:3]==context['counts'] and q>0 and volume>0
parent=json.loads((R/'stencil_2k001_result.json').read_text());radius=min(row['sufficient_gap_radius_lower_Ry_by_fraction']['1/400'] for row in json.loads((R/'energy_gap_material001_result.json').read_text())['grids']);rows=[]
for side,count in enumerate(dims[:2]):
 totals=[F(0),F(0),F(0)];points=[];minx=None;maxgap=F(0);seen=0
 for i in range(side*maximum,side*maximum+count):
  if 6<=bands[i]<=7:continue
  x=abs(F(state['xi'][i]));assert x>0;g=abs(F(gap[i]));w=abs(F(state['dk'][i]))/volume;a=F(state['dxq'][i])/q;b=abs(F(state['d2xq'][i])/(q*q));seen+=1;minx=x if minx is None else min(minx,x);maxgap=max(maxgap,g)
  floor=(beta*x).numerator//(beta*x).denominator;tail=F(1,1<<min(floor,1075));t=beta*min(F(1),4*tail)
  terms=(w*(a*a*t+b*(2*g*g/(x*x)+8*tail)),w*b*4*g/(x*x),w*b*2/(x*x))
  for k,value in enumerate(terms):
   rounded=outward(value,True);assert F(rounded)>=value;totals[k]+=F(rounded)
  tc,hc=coefficients(state['xi'][i],gap[i],float(beta));points.append(F(state['dk'][i])*(F(tc)*(F(state['dxq'][i])/q)**2+F(hc)*F(state['d2xq'][i])/(q*q))/volume)
 assert seen==24*dims[4]
 A,B,C=[outward(x,True) for x in totals];cases=[]
 for r in (0.,radius,1e-5,1e-4,1e-3):
  bound=F(A)+F(B)*F(r)+F(C)*F(r)**2;cases.append(dict(CONDITIONAL_infinity_gap_radius_Ry=r,absolute_singleton_response_upper=outward(bound,True),upper_over_fixed_state_response=outward(bound/F(parent['result']['grids'][side]['combined_raw_second']),True)))
 point=sum(points,F(0));assert abs(float(point)-parent['result']['grids'][side]['unchanged_single_state_branch_response'])<1e-14
 rows.append(dict(side=side+1,states=seen,min_absolute_energy_Ry=outward(minx,False),max_absolute_stored_singleton_gap_Ry=outward(maxgap,True),polynomial_upper_coefficients_A_B_C=[A,B,C],conditional_cases=cases,fixed_state_signed_response=float(point),fixed_state_absolute_term_sum=float(sum(map(abs,points),F(0)))))
assert check_pins(m)==pins
out=dict(manifest=identity(mp),context=context,rows=rows,scope='Absolute singleton response upper A+B*r+C*r², conditional on componentwise |gap-gap0|<=r. Exact stored xi/weights/derivatives; thermal bounds analytic dyadic, perterm and final coefficient rounding outward. Not an actual equilibrium-radius, derivative-error, full quadrature or physical certificate.',actual_gap_radius_certified=False,physical_response_verified=False,new_kernel_calls=0,checked_input_identities=len(pins),cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'singleton_envelope001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```
