# Saved-factor frozen action roundoff pricing001

Ordinary Bnew arithmetic is implemented but does not yet enclose its own
rounding error. Before material kernel spending, bound this error using saved
factor norms. This is a cheaper necessary arithmetic-feasibility gate; no new
material action, native guard, kernel generation, cap expansion or root/norm
acceptance is admitted. Keep one local job, normal host memory pressure, forecast
<30s/<100MiB,4096-value streaming buffers. Additional saved-analysis cost is
reported separately; actual performance may exceed forecast and must be recorded.
Publish/download-byte-verify this exact recipe before execution; preserve failure.

For binary64 nearest, gradual underflow, no FMA/reassociation, finite operations,
every multiplication/addition has |fl(z)-z|<=u|z|+eta,u=2^-53,eta=2^-1075.
An ordered m-term product/sum has error <=gamma_(2m) sum|xy|+
2m*eta/(1-2m*u). This follows by unfolding the operations; bounds on accumulated
underflow use (1+u)^k<=1/(1-ku). Factors are chosen exact stored binary64.

For stage y+U W L D0 y, let P=||L||F maxD0. The computed L D0 entries have
Frobenius error dM<=u*P+eta*sqrt(m*r). The coefficient error is
(deltaM+gamma_(2m)*(P+deltaM))*||y||+tiny(2m)*sqrt(r).
Propagate through W using its Frobenius norm and gamma_(2r); propagate through
U and the ordered y accumulation with gamma_(2r), including underflow each time.
All bounds in the recipe are exact Fraction expressions with outward square
roots. Full B0 and two block-local T stages use their actual differing sizes and
norms. For composition, T's norm is bounded by max_s(1+||Us||F||Ws||F||Cs||F maxD0s).
Combine local error norms in quadrature and propagate the B0 error explicitly.
This bounds rounding relative to the chosen exact Bnew applied to the same exact
input vector. Forward A, input uncertainty, true-D errors and kernel construction
are separate prerequisites. These Frobenius factor bounds may be too loose;
an inconclusive large upper does not measure actual error or physical failure.

Each streamed nonnegative square sum is enclosed by solving its ordinary
roundoff inequality for the exact sum, including subnormal underflow; exact
Fraction first/last chunk controls independently check the encloser on actual
factor values. Parent receipts/output hashes and all relevant factor pins are
rechecked, and factor bytes are rehashed after the scan. This is saved-data
analysis, not the future immutable material-action owner.

```python
import array,json,math,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,require
from block_frobenius_enclosure import outward,sqrt_upper
start=time.perf_counter();out=R/'frozen_action_error_price001_result.json';assert not out.exists()
assert __import__('subprocess').check_output(['/usr/sbin/sysctl','-n','kern.memorystatus_vm_pressure_level'],text=True).strip()=='1'
m,p,pins=accepted(R/'joint_proof_stream001_manifest.json',R/'joint_proof_stream001_result.json','proof','joint-proof-readback.json')
assert p['independent_persisted_recheck'] and p['measured']['complete_stored_kernel_operator_bounds']
fm=json.loads(Path(m['native_manifest']).read_text());require(pins,[Path(m['native_manifest'])]);counts=m['counts'];rank=m['rank'];n=sum(counts)
paths={k:Path(v) for k,v in dict(u=fm['upath'],q=m['paths']['q'],c=m['paths']['c'],d0=m['paths']['d0']).items()};require(pins,paths.values())
before={k:identity(path) for k,path in paths.items()};u=F(1,2**53);eta=F(1,2**1075)
def gamma(k):
 assert k*u<1
 return k*u/(1-k*u)
def tiny(k):return k*eta/(1-k*u)
def root(x):return F(sqrt_upper(outward(x,True)))
def chunk_square(values):
 s=0.
 for x in values:
  assert math.isfinite(x)
  s=s+x*x
 assert math.isfinite(s)
 k=2*len(values);g=gamma(k);t=tiny(k)
 return max(F(0),(F(s)-t)/(1+g)),(F(s)+t)/(1-g)
controls=[]
def norms(path,lengths,repetitions):
 totals=[[F(0),F(0)] for _ in lengths];first=[True]*len(lengths);tails=[None]*len(lengths)
 with path.open('rb') as stream:
  for rep in range(repetitions):
   for side,length in enumerate(lengths):
    remain=length
    while remain:
     a=array.array('d');a.fromfile(stream,min(remain,4096));remain-=len(a)
     lo,hi=chunk_square(a);totals[side][0]+=lo;totals[side][1]+=hi
     if first[side]:
      exact=sum((F(x)**2 for x in a),F(0));assert lo<=exact<=hi
      controls.append(dict(file=path.name,side=side,position='first chunk',count=len(a),pass_exact=True));first[side]=False
     tails[side]=a
  assert not stream.read(1)
 for side,a in enumerate(tails):
  lo,hi=chunk_square(a);exact=sum((F(x)**2 for x in a),F(0));assert lo<=exact<=hi
  controls.append(dict(file=path.name,side=side,position='last chunk',count=len(a),pass_exact=True))
 return totals
U=norms(paths['u'],counts,rank);Q=norms(paths['q'],counts,rank);C=norms(paths['c'],[v*rank for v in counts],1)
dmax=[]
with paths['d0'].open('rb') as stream:
 for count in counts:
  maximum=0.;remaining=count
  while remaining:
   a=array.array('d');a.fromfile(stream,min(remaining,4096));remaining-=len(a)
   assert all(math.isfinite(v) and v>=0 for v in a);maximum=max(maximum,max(a))
  dmax.append(F(maximum))
 assert not stream.read(1)
def matrix_norm(rows):return root(sum((F(x[1])**2 for row in rows for x in row),F(0)))
W0=matrix_norm(m['w0']);Ws=[matrix_norm(b['w']) for b in m['blocks']]
# For one vector y, return ||stage|| upper and error <= alpha*||y||+beta.
# Stage is y+U W L D0 y. L is Q^T or local C, with stored exact factors.
def stage(states,UF,LF,WF,D):
 P=LF*D;dM=u*P+eta*root(F(states*rank));g=gamma(2*states);gr=gamma(2*rank)
 aa=dM+g*(P+dM);ab=tiny(2*states)*root(F(rank))
 ba=WF*aa+gr*WF*(P+aa);bb=WF*ab+gr*WF*ab+tiny(2*rank)*root(F(rank))
 ya=UF*ba+gr*(1+UF*(WF*P+ba));yb=UF*bb+gr*UF*bb+tiny(2*rank)*root(F(states))
 return 1+UF*WF*P,ya,yb
UF=root(sum((a[1] for a in U),F(0)));QF=root(sum((a[1] for a in Q),F(0)))
s0,a0,b0=stage(n,UF,QF,W0,max(dmax));sides=[]
for s,count in enumerate(counts):sides.append(stage(count,root(U[s][1]),root(C[s][1]),Ws[s],dmax[s]))
sT=max(x[0] for x in sides);aT=root(sum((x[1]**2 for x in sides),F(0)));bT=root(sum((x[2]**2 for x in sides),F(0)))
aB=sT*a0+aT*(s0+a0);bB=sT*b0+aT*b0+bT
assert {k:identity(path) for k,path in paths.items()}==before
for k,path in paths.items():assert before[k]==pins[str(path)]
records=lambda v:[dict(norm_upper=outward(s,True),roundoff_alpha_upper=outward(a,True),roundoff_beta_upper=outward(b,True)) for s,a,b in v]
result=dict(scope='Saved-factor conservative ordinary Bnew action-roundoff pricing only; not a material action, E-power or root certificate',inputs=[identity(R/'joint_proof_stream001_manifest.json'),identity(R/'joint_proof_stream001_result.json'),*before.values()],counts=counts,rank=rank,verified_parent_bindings=len(pins),chunk_square_intervals={k:[[outward(a,False),outward(b,True)] for a,b in v] for k,v in dict(U=U,Q=Q,C=C).items()},d0_maxima=[float(x) for x in dmax],W0_frobenius_upper=outward(W0,True),Ws_frobenius_upper=[outward(x,True) for x in Ws],exact_chunk_controls=controls,stages=records([(s0,a0,b0),*sides]),Bnew_error_model='||computed B y - exact chosen B y||2 <= alpha*||y||2+beta, under strict nearest gradual no-FMA finite-intermediate premises',Bnew_roundoff_alpha_upper=outward(aB,True),Bnew_roundoff_beta_upper=outward(bB,True),Bnew_factor_norm_upper=outward(sT*s0,True),unit_sign_vector_norm_upper=outward(root(F(n)),True),Bnew_sign_vector_roundoff_upper=outward(aB*root(F(n))+bB,True),true_derivative_error_included=False,forward_A_error_included=False,material_action_measured=False,powered_norm_certified=False,own_eta_certified=False,kernel_construction_error_enclosed=False,physical_response_verified=False,new_native_kernel_calls=0,native_cap_increase_admitted=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('inputs','exact_chunk_controls')},indent=2))
```
