! Version4: complete joint contractions with retained first64 LEFT and three complete RIGHT kernel controls.
module full_nonlinear_probe
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic
  use reduced_nonlinear_core,only:occupation_ratio
  use compact_defect_io,only:read_compact_defect
  use cross_projection_joint,only:accumulate_joint
  use sctk_val,only:ngap,ngapmax,beta,delta,xi,dk,Z
  use tiled_operator,only:build_tile
  use cached_kel,only:reset_kel_cache
  use cached_phonon,only:reset_phonon_cache
  use slab_operator,only:clear_slab
  implicit none
contains
  subroutine run_full_map(seed_weights)
    real(dp),intent(in)::seed_weights(:,:)
    real(dp),allocatable::q(:,:),u(:,:),state(:,:),small(:,:),cd(:,:),ut(:,:),h(:,:),g(:,:),block(:,:,:)
    real(dp),allocatable::weights(:),amax(:),qd(:,:),p(:,:),column_square(:),right_kernels(:,:,:)
    real(dp)::occupation(1),derivatives(1),scale,denominator,start,elapsed,cpu(2),raw(2),vmax(2)
    real(dp),volatile::probe
    type(ieee_round_type)::rounding
    integer::unit,ios,rank,stopat,side,i,j,k,offset,n,first,last,next,progress,right_indices(3)
    integer(int64)::actual_bytes
    logical::exists
    character(4096)::line,root,cpath,extra
    character(64)::operator,candidate,source,fingerprint,seedoperator,control_name
    character(32),parameter::outputs(12)=[character(32)::'cross-h.bin','cross-g.bin','cross-amax.bin', &
      'cross-summary.bin','cross-checkpoint.meta','cross-progress.txt','cross-weights.bin', &
      'cross-p.bin','cross-column-square.bin','cross-kernel-1.bin','cross-kernel-2.bin','cross-right-kernels.bin']
    if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.minexponent(0._dp)/=-1021.or. &
       maxexponent(0._dp)/=1024.or.storage_size(0._dp)/=64)error stop 'Unsupported cross real format'
    if(.not.ieee_support_denormal(0._dp).or..not.ieee_support_rounding(ieee_nearest,0._dp)) &
      error stop 'Unsupported cross arithmetic'
    call ieee_get_rounding_mode(rounding)
    if(rounding/=ieee_nearest)error stop 'Cross round-to-nearest required'
    probe=tiny(0._dp);probe=probe/2
    if(probe==0.or.probe*2/=tiny(0._dp))error stop 'Cross gradual underflow required'
    actual_bytes=-1
    inquire(file='cross-projection-control.in',size=actual_bytes)
    if(actual_bytes<1.or.actual_bytes>16384)error stop 'Invalid cross control size'
    open(newunit=unit,file='cross-projection-control.in',status='old')
    read(unit,'(a)')line
    if(line/='ordered-cross-projection-pass-v4')error stop 'Stale cross protocol'
    read(unit,'(a)')root
    read(unit,'(a)')cpath
    call read_integer(rank)
    call read_identity(operator);call read_identity(candidate);call read_identity(source);call read_identity(fingerprint)
    call read_integer(stopat)
    read(unit,'(a)',iostat=ios)line;close(unit)
    if(ios/=iostat_end)error stop 'Trailing cross control'
    if(rank<1.or.rank>64.or.stopat<1.or.stopat>ngap(1))error stop 'Invalid cross rank or coverage'
    if(stopat/=ngap(1).and.mod(stopat,32)/=0)error stop 'Cross stop must be a tile boundary'
    if(any(shape(seed_weights)/=[ngapmax,2]))error stop 'Different cross native geometry'
    open(newunit=unit,file='seed-control.in',status='old')
    read(unit,'(a)')line;call read_identity(seedoperator)
    read(unit,'(a)',iostat=ios)line;close(unit)
    if(ios/=iostat_end)error stop 'Trailing cross seed control'
    if(operator/=seedoperator)error stop 'Different cross seed operator'
    do i=1,size(outputs)
      inquire(file=trim(outputs(i)),exist=exists)
      if(exists)error stop 'Fresh cross outputs required'
    end do
    call read_compact_defect(trim(root),[ngap,ngapmax],rank,beta,operator,candidate,source,q,u,state,small)
    deallocate(small)
    n=sum(ngap);allocate(weights(n),amax(n),ut(rank,n),qd(rank,n),p(rank,n),column_square(n))
    ut=transpose(u);qd=transpose(q);deallocate(u,q)
    right_indices=[1,1+(ngap(2)-1)/2,ngap(2)]
    allocate(right_kernels(ngap(1),3,2));right_kernels=0
    do side=1,2
      offset=0
      if(side==2)offset=ngap(1)
      do i=1,ngap(side)
        j=offset+i
        if(state(j,1)/=delta(i,side).or.state(j,2)/=xi(i,side).or. &
           state(j,3)/=dk(i,side).or.state(j,4)/=Z(i,side))error stop 'Different cross native state'
        denominator=beta/2
        if(xi(i,side)/=0)denominator=tanh(beta*abs(xi(i,side))/2)/abs(xi(i,side))
        weights(j)=dk(i,side)/2*denominator
        call occupation_ratio([xi(i,side)],[delta(i,side)],beta,occupation,derivatives)
        scale=max(abs(derivatives(1)),abs(state(j,5)))
        if(.not.ieee_is_finite(derivatives(1)).or.abs(derivatives(1)-state(j,5))>1.e-30_dp+1.e-12_dp*scale) &
          error stop 'Different cross native derivative'
      end do
    end do
    actual_bytes=-1
    inquire(file=trim(cpath),size=actual_bytes)
    if(actual_bytes/=8_int64*rank*n)error stop 'Stale cross C shape'
    allocate(cd(rank,n),h(rank,n),g(rank,n))
    open(newunit=unit,file=trim(cpath),status='old',access='stream',form='unformatted')
    read(unit)cd;close(unit)
    if(.not.all(ieee_is_finite(cd)))error stop 'Nonfinite cross C'
    do j=1,n
      cd(:,j)=cd(:,j)*state(j,5)
      qd(:,j)=qd(:,j)*state(j,5)
    end do
    if(.not.all(ieee_is_finite(cd)).or..not.all(ieee_is_finite(weights)).or..not.all(ieee_is_finite(qd)))error stop 'Nonfinite cross CD or weight'
    open(newunit=unit,file='cross-weights.bin',status='new',access='stream',form='unformatted')
    write(unit)weights;close(unit)
    h=0;g=0;p=0;column_square=0;raw=0;amax=0;vmax=0;cpu=0;next=1
    open(newunit=progress,file='cross-progress.txt',status='new')
    call reset_caches()
    do first=1,stopat,32
      last=min(first+31,stopat);allocate(block(ngap(2),first:last,2))
      call cpu_time(start);call build_tile(first,last,block,1);call cpu_time(elapsed)
      cpu(1)=cpu(1)+elapsed-start
      do k=1,3
        right_kernels(first:last,k,:)=block(right_indices(k),:,:)
      end do
      if(first<=64)then
        write(control_name,'(a,i0,a)')'cross-kernel-',1+(first-1)/32,'.bin'
        open(newunit=unit,file=trim(control_name),status='new',access='stream',form='unformatted')
        write(unit)block;close(unit)
      end if
      call cpu_time(start)
      call accumulate_joint(ngap(1),first,block,weights,state(:,4),cd,ut,qd,state(:,5),h,g,p,raw,amax,vmax,column_square,next)
      call cpu_time(elapsed);cpu(2)=cpu(2)+elapsed-start
      deallocate(block)
      if(mod(first-1,1024)==0.or.last==stopat)then
        call checkpoint(last)
        write(progress,*)last,ngap(1),cpu;flush(progress)
      end if
    end do
    if(next/=stopat+1)error stop 'Incomplete cross coverage'
    close(progress);call reset_caches()
    write(*,*)'NATIVE_JOINT_CROSS_COMPLETE rows=',stopat,' left=',ngap(1)
    if(stopat<ngap(1))write(*,'(a)')'PARTIAL CROSS; opposite orientation incomplete; no norm acceptance'
  contains
    subroutine read_integer(value)
      integer,intent(out)::value
      read(unit,'(a)',iostat=ios)line
      if(ios/=0.or.verify(trim(line),'0123456789 +')/=0)error stop 'Invalid cross integer'
      read(line,*,iostat=ios)value
      if(ios/=0)error stop 'Missing cross integer'
      read(line,*,iostat=ios)value,extra
      if(ios>=0)error stop 'Trailing cross integer'
    end subroutine
    subroutine read_identity(value)
      character(64),intent(out)::value
      read(unit,'(a)',iostat=ios)line
      if(ios/=0.or.len_trim(line)/=64.or.verify(trim(line),'0123456789abcdef')/=0)error stop 'Invalid cross identity'
      value=trim(line)
    end subroutine
    subroutine reset_caches()
      call clear_slab();call reset_kel_cache();call reset_phonon_cache()
    end subroutine
    subroutine checkpoint(completed)
      integer,intent(in)::completed
      open(newunit=unit,file='cross-h.bin',status='replace',access='stream',form='unformatted');write(unit)h;close(unit)
      open(newunit=unit,file='cross-g.bin',status='replace',access='stream',form='unformatted');write(unit)g;close(unit)
      open(newunit=unit,file='cross-right-kernels.bin',status='replace',access='stream',form='unformatted');write(unit)right_kernels;close(unit)
      open(newunit=unit,file='cross-p.bin',status='replace',access='stream',form='unformatted');write(unit)p;close(unit)
      open(newunit=unit,file='cross-column-square.bin',status='replace',access='stream',form='unformatted');write(unit)column_square;close(unit)
      open(newunit=unit,file='cross-amax.bin',status='replace',access='stream',form='unformatted');write(unit)amax;close(unit)
      open(newunit=unit,file='cross-summary.bin',status='replace',access='stream',form='unformatted');write(unit)raw,vmax,cpu;close(unit)
      ! Metadata is written last; a failed/incomplete receipt never accepts a checkpoint.
      open(newunit=unit,file='cross-checkpoint.meta',status='replace')
      write(unit,'(a)')'ordered-cross-projection-checkpoint-v4; no resume or norm adoption'
      write(unit,'(a)')fingerprint
      write(unit,*)ngap,rank,completed
      write(unit,'(a)')operator;write(unit,'(a)')candidate;write(unit,'(a)')source
      close(unit)
    end subroutine
  end subroutine
end module
