! Fresh direct point-basis G, raw summaries and retained kernel controls.
module full_nonlinear_probe
  use iso_fortran_env,only:dp=>real64,iostat_end,iostat_eor
  use ieee_arithmetic
  use reduced_nonlinear_core,only:occupation_ratio
  use direct_point_input_v1,only:read_direct_input
  use direct_projection_v1,only:accumulate_direct
  use sctk_val,only:ngap,ngapmax,beta,delta,xi,dk,Z
  use tiled_operator,only:build_tile
  use cached_kel,only:reset_kel_cache
  use cached_phonon,only:reset_phonon_cache
  use slab_operator,only:clear_slab
  implicit none
contains
  subroutine run_full_map(seed_weights)
    real(dp),intent(in)::seed_weights(:,:)
    real(dp),allocatable::points(:,:),state(:,:),bounds(:,:,:),g(:,:),block(:,:,:)
    real(dp),allocatable::weights(:),amax(:),squares(:),right_kernels(:,:,:)
    real(dp)::occupation(1),derivatives(1),scale,denominator,start,elapsed,cpu(2),raw(2),vmax(2),a,v
    real(dp),volatile::probe
    type(ieee_round_type)::rounding
    integer::unit,ios,rank,stopat,side,i,j,k,offset,n,first,last,next,progress,right_indices(3)
    logical::exists
    character(4096)::line
    character(64)::ids(4),seedoperator,control_name
    character(32),parameter::outputs(10)=[character(32)::'direct-g.bin','direct-amax.bin', &
      'direct-summary.bin','direct-checkpoint.meta','direct-progress.txt','direct-weights.bin', &
      'direct-column-square.bin','direct-kernel-1.bin','direct-kernel-2.bin','direct-right-kernels.bin']
    if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.minexponent(0._dp)/=-1021.or. &
       maxexponent(0._dp)/=1024.or.storage_size(0._dp)/=64)error stop 'Unsupported direct arithmetic'
    if(.not.ieee_support_denormal(0._dp).or..not.ieee_support_rounding(ieee_nearest,0._dp))error stop 'Unsupported direct IEEE'
    call ieee_get_rounding_mode(rounding)
    if(rounding/=ieee_nearest)error stop 'Direct nearest rounding required'
    probe=tiny(0._dp);probe=probe/2
    if(probe==0.or.probe*2/=tiny(0._dp))error stop 'Direct gradual underflow required'
    if(any(shape(seed_weights)/=[ngapmax,2]))error stop 'Different direct native geometry'
    open(newunit=unit,file='seed-control.in',status='old')
    read(unit,'(a)',advance='no',iostat=ios)line
    if(ios/=iostat_eor.or.len_trim(line)==0)error stop 'Missing or overlong direct seed control'
    read(unit,'(a)',advance='no',iostat=ios)line
    if(ios/=iostat_eor.or.len_trim(line)/=64.or.verify(trim(line),'0123456789abcdef')/=0)error stop 'Invalid direct seed identity'
    seedoperator=line
    read(unit,'(a)',advance='no',iostat=ios)line;close(unit)
    if(ios/=iostat_end)error stop 'Trailing direct seed control'
    do i=1,size(outputs)
      inquire(file=trim(outputs(i)),exist=exists)
      if(exists)error stop 'Fresh direct outputs required'
    end do
    call read_direct_input([ngap,ngapmax],beta,seedoperator,points,state,bounds,ids,stopat)
    n=sum(ngap);rank=size(points,1)
    allocate(weights(n),amax(n),squares(n),g(rank,n))
    do side=1,2
      offset=0
      if(side==2)offset=ngap(1)
      do i=1,ngap(side)
        j=offset+i
        if(state(j,1)/=delta(i,side).or.state(j,2)/=xi(i,side).or. &
           state(j,3)/=dk(i,side).or.state(j,4)/=Z(i,side))error stop 'Different direct native state'
        denominator=beta/2
        if(xi(i,side)/=0)denominator=tanh(beta*abs(xi(i,side))/2)/abs(xi(i,side))
        weights(j)=dk(i,side)/2*denominator
        call occupation_ratio([xi(i,side)],[delta(i,side)],beta,occupation,derivatives)
        scale=max(abs(derivatives(1)),abs(state(j,5)))
        if(.not.ieee_is_finite(derivatives(1)).or.abs(derivatives(1)-state(j,5))>1.e-30_dp+1.e-12_dp*scale) &
          error stop 'Different direct native derivative'
      end do
    end do
    if(.not.all(ieee_is_finite(weights)))error stop 'Invalid direct weights'
    right_indices=[1,1+(ngap(2)-1)/2,ngap(2)]
    allocate(right_kernels(ngap(1),3,2));right_kernels=0
    open(newunit=unit,file='direct-weights.bin',status='new',access='stream',form='unformatted')
    write(unit)weights;close(unit)
    g=0;squares=0;raw=0;amax=0;vmax=0;cpu=0;next=1
    open(newunit=progress,file='direct-progress.txt',status='new')
    call reset_caches()
    do first=1,stopat,32
      last=min(first+31,stopat);allocate(block(ngap(2),first:last,2))
      call cpu_time(start);call build_tile(first,last,block,1);call cpu_time(elapsed)
      cpu(1)=cpu(1)+elapsed-start
      do k=1,3
        right_kernels(first:last,k,:)=block(right_indices(k),:,:)
      end do
      if(first<=64)then
        write(control_name,'(a,i0,a)')'direct-kernel-',1+(first-1)/32,'.bin'
        open(newunit=unit,file=trim(control_name),status='new',access='stream',form='unformatted')
        write(unit)block;close(unit)
      end if
      call cpu_time(start)
      call accumulate_direct('direction-fast-points-v1',ngap(1),first,block,weights,state(:,4),points,g,next)
      do j=1,last-first+1
        do i=1,ngap(2)
          a=-block(i,first+j-1,1)*weights(ngap(1)+i)/(1+state(first+j-1,4))
          call summary(ngap(1)+i,1)
        end do
      end do
      do j=1,last-first+1
        do i=1,ngap(2)
          a=-block(i,first+j-1,2)*weights(first+j-1)/(1+state(ngap(1)+i,4))
          call summary(first+j-1,2)
        end do
      end do
      call cpu_time(elapsed);cpu(2)=cpu(2)+elapsed-start
      deallocate(block)
      if(mod(first-1,1024)==0.or.last==stopat)then
        if(.not.all(ieee_is_finite(squares)).or..not.all(ieee_is_finite(raw)).or. &
           .not.all(ieee_is_finite(vmax)).or..not.all(ieee_is_finite(amax)))error stop 'Nonfinite direct summaries'
        call checkpoint(last)
        write(progress,*)last,ngap(1),cpu;flush(progress)
      end if
    end do
    if(next/=stopat+1)error stop 'Incomplete direct coverage'
    close(progress);call reset_caches()
    write(*,*)'NATIVE_DIRECT_CROSS_COMPLETE rows=',stopat,' left=',ngap(1)
    if(stopat<ngap(1))write(*,'(a)')'PARTIAL DIRECT; RIGHT input columns incomplete; no norm acceptance'
  contains
    subroutine summary(column,orientation)
      integer,intent(in)::column,orientation
      squares(column)=squares(column)+a*a
      v=a*state(column,5);raw(orientation)=raw(orientation)+v*v
      amax(column)=max(amax(column),abs(a));vmax(orientation)=max(vmax(orientation),abs(v))
    end subroutine
    subroutine reset_caches()
      call clear_slab();call reset_kel_cache();call reset_phonon_cache()
    end subroutine
    subroutine checkpoint(completed)
      integer,intent(in)::completed
      open(newunit=unit,file='direct-g.bin',status='replace',access='stream',form='unformatted');write(unit)g;close(unit)
      open(newunit=unit,file='direct-right-kernels.bin',status='replace',access='stream',form='unformatted');write(unit)right_kernels;close(unit)
      open(newunit=unit,file='direct-column-square.bin',status='replace',access='stream',form='unformatted');write(unit)squares;close(unit)
      open(newunit=unit,file='direct-amax.bin',status='replace',access='stream',form='unformatted');write(unit)amax;close(unit)
      open(newunit=unit,file='direct-summary.bin',status='replace',access='stream',form='unformatted');write(unit)raw,vmax,cpu;close(unit)
      ! Metadata is last, but never an acceptance marker without terminal owner checks.
      open(newunit=unit,file='direct-checkpoint.meta',status='replace')
      write(unit,'(a)')'ordered-direct-projection-checkpoint-v1; no resume or norm adoption'
      write(unit,'(a)')ids(4)
      write(unit,*)ngap,rank,completed
      do k=1,3
        write(unit,'(a)')ids(k)
      end do
      write(unit,*)beta
      do side=1,2
        do k=1,rank
          write(unit,*)bounds(k,side,:)
        end do
      end do
      close(unit)
    end subroutine
  end subroutine
end module
