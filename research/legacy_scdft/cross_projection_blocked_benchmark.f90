! Saved-tile layout comparison only; no SCTK kernels or inverse adoption.
program cross_projection_benchmark
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic,only:ieee_is_finite
  use streamed_defect_core,only:accumulate_p
  use cross_projection_blocked,only:accumulate_h
  implicit none
  character(4096)::line,extra,paths(4)
  integer::left,right,n,r,stopat,repeats,file,ios,i,j,k,iteration,next,mode
  integer(int64)::began,finished,rate
  real(dp)::beta,start,cpu(2),wall(2),denominator
  real(dp),allocatable::state(:,:),cd(:,:),qd(:,:),h(:,:),baseline(:,:),block1(:,:,:),block2(:,:,:),w(:),z(:)
  open(newunit=file,file='cross-projection-control.in',status='old')
  read(file,'(a)')line
  if(line/='saved-cross-projection-blocked-v1')error stop 'Stale cross projection protocol'
  do i=1,4
    read(file,'(a)')paths(i)
  end do
  read(file,'(a)')line
  if(verify(trim(line),'0123456789 +')/=0)error stop 'Invalid projection dimension syntax'
  read(line,*,iostat=ios)left,right,r,stopat,repeats
  if(ios/=0)error stop 'Missing projection dimensions'
  read(line,*,iostat=ios)left,right,r,stopat,repeats,extra
  if(ios>=0)error stop 'Trailing projection dimensions'
  read(file,'(a)')line;read(line,*,iostat=ios)beta
  if(ios/=0)error stop 'Missing projection beta'
  read(line,*,iostat=ios)beta,extra
  if(ios>=0.or..not.ieee_is_finite(beta).or.beta<=0)error stop 'Invalid projection beta'
  read(file,'(a)',iostat=ios)line;close(file)
  if(ios/=iostat_end)error stop 'Trailing projection control'
  if(min(left,right)<1.or.r<1.or.r>64.or.stopat<33.or.stopat>min(64,left).or.repeats<1.or.repeats>16.or. &
     int(left,int64)+int(right,int64)>huge(0))error stop 'Invalid projection dimensions'
  n=left+right
  allocate(state(n,5),cd(r,n),qd(n,r),h(r,n),baseline(r,n),block1(right,32,2),block2(right,stopat-32,2),w(n),z(n))
  call load2(trim(paths(1)),cd);call load2(trim(paths(2)),state)
  call load3(trim(paths(3)),block1);call load3(trim(paths(4)),block2)
  if(any(state(:,5)<0).or.any(1._dp+state(:,4)<=0))error stop 'Invalid projection state'
  z=state(:,4)
  do i=1,n
    denominator=beta/2
    if(state(i,2)/=0)denominator=tanh(beta*abs(state(i,2))/2)/abs(state(i,2))
    w(i)=state(i,3)/2*denominator
    cd(:,i)=cd(:,i)*state(i,5)
  end do
  if(.not.all(ieee_is_finite(w)).or..not.all(ieee_is_finite(cd)))error stop 'Nonfinite projection weights'
  qd=transpose(cd);deallocate(state)
  do mode=1,2
    call system_clock(began,rate);call cpu_time(start)
    do iteration=1,repeats
      h=0;next=1
      if(mode==1)then
        call accumulate_p(left,1,block1,w,z,qd,h,next)
        call accumulate_p(left,33,block2,w,z,qd,h,next)
      else
        call accumulate_h(left,1,block1,w,z,cd,h,next)
        call accumulate_h(left,33,block2,w,z,cd,h,next)
      end if
      if(next/=stopat+1)error stop 'Incomplete saved projection'
      if(iteration==1)then
        baseline=h
      else if(any(h/=baseline))then
        error stop 'Nondeterministic repeated projection'
      end if
    end do
    call cpu_time(cpu(mode));cpu(mode)=cpu(mode)-start;call system_clock(finished)
    wall(mode)=real(finished-began,dp)/real(rate,dp)
    if(mode==1)then
      call save2('reference-projection.bin',h)
    else
      call save2('blocked-projection.bin',h)
    end if
  end do
  open(newunit=file,file='projection-timing.txt',status='new')
  write(file,'(a)')'saved-cross-projection-blocked-v1; reference BLAS versus blocked loops'
  write(file,*)repeats,stopat
  write(file,'(4es26.17e3)')wall(1),cpu(1),wall(2),cpu(2)
  close(file)
  write(*,'(a)')'SAVED_BLOCKED_PROJECTION_COMPLETE; no kernels or inverse adoption'
contains
  subroutine bytes(path,count)
    character(*),intent(in)::path
    integer(int64),intent(in)::count
    integer(int64)::actual
    actual=-1;inquire(file=path,size=actual)
    if(actual/=8_int64*count)error stop 'Stale projection payload shape'
  end subroutine
  subroutine load2(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:,:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted');read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite projection payload'
  end subroutine
  subroutine load3(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:,:,:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted');read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite projection kernel'
  end subroutine
  subroutine save2(path,x)
    character(*),intent(in)::path
    real(dp),intent(in)::x(:,:)
    integer::f
    open(newunit=f,file=path,status='new',access='stream',form='unformatted');write(f)x;close(f)
  end subroutine
end program
