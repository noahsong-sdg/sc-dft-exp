# Prospective full-state-size synthetic forward cost001

Use66867/67940states,138RHS and two32LEFTtiles with constant synthetic dyadic
kernels, positive weights, zeroZ and unit vectors. Independently check exact
LEFT64/partialRIGHT values and zero uncomputed suffix. This is partial arithmetic
cost only: no actual kernel generation, full coverage, inverse, interval-error
or physical result. Avoid calling require_complete on an intentionally partial
fixture. Source bytes must match39e81ff exactly. Normal host pressure required;
forecast<5s/<400MiB including two full RHS arrays and one kernel tile. No native
study/guard/budget charge. Unrelated apps untouched. Publish/download-byte-verify
recipe before execution. Preserve failure. Do not extrapolate whole-study cost.

```python
import hashlib,json,os,resource,shutil,subprocess,tempfile,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');source=R/'bounded_forward_action_v1.f90';expected='39e81ffb2a7e25c68983fb4e1ecee7904905f35c'
assert subprocess.check_output(['git','show',expected+':research/bounded_forward_action_v1.f90'],cwd=R.parent)==source.read_bytes()
assert subprocess.check_output(['/usr/sbin/sysctl','-n','kern.memorystatus_vm_pressure_level'],text=True).strip()=='1'
program='''program cost
 use iso_fortran_env,only:dp=>real64
 use bounded_forward_action_v1
 implicit none
 integer,parameter::left=66867,right=67940,r=138,n=left+right
 real(dp),allocatable::w(:),z(:),trial(:,:),actions(:,:),block(:,:,:)
 real(dp)::start,finish
 integer::first,next
 allocate(w(n),z(n),trial(r,n),actions(r,n),block(right,32,2))
 w=.5_dp;z=0;trial=1;actions=0
 block(:,:,1)=1._dp/1024;block(:,:,2)=-1._dp/2048;next=1
 call cpu_time(start)
 do first=1,33,32
  call accumulate_forward(left,first,block,w,z,trial,actions,next)
 end do
 call cpu_time(finish)
 if(next/=65)error stop 'Wrong partial coverage'
 if(any(actions(:,1:64)/=-real(right,dp)/2048))error stop 'Wrong LEFT actions'
 if(any(actions(:,65:left)/=0))error stop 'Wrong uncomputed suffix'
 if(any(actions(:,left+1:n)/=64._dp/4096))error stop 'Wrong partial RIGHT actions'
 ! Deliberately no require_complete: this is a partial synthetic cost fixture.
 write(*,'(es26.17e3)')finish-start
end program
'''
start=time.perf_counter()
with tempfile.TemporaryDirectory() as folder:
 root=Path(folder);f=root/'cost.f90';f.write_text(program);exe=root/'cost.x';compiler=shutil.which('gfortran');assert compiler
 subprocess.run([compiler,'-O2','-ffp-contract=off','-fcheck=all',str(source),str(f),'-o',str(exe)],cwd=root,check=True,capture_output=True)
 done=subprocess.run(['/usr/bin/time','-l',str(exe)],cwd=root,check=True,text=True,capture_output=True,env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1'))
 lines=done.stderr.splitlines();rss=int(next(s.split()[0] for s in lines if 'maximum resident set size' in s));swaps=int(next(s.split()[0] for s in lines if s.strip().endswith('swaps')))
 result=dict(scope='Synthetic full-state-size partial64LEFT action fixture only; no material or complete operator timing',source_commit=expected,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),left_states=66867,right_states=67940,RHS=138,complete_LEFT_outputs=64,RIGHT_outputs_partial=True,independent_constant_kernel_controls_pass=True,trial_array_bytes=138*134807*8,action_array_bytes=138*134807*8,kernel_tile_bytes=67940*32*2*8,accumulation_cpu_s=float(done.stdout.strip()),run_maximum_resident_set_bytes=rss,run_swaps=swaps,whole_compile_run_wall_s=time.perf_counter()-start,compiler=compiler,compiler_flags=['-O2','-ffp-contract=off','-fcheck=all'],material_cost_established=False,whole_workflow_cost_established=False,material_run_admitted=False,new_native_kernel_calls=0,additional_fixture_cost=True)
 p=R/'bounded_forward_action001_fixture_cost.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
