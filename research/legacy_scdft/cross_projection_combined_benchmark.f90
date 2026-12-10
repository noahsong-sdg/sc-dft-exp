! Saved-tile layout comparison only; no SCTK kernels or inverse adoption.
program cross_projection_combined_benchmark
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic,only:ieee_is_finite
  use cross_projection_blocked,only:accumulate_h
  use cross_projection_combined,only:accumulate_hg
  implicit none
  character(4096)::line,extra,paths(5)
  integer::left,right,n,r,stopat,repeats,file,ios,i,j,k,iteration,next,ng,mode
  integer(int64)::began,finished,rate
  real(dp)::beta,start,cpu(2),wall(2),denominator,raw(2),base_raw(2)
  real(dp),allocatable::state(:,:),cd(:,:),u(:,:),ut(:,:),h(:,:),g(:,:),baseline(:,:),base_g(:,:),block1(:,:,:),block2(:,:,:),w(:),z(:),d(:)
  open(newunit=file,file='combined-projection-control.in',status='old')
  read(file,'(a)')line
  if(line/='saved-cross-projection-combined-v1')error stop 'Stale cross projection protocol'
  do i=1,5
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
  allocate(state(n,5),cd(r,n),u(n,r),ut(r,n),h(r,n),g(r,n),baseline(r,n),base_g(r,n),block1(right,32,2),block2(right,stopat-32,2),w(n),z(n),d(n))
  call load2(trim(paths(1)),cd);call load2(trim(paths(2)),state)
  call load2(trim(paths(3)),u)
  call load3(trim(paths(4)),block1);call load3(trim(paths(5)),block2)
  if(any(state(:,5)<0).or.any(1._dp+state(:,4)<=0))error stop 'Invalid projection state'
  z=state(:,4);d=state(:,5)
  do i=1,n
    denominator=beta/2
    if(state(i,2)/=0)denominator=tanh(beta*abs(state(i,2))/2)/abs(state(i,2))
    w(i)=state(i,3)/2*denominator
    cd(:,i)=cd(:,i)*state(i,5)
  end do
  if(.not.all(ieee_is_finite(w)).or..not.all(ieee_is_finite(cd)))error stop 'Nonfinite projection weights'
  ut=transpose(u);deallocate(state,u)
  do mode=1,2
    call system_clock(began,rate);call cpu_time(start)
    do iteration=1,repeats
      h=0;g=0;raw=0;next=1;ng=1
      if(mode==1)then
        call accumulate_h(left,1,block1,w,z,cd,h,next)
        call accumulate_h(left,33,block2,w,z,cd,h,next)
        call accumulate_h(left,1,block1,w,z,ut,g,ng)
        call accumulate_h(left,33,block2,w,z,ut,g,ng)
        call raw_squares(1,block1);call raw_squares(33,block2)
      else
        call accumulate_hg(left,1,block1,w,z,cd,ut,d,h,g,raw,next)
        call accumulate_hg(left,33,block2,w,z,cd,ut,d,h,g,raw,next)
        ng=next
      end if
      if(next/=stopat+1.or.ng/=next)error stop 'Incomplete saved projection'
      if(iteration==1)then
        baseline=h;base_g=g;base_raw=raw
      else if(any(h/=baseline).or.any(g/=base_g).or.any(raw/=base_raw))then
        error stop 'Nondeterministic repeated projection'
      end if
    end do
    call cpu_time(cpu(mode));cpu(mode)=cpu(mode)-start;call system_clock(finished)
    wall(mode)=real(finished-began,dp)/real(rate,dp)
    if(mode==1)then
      call save2('separate-h.bin',h);call save2('separate-g.bin',g)
      call save_raw('separate-raw.bin')
    else
      call save2('combined-h.bin',h);call save2('combined-g.bin',g)
      call save_raw('combined-raw.bin')
    end if
  end do
  open(newunit=file,file='combined-timing.txt',status='new')
  write(file,'(a)')'saved-cross-projection-combined-v1; separate calls versus shared tile'
  write(file,*)repeats,stopat
  write(file,'(4es26.17e3)')wall(1),cpu(1),wall(2),cpu(2)
  close(file)
  write(*,'(a)')'SAVED_COMBINED_PROJECTION_COMPLETE; no kernels or inverse adoption'
contains
  subroutine raw_squares(first,block)
    integer,intent(in)::first
    real(dp),intent(in)::block(:,:,:)
    integer::i,j
    real(dp)::value
    do j=1,size(block,2)
      do i=1,right
        value=(-block(i,j,1)*w(left+i)/(1+z(first+j-1)))*d(left+i)
        raw(1)=raw(1)+value*value
      end do
    end do
    do j=1,size(block,2)
      do i=1,right
        value=(-block(i,j,2)*w(first+j-1)/(1+z(left+i)))*d(first+j-1)
        raw(2)=raw(2)+value*value
      end do
    end do
  end subroutine
  subroutine save_raw(path)
    character(*),intent(in)::path
    integer::f
    open(newunit=f,file=path,status='new',access='stream',form='unformatted');write(f)raw;close(f)
  end subroutine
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
