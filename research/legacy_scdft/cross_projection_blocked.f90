! Four-column reuse with original reduction order; no precision/physics change.
module cross_projection_blocked
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::accumulate_h
contains
  subroutine accumulate_h(left,first,block,w,z,cd,h,next)
    integer,intent(in)::left,first
    real(dp),intent(in),contiguous::block(:,:,:),w(:),z(:),cd(:,:)
    real(dp),intent(inout),contiguous::h(:,:)
    integer,intent(inout)::next
    real(dp),allocatable::a(:,:)
    integer::n,right,width,r,i,j
    n=size(w);right=n-left;width=size(block,2);r=size(cd,1)
    if(left<1.or.right<1.or.size(z)/=n.or.width<1.or.width>32.or. &
       size(block,1)/=right.or.size(block,3)/=2)error stop 'Invalid H tile context'
    if(r<1.or.r>64.or.size(cd,2)/=n.or.any(shape(h)/=[r,n]))error stop 'Invalid H projection shape'
    if(first/=next.or.first<1.or.first+width-1>left)error stop 'Noncontiguous H coverage'
    if(.not.all(ieee_is_finite(block)).or..not.all(ieee_is_finite(w)).or..not.all(ieee_is_finite(z)).or. &
       .not.all(ieee_is_finite(cd)).or..not.all(ieee_is_finite(h)))error stop 'Nonfinite H projection input'
    if(any(1._dp+z<=0))error stop 'Invalid H normalization'
    if(first==1.and.any(h/=0))error stop 'Stale initial H'
    allocate(a(right,width))
    do j=1,width
      do i=1,right
        a(i,j)=-block(i,j,1)*w(left+i)/(1+z(first+j-1))
      end do
    end do
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite H A01'
    call product_nt(cd(:,first:first+width-1),a,h(:,left+1:n))
    do j=1,width
      do i=1,right
        a(i,j)=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
      end do
    end do
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite H A10'
    h(:,first:first+width-1)=0
    call product_nn(cd(:,left+1:n),a,h(:,first:first+width-1))
    if(.not.all(ieee_is_finite(h)))error stop 'Nonfinite accumulated H'
    next=first+width
  end subroutine
  subroutine product_nn(x,y,out)
    real(dp),intent(in),contiguous::x(:,:),y(:,:)
    real(dp),intent(inout),contiguous::out(:,:)
    integer::j,l,i,full
    real(dp)::t1,t2,t3,t4,v
    full=size(out,2)-mod(size(out,2),4)
    do j=1,full,4
      do l=1,size(x,2)
        t1=y(l,j);t2=y(l,j+1);t3=y(l,j+2);t4=y(l,j+3)
        do i=1,size(x,1)
          v=x(i,l)
          out(i,j)=out(i,j)+v*t1;out(i,j+1)=out(i,j+1)+v*t2
          out(i,j+2)=out(i,j+2)+v*t3;out(i,j+3)=out(i,j+3)+v*t4
        end do
      end do
    end do
    ! Real final tiles need one to three remaining output columns.
    do j=full+1,size(out,2)
      do l=1,size(x,2)
        t1=y(l,j)
        do i=1,size(x,1)
          out(i,j)=out(i,j)+x(i,l)*t1
        end do
      end do
    end do
  end subroutine
  subroutine product_nt(x,y,out)
    real(dp),intent(in),contiguous::x(:,:),y(:,:)
    real(dp),intent(inout),contiguous::out(:,:)
    integer::j,l,i,full
    real(dp)::t1,t2,t3,t4,v
    full=size(out,2)-mod(size(out,2),4)
    do j=1,full,4
      do l=1,size(x,2)
        t1=y(j,l);t2=y(j+1,l);t3=y(j+2,l);t4=y(j+3,l)
        do i=1,size(x,1)
          v=x(i,l)
          out(i,j)=out(i,j)+v*t1;out(i,j+1)=out(i,j+1)+v*t2
          out(i,j+2)=out(i,j+2)+v*t3;out(i,j+3)=out(i,j+3)+v*t4
        end do
      end do
    end do
    do j=full+1,size(out,2)
      do l=1,size(x,2)
        t1=y(j,l)
        do i=1,size(x,1)
          out(i,j)=out(i,j)+x(i,l)*t1
        end do
      end do
    end do
  end subroutine
end module
