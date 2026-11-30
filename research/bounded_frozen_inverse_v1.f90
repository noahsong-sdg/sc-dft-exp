! Apply the chosen stored Bnew=T B0, without solving or refitting any factor.
module bounded_frozen_inverse_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::apply_frozen_inverse
contains
  subroutine apply_frozen_inverse(left,u,q,c,d0,w0,ws,y)
    integer,intent(in)::left
    real(dp),intent(in),contiguous::u(:,:),q(:,:),c(:,:),d0(:),w0(:,:),ws(:,:,:)
    real(dp),intent(inout),contiguous::y(:,:)
    ! Only rank-by-RHS scratch: no full state-by-RHS copy or dense operator.
    real(dp)::a(138,64),b(138,64),v
    integer::n,r,h,i,j,k,l,side,first,last
    n=size(d0);r=size(u,2);h=size(y,1)
    if(left<1.or.left>=n.or.r<1.or.r>64.or.h<1.or.h>138)error stop 'Invalid frozen dimensions'
    if(any(shape(u)/=[n,r]).or.any(shape(q)/=[n,r]).or.any(shape(c)/=[r,n]).or. &
       any(shape(w0)/=[r,r]).or.any(shape(ws)/=[r,r,2]).or.size(y,2)/=n) &
       error stop 'Invalid frozen factor shape'
    if(.not.all(ieee_is_finite(u)).or..not.all(ieee_is_finite(q)).or. &
       .not.all(ieee_is_finite(c)).or..not.all(ieee_is_finite(d0)).or. &
       .not.all(ieee_is_finite(w0)).or..not.all(ieee_is_finite(ws)).or. &
       .not.all(ieee_is_finite(y)))error stop 'Nonfinite frozen input'
    if(any(d0<0))error stop 'Negative frozen derivative'
    ! Complete all Q^T D0 y coefficients before updating y by U W0.
    a=0
    do i=1,n
      do j=1,r
        v=q(i,j)*d0(i)
        do k=1,h
          a(k,j)=a(k,j)+v*y(k,i)
        end do
      end do
    end do
    b=0
    do j=1,r
      do l=1,r
        do k=1,h
          b(k,j)=b(k,j)+w0(j,l)*a(k,l)
        end do
      end do
    end do
    call update(1,n)
    ! Each T block acts on the completed B0 result, using the stored Ws.
    do side=1,2
      first=1;last=left
      if(side==2)then
        first=left+1;last=n
      end if
      a=0
      do i=first,last
        do j=1,r
          v=c(j,i)*d0(i)
          do k=1,h
            a(k,j)=a(k,j)+v*y(k,i)
          end do
        end do
      end do
      b=0
      do j=1,r
        do l=1,r
          do k=1,h
            b(k,j)=b(k,j)+ws(j,l,side)*a(k,l)
          end do
        end do
      end do
      call update(first,last)
    end do
  contains
    subroutine update(lo,hi)
      integer,intent(in)::lo,hi
      if(.not.all(ieee_is_finite(a)).or..not.all(ieee_is_finite(b)))error stop 'Nonfinite frozen coefficients'
      do i=lo,hi
        do j=1,r
          do k=1,h
            y(k,i)=y(k,i)+u(i,j)*b(k,j)
          end do
        end do
      end do
      if(.not.all(ieee_is_finite(y)))error stop 'Nonfinite frozen result'
    end subroutine
  end subroutine
end module
