# Saved nonlinear-weight intervals and residual reuse price001

After exact63e43bd sourceCI success, bind accepted inverse/full-residual/full-
proof parents and the exact compact state/raw nonlinear-weights.bin. Evaluate
ALL134807active chi intervals with the qualified primitive. Preserve padding,
record each native weight's distance to its mathematical interval, and retain
2.16MB interval payload locally with public identity. Compare to independently
bounded positive exact linear thermal weights to bound effective phi input
error and its norm. Native values outside exact mathematical intervals are
expected floating evaluation error, not a failed native physics calculation.

One saved-data job, normalpressure, forecast<60s/<100MiB; no kernel generation,
material/build guard or cap expansion. Additional overhead, failures and overruns
must be reported. Publish/download-byte-verify exact recipe before execution.

For CONDITIONAL residual-error price, use original native Rhat=-Shat/fl(1+Z)-g,
where Shat is tiled reference-DGEMV of K times the saved chi. With finite nearest/
gradual arithmetic and the same stored K, an intentionally conservative3m+
2ceil(m/64)+8operation ceiling bounds product/sum/checkpoint continuation errors.
Each operation uses u=2^-53 and additive underflow eta=2^-1075; normalization
and final subtraction are included separately. Exact A-column norms, effective
phi norm and occupation error yield a coarse residual error, multiplied by the
existing conservative B-factor norm for pricing. Original complete kernel
identity/compiled arithmetic and previous B evaluation remain separate gates;
this recipe does NOT supply an actual eta certificate. If this bound exceeds
the required margin, it shows the bound is insufficient, not actual residual
failure. It must guide a cheaper norm/error improvement before a full kernel run.
The native old residual sign is -F; norm errors are sign-invariant.

```python
import array,json,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,require
from block_frobenius_enclosure import outward,sqrt_upper
from nonlinear_weight_enclosure import nonlinear_weight_interval
from thermal_weight_enclosure import weight_interval
start=time.perf_counter();out=R/'nonlinear_weight_price001_result.json';root=R/'raw/nonlinear-weight-interval-001';assert not out.exists() and not root.exists()
ci=json.loads(subprocess.check_output(['gh','run','view','46484727509','--json','headSha,status,conclusion,url']));assert ci['headSha']=='63e43bd48e98b5484aa16c287c14c968d4916ad4' and ci['conclusion']=='success'
assert subprocess.check_output(['/usr/sbin/sysctl','-n','kern.memorystatus_vm_pressure_level'],text=True).strip()=='1'
im,ir,ip=accepted(R/'temperature_inverse001_manifest.json',R/'temperature_inverse001_result.json','inverse','temperature-inverse-readback.json')
rm,rr,rp=accepted(im['source_manifest'],im['source_result'],'residual','temperature-residual-readback.json')
jm,jr,jp=accepted(R/'joint_proof_stream001_manifest.json',R/'joint_proof_stream001_result.json','proof','joint-proof-readback.json')
assert rr['full_native_residual_verified'] and rm['phase']=='full' and im['temperature_kelvin']==2 and jr['independent_persisted_recheck']
counts=jm['counts'];n=sum(counts);maximum=max(counts);state=Path(jm['paths']['state']);weights=Path(rm['cwd'])/'nonlinear-weights.bin'
require(ip,[state,weights]);require(jp,[state]);require(rp,[weights])
assert state.parent==Path(im['cwd']) and counts==[66867,67940]
def load(path,count):
 assert Path(path).stat().st_size==8*count
 a=array.array('d');a.fromfile(Path(path).open('rb'),count);return a
s=load(state,5*n);raw=load(weights,2*maximum);assert not any(raw[counts[0]:maximum]) and not any(raw[maximum+counts[1]:])
chi=array.array('d',raw[:counts[0]]);chi.extend(raw[maximum:maximum+counts[1]])
beta=float((state.parent/'compact-state.meta').read_text().splitlines()[2]);payload=array.array('d');phierr2=F(0);effective2=F(0);gap2=F(0);maxchi=F(0);outside=0;controls=[]
for j in range(n):
 gap,xi,dk=s[j],s[n+j],s[2*n+j];lo,hi=nonlinear_weight_interval(xi,gap,dk,beta);payload.extend((lo,hi));wl,wh=weight_interval(xi,dk,beta);assert wl>0
 error=max(abs(F(chi[j])-F(lo)),abs(F(chi[j])-F(hi)));maxchi=max(maxchi,error);outside+=not lo<=chi[j]<=hi
 ep=outward(error/F(wl),True);vp=outward(abs(F(chi[j]))/F(wl),True);phierr2+=F(ep)**2;effective2+=F(vp)**2;gap2+=F(gap)**2
 if j in (0,31,63,counts[0]-1,counts[0],n//2,n-2,n-1):controls.append(dict(index=j,xi=xi,gap=gap,dk=dk,interval=[lo,hi]))
def rootup(value):return F(sqrt_upper(outward(value,True)))
phierr,eff,gapnorm=map(rootup,(phierr2,effective2,gap2));e=json.loads((R/'complete_e_error_price001_result.json').read_text());b=json.loads((R/'frozen_action_error_price001_result.json').read_text());BN=F(b['Bnew_factor_norm_upper']);AF=F(e['A_frobenius_upper']);u=F(1,2**53);eta=F(1,2**1075);qmin=F(json.loads((R/'a_curvature_budget001_result.json').read_text())['minimum_stored_Z_denominator_lower']);rt=rootup(F(n))
# Conservative operation ceiling for tiled reference-DGEMV product/sums and
# checkpoint continuation, assuming strict finite nearest/gradual arithmetic.
k=3*max(counts)+2*((max(counts)+63)//64)+8;gamma=k*u/(1-k*u);tiny=k*eta/(1-k*u)
dot=gamma*AF*eff+tiny*rt/qmin
image=(1+u)/(1-u)*dot+2*u/(1-u)*AF*eff+eta*rt
residual_error=AF*phierr+(1+u)*image+u*(AF*eff+gapnorm)+eta*rt
inputs=[R/name for name in ('temperature_inverse001_manifest.json','temperature_inverse001_result.json','joint_proof_stream001_manifest.json','joint_proof_stream001_result.json','complete_e_error_price001_result.json','frozen_action_error_price001_result.json','a_curvature_budget001_result.json','nonlinear_weight_enclosure.py','occupation_derivative_enclosure.py','thermal_weight_enclosure.py','NONLINEAR_WEIGHT_PRICE_ADMISSION001.md')]+[Path(im['source_manifest']),Path(im['source_result']),state,weights]
for key,pin in {**ip,**rp,**jp}.items():
 if key in ip and key in jp:assert ip[key]==jp[key]
for path in (state,weights):assert identity(path)==ip[str(path)]
root.mkdir();p=root/'nonlinear-weight-intervals.bin'
with p.open('xb') as stream:payload.tofile(stream)
result=dict(scope='All saved native nonlinear-weight input intervals and conditional coarse residual-error pricing; not actual eta/root certification',source_ci=ci,inputs=[identity(p) for p in inputs],counts=counts,beta=beta,state=identity(state),native_weights=identity(weights),payload=identity(p),layout='binary64 lower/upper per active input column; LEFT then RIGHT',active_weight_intervals=n,padding_zero_verified=True,native_weights_outside_exact_weight_interval=outside,max_native_chi_distance_upper=outward(maxchi,True),effective_phi_input_error_norm_upper=outward(phierr,True),effective_native_phi_norm_upper=outward(eff,True),gap_norm_upper=outward(gapnorm,True),representative_controls=controls,reference_DGEMV_operation_ceiling=k,conditional_native_residual_error_upper=outward(residual_error,True),conditional_B_times_residual_error_upper=outward(BN*residual_error,True),B_factor_norm_upper=float(BN),original_kernel_identity_and_arithmetic_premises_fully_requalified=False,old_stored_corrected_vector_is_not_actual_eta=True,material_eta_certified=False,kernel_construction_error_enclosed=False,powered_norm_or_root_accepted=False,physical_response_verified=False,new_native_kernel_calls=0,native_cap_increase_admitted=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_saved_analysis=True))
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('inputs','representative_controls')},indent=2))
```
