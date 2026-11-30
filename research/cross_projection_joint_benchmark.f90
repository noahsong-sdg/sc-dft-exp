! Saved kernels and actual weights only; timings are not a full material forecast.
program cross_projection_joint_benchmark
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic
  use cross_projection_blocked,only:accumulate_h
  use cross_projection_summary,only:accumulate_summary
  use cross_projection_joint,only:accumulate_joint
  implicit none
  character(4096)::line,extra,paths(7),label
  integer::left,right,n,r,stopat,repeats,f,ios,i,j,k,iteration,next,mode
  integer(int64)::began,finished,rate
  real(dp)::start,elapsed,cpu(2),wall(2),raw(2),vmax(2),base_raw(2),base_vmax(2),value
  real(dp),volatile::probe
  type(ieee_round_type)::rounding
  real(dp),allocatable::state(:,:),cd(:,:),u(:,:),ut(:,:),qd(:,:),h(:,:),g(:,:),p(:,:),base_h(:,:),base_g(:,:),base_p(:,:)
  real(dp),allocatable::block1(:,:,:),block2(:,:,:),w(:),z(:),d(:),amax(:),base_amax(:),squares(:),control_squares(:)
  if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.minexponent(0._dp)/=-1021.or. &
     maxexponent(0._dp)/=1024.or.storage_size(0._dp)/=64)error stop 'Unsupported joint real format'
  if(.not.ieee_support_denormal(0._dp).or..not.ieee_support_rounding(ieee_nearest,0._dp))error stop 'Unsupported joint arithmetic'
  call ieee_get_rounding_mode(rounding)
  if(rounding/=ieee_nearest)error stop 'Joint round-to-nearest required'
  probe=tiny(0._dp);probe=probe/2
  if(probe==0.or.probe*2/=tiny(0._dp))error stop 'Joint gradual underflow required'
  open(newunit=f,file='joint-projection-control.in',status='old')
  read(f,'(a)')line
  if(line/='saved-cross-projection-joint-v1')error stop 'Stale joint protocol'
  do i=1,7
    read(f,'(a)')paths(i)
  end do
  read(f,'(a)')line
  if(verify(trim(line),'0123456789 +')/=0)error stop 'Invalid joint dimension syntax'
  read(line,*,iostat=ios)left,right,r,stopat,repeats
  if(ios/=0)error stop 'Missing joint dimensions'
  read(line,*,iostat=ios)left,right,r,stopat,repeats,extra
  if(ios>=0)error stop 'Trailing joint dimensions'
  read(f,'(a)',iostat=ios)line;close(f)
  if(ios/=iostat_end)error stop 'Trailing joint control'
  if(min(left,right)<1.or.r<1.or.r>64.or.stopat<33.or.stopat>min(64,left).or.repeats<1.or.repeats>16.or. &
     int(left,int64)+int(right,int64)>huge(0))error stop 'Invalid joint dimensions'
  n=left+right
  allocate(state(n,5),cd(r,n),u(n,r),ut(r,n),qd(r,n),h(r,n),g(r,n),p(r,n),base_h(r,n),base_g(r,n),base_p(r,n))
  allocate(block1(right,32,2),block2(right,stopat-32,2),w(n),z(n),d(n),amax(n),base_amax(n),squares(n),control_squares(n))
  call load2(trim(paths(1)),cd);call load2(trim(paths(2)),state);call load2(trim(paths(3)),u)
  ut=transpose(u);call load2(trim(paths(4)),u)
  call load1(trim(paths(5)),w);call load3(trim(paths(6)),block1);call load3(trim(paths(7)),block2)
  z=state(:,4);d=state(:,5)
  if(any(d<0).or.any(1._dp+z<=0))error stop 'Invalid joint state'
  do i=1,n
    cd(:,i)=cd(:,i)*d(i)
    do k=1,r
      qd(k,i)=u(i,k)*d(i)
    end do
  end do
  if(.not.all(ieee_is_finite(cd)).or..not.all(ieee_is_finite(qd)))error stop 'Nonfinite joint factors'
  deallocate(state,u)
  ! Independent existing one-factor path and scalar squares outside timings.
  base_p=0;next=1
  call accumulate_h(left,1,block1,w,z,qd,base_p,next)
  call accumulate_h(left,33,block2,w,z,qd,base_p,next)
  if(next/=stopat+1)error stop 'Incomplete joint projection control'
  control_squares=0
  call scalar_squares(1,block1);call scalar_squares(33,block2)
  cpu=0;wall=0
  do mode=1,2
    do iteration=1,repeats
      call system_clock(began,rate);call cpu_time(start)
      h=0;g=0;raw=0;vmax=0;amax=0;next=1
      if(mode==2)then
        p=0;squares=0
      end if
      if(mode==1)then
        call accumulate_summary(left,1,block1,w,z,cd,ut,d,h,g,raw,amax,vmax,next)
        call accumulate_summary(left,33,block2,w,z,cd,ut,d,h,g,raw,amax,vmax,next)
      else
        call accumulate_joint(left,1,block1,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,squares,next)
        call accumulate_joint(left,33,block2,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,squares,next)
      end if
      call cpu_time(elapsed);call system_clock(finished)
      cpu(mode)=cpu(mode)+elapsed-start;wall(mode)=wall(mode)+real(finished-began,dp)/real(rate,dp)
      if(next/=stopat+1)error stop 'Incomplete joint coverage'
      if(mode==1.and.iteration==1)then
        base_h=h;base_g=g;base_raw=raw;base_vmax=vmax;base_amax=amax
      end if
      if(any(transfer(h,[0_int64],size(h))/=transfer(base_h,[0_int64],size(base_h))).or. &
         any(transfer(g,[0_int64],size(g))/=transfer(base_g,[0_int64],size(base_g))).or. &
         any(transfer(raw,[0_int64],2)/=transfer(base_raw,[0_int64],2)).or. &
         any(transfer(vmax,[0_int64],2)/=transfer(base_vmax,[0_int64],2)).or. &
         any(transfer(amax,[0_int64],n)/=transfer(base_amax,[0_int64],n)))error stop 'Joint frozen output bits changed'
      if(mode==2)then
        if(any(transfer(p,[0_int64],size(p))/=transfer(base_p,[0_int64],size(base_p))).or. &
           any(transfer(squares,[0_int64],n)/=transfer(control_squares,[0_int64],n)))error stop 'Joint independent control bits changed'
      end if
    end do
    label='frozen'
    if(mode==2)label='joint'
    call save2(trim(label)//'-h.bin',h);call save2(trim(label)//'-g.bin',g)
    call save1(trim(label)//'-raw.bin',raw);call save1(trim(label)//'-amax.bin',amax);call save1(trim(label)//'-vmax.bin',vmax)
  end do
  call save2('joint-p.bin',p);call save1('joint-column-square.bin',squares)
  call save2('control-p.bin',base_p);call save1('control-column-square.bin',control_squares)
  open(newunit=f,file='joint-timing.txt',status='new')
  write(f,'(a)')'saved-cross-projection-joint-v1; actual weights; frozen HG versus joint HGP and columns'
  write(f,*)repeats,stopat
  write(f,'(4es26.17e3)')wall(1),cpu(1),wall(2),cpu(2)
  close(f)
  write(*,'(a)')'SAVED_JOINT_PROJECTION_COMPLETE; nearest gradual; no kernels or inverse adoption'
contains
  subroutine scalar_squares(first,block)
    integer,intent(in)::first
    real(dp),intent(in)::block(:,:,:)
    integer::i,j
    do j=1,size(block,2)
      do i=1,right
        value=-block(i,j,1)*w(left+i)/(1+z(first+j-1))
        control_squares(left+i)=control_squares(left+i)+value*value
      end do
    end do
    do j=1,size(block,2)
      do i=1,right
        value=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
        control_squares(first+j-1)=control_squares(first+j-1)+value*value
      end do
    end do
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
  subroutine load1(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted');read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite joint vector'
  end subroutine
  subroutine save1(path,x)
    character(*),intent(in)::path
    real(dp),intent(in)::x(:)
    integer::f
    open(newunit=f,file=path,status='new',access='stream',form='unformatted');write(f)x;close(f)
  end subroutine
end program
