! Stream a weighted A pass or a complete E=I-Bnew(I-AD0) numerical action.
! True-D difference and all numerical error bounds are supplied externally.
module streamed_e_action_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic
  use bounded_forward_action_v1,only:accumulate_forward,require_complete
  use bounded_frozen_inverse_v1,only:apply_frozen_inverse
  implicit none
  private
  public::forward_pass,apply_e
  abstract interface
    subroutine tile_provider(first,last,block)
      import dp
      integer,intent(in)::first,last
      real(dp),intent(inout)::block(:,:,:)
    end subroutine
  end interface
contains
  subroutine forward_pass(left,stopat,w,z,d0,trial,weighted,actions,provider,cpu)
    integer,intent(in)::left,stopat
    real(dp),intent(in),contiguous::w(:),z(:),d0(:),trial(:,:)
    real(dp),intent(out),contiguous::weighted(:,:),actions(:,:)
    procedure(tile_provider)::provider
    real(dp),intent(out)::cpu(2)
    real(dp),allocatable::block(:,:,:)
    real(dp)::start,finish
    integer::n,h,i,k,first,last,next
    call strict_arithmetic()
    n=size(w);h=size(trial,1)
    if(left<1.or.left>=n.or.stopat<1.or.stopat>left)error stop 'Invalid E pass coverage'
    if(stopat/=left.and.mod(stopat,32)/=0)error stop 'Partial E pass splits tile'
    if(h<1.or.h>138.or.size(trial,2)/=n.or.size(z)/=n.or.size(d0)/=n.or. &
       any(shape(weighted)/=[h,n]).or.any(shape(actions)/=[h,n]))error stop 'Invalid E pass shapes'
    if(.not.all(ieee_is_finite(d0)).or..not.all(ieee_is_finite(trial)).or. &
       .not.all(ieee_is_finite(w)).or..not.all(ieee_is_finite(z)))error stop 'Nonfinite E pass input'
    if(any(d0<0).or.any(w<0).or.any(1._dp+z<=0))error stop 'Invalid E pass normalization'
    do i=1,n
      do k=1,h
        weighted(k,i)=d0(i)*trial(k,i)
      end do
    end do
    if(.not.all(ieee_is_finite(weighted)))error stop 'Nonfinite weighted E trial'
    actions=0;cpu=0;next=1
    do first=1,stopat,32
      last=min(first+31,stopat);allocate(block(n-left,last-first+1,2))
      ! A provider that leaves a plane/entry unwritten must fail finite checks.
      block=ieee_value(0._dp,ieee_quiet_nan)
      call cpu_time(start);call provider(first,last,block);call cpu_time(finish)
      cpu(1)=cpu(1)+finish-start
      call cpu_time(start)
      call accumulate_forward(left,first,block,w,z,weighted,actions,next)
      call cpu_time(finish);cpu(2)=cpu(2)+finish-start
      deallocate(block)
    end do
    if(next/=stopat+1)error stop 'Incomplete requested E forward pass'
    ! Partial output is A over only the requested LEFT tiles, never an E action.
    if(stopat==left)call require_complete(left,next)
  end subroutine

  subroutine apply_e(left,w,z,d0,u,q,c,w0,ws,trial,weighted,actions,provider,cpu)
    integer,intent(in)::left
    real(dp),intent(in),contiguous::w(:),z(:),d0(:),u(:,:),q(:,:),c(:,:),w0(:,:),ws(:,:,:),trial(:,:)
    real(dp),intent(out),contiguous::weighted(:,:),actions(:,:)
    procedure(tile_provider)::provider
    real(dp),intent(out)::cpu(3)
    real(dp)::start,finish
    integer::i,k
    call forward_pass(left,left,w,z,d0,trial,weighted,actions,provider,cpu(:2))
    call cpu_time(start)
    ! The complete forward result is consumed before either subtraction/B step.
    do i=1,size(w)
      do k=1,size(trial,1)
        actions(k,i)=trial(k,i)-actions(k,i)
      end do
    end do
    call apply_frozen_inverse(left,u,q,c,d0,w0,ws,actions)
    do i=1,size(w)
      do k=1,size(trial,1)
        actions(k,i)=trial(k,i)-actions(k,i)
      end do
    end do
    if(.not.all(ieee_is_finite(actions)))error stop 'Nonfinite E result'
    call cpu_time(finish);cpu(3)=finish-start
  end subroutine

  subroutine strict_arithmetic()
    type(ieee_round_type)::rounding
    real(dp),volatile::probe
    if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.minexponent(0._dp)/=-1021.or. &
       maxexponent(0._dp)/=1024.or.storage_size(0._dp)/=64)error stop 'Unsupported E binary64'
    if(.not.ieee_support_denormal(0._dp).or..not.ieee_support_rounding(ieee_nearest,0._dp)) &
       error stop 'Unsupported E IEEE arithmetic'
    call ieee_get_rounding_mode(rounding)
    if(rounding/=ieee_nearest)error stop 'E nearest rounding required'
    probe=tiny(0._dp);probe=probe/2
    if(probe==0.or.probe*2/=tiny(0._dp))error stop 'E gradual underflow required'
  end subroutine
end module
