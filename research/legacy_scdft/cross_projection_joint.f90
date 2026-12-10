! Joint H/G/QD*A and column squares; strict ordered summaries, NOT enclosures.
module cross_projection_joint
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::accumulate_joint
contains
  subroutine accumulate_joint(left,first,block,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,column_square,next)
    integer,intent(in)::left,first
    real(dp),intent(in),contiguous::block(:,:,:),w(:),z(:),cd(:,:),ut(:,:),qd(:,:),d(:)
    real(dp),intent(inout),contiguous::h(:,:),g(:,:),p(:,:),raw(:),amax(:),vmax(:),column_square(:)
    integer,intent(inout)::next
    real(dp),allocatable::a(:,:)
    real(dp)::v
    integer::n,right,width,r,i,j
    n=size(w);right=n-left;width=size(block,2);r=size(cd,1)
    if(left<1.or.right<1.or.size(z)/=n.or.size(d)/=n.or.width<1.or.width>32.or. &
       size(block,1)/=right.or.size(block,3)/=2)error stop 'Invalid HG tile context'
    if(r<1.or.r>64.or.size(cd,2)/=n.or.any(shape(ut)/=[r,n]).or.any(shape(qd)/=[r,n]).or.any(shape(p)/=[r,n]).or.size(column_square)/=n.or. &
       any(shape(h)/=[r,n]).or.any(shape(g)/=[r,n]).or.size(raw)/=2.or.size(amax)/=n.or.size(vmax)/=2)error stop 'Invalid HG shape'
    if(first/=next.or.first<1.or.first+width-1>left)error stop 'Noncontiguous HG coverage'
    if(.not.all(ieee_is_finite(block)).or..not.all(ieee_is_finite(w)).or..not.all(ieee_is_finite(z)).or. &
       .not.all(ieee_is_finite(qd)).or..not.all(ieee_is_finite(cd)).or..not.all(ieee_is_finite(ut)).or..not.all(ieee_is_finite(d)).or. &
       .not.all(ieee_is_finite(h)).or..not.all(ieee_is_finite(g)).or. &
       .not.all(ieee_is_finite(p)).or..not.all(ieee_is_finite(column_square)).or. &
       .not.all(ieee_is_finite(raw)).or..not.all(ieee_is_finite(amax)).or. &
       .not.all(ieee_is_finite(vmax)))error stop 'Nonfinite HG input'
    if(any(1._dp+z<=0).or.any(d<0).or.any(raw<0).or.any(amax<0).or.any(vmax<0).or.any(column_square<0))error stop 'Invalid HG normalization or squares'
    if(first==1.and.(any(p/=0).or.any(column_square/=0).or.any(h/=0).or.any(g/=0).or.any(raw/=0).or.any(amax/=0).or.any(vmax/=0)))error stop 'Stale initial HG'
    allocate(a(right,width))
    do j=1,width
      do i=1,right
        a(i,j)=-block(i,j,1)*w(left+i)/(1+z(first+j-1))
        column_square(left+i)=column_square(left+i)+a(i,j)*a(i,j)
        v=a(i,j)*d(left+i);raw(1)=raw(1)+v*v
        amax(left+i)=max(amax(left+i),abs(a(i,j)));vmax(1)=max(vmax(1),abs(v))
      end do
    end do
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite HG A01'
    call pair_nt(cd(:,first:first+width-1),ut(:,first:first+width-1),qd(:,first:first+width-1),a,h(:,left+1:n),g(:,left+1:n),p(:,left+1:n))
    do j=1,width
      do i=1,right
        a(i,j)=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
        column_square(first+j-1)=column_square(first+j-1)+a(i,j)*a(i,j)
        v=a(i,j)*d(first+j-1);raw(2)=raw(2)+v*v
        amax(first+j-1)=max(amax(first+j-1),abs(a(i,j)));vmax(2)=max(vmax(2),abs(v))
      end do
    end do
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite HG A10'
    h(:,first:first+width-1)=0;g(:,first:first+width-1)=0;p(:,first:first+width-1)=0
    call pair_nn(cd(:,left+1:n),ut(:,left+1:n),qd(:,left+1:n),a,h(:,first:first+width-1),g(:,first:first+width-1),p(:,first:first+width-1))
    if(.not.all(ieee_is_finite(h)).or..not.all(ieee_is_finite(g)).or. &
       .not.all(ieee_is_finite(p)).or..not.all(ieee_is_finite(column_square)).or. &
       .not.all(ieee_is_finite(raw)).or..not.all(ieee_is_finite(amax)).or. &
       .not.all(ieee_is_finite(vmax)))error stop 'Nonfinite accumulated HG'
    next=first+width
  end subroutine
  subroutine pair_nn(x,y,z,a,h,g,p)
    real(dp),intent(in),contiguous::x(:,:),y(:,:),z(:,:),a(:,:)
    real(dp),intent(inout),contiguous::h(:,:),g(:,:),p(:,:)
    integer::j,l,i,full
    real(dp)::t1,t2,t3,t4,v,u,q
    full=size(h,2)-mod(size(h,2),4)
    do j=1,full,4
      do l=1,size(x,2)
        t1=a(l,j);t2=a(l,j+1);t3=a(l,j+2);t4=a(l,j+3)
        do i=1,size(x,1)
          v=x(i,l);u=y(i,l);q=z(i,l)
          h(i,j)=h(i,j)+v*t1;h(i,j+1)=h(i,j+1)+v*t2
          h(i,j+2)=h(i,j+2)+v*t3;h(i,j+3)=h(i,j+3)+v*t4
          g(i,j)=g(i,j)+u*t1;g(i,j+1)=g(i,j+1)+u*t2
          g(i,j+2)=g(i,j+2)+u*t3;g(i,j+3)=g(i,j+3)+u*t4
          p(i,j)=p(i,j)+q*t1;p(i,j+1)=p(i,j+1)+q*t2
          p(i,j+2)=p(i,j+2)+q*t3;p(i,j+3)=p(i,j+3)+q*t4
        end do
      end do
    end do
    do j=full+1,size(h,2)
      do l=1,size(x,2)
        t1=a(l,j)
        do i=1,size(x,1)
          h(i,j)=h(i,j)+x(i,l)*t1;g(i,j)=g(i,j)+y(i,l)*t1;p(i,j)=p(i,j)+z(i,l)*t1
        end do
      end do
    end do
  end subroutine
  subroutine pair_nt(x,y,z,a,h,g,p)
    real(dp),intent(in),contiguous::x(:,:),y(:,:),z(:,:),a(:,:)
    real(dp),intent(inout),contiguous::h(:,:),g(:,:),p(:,:)
    integer::j,l,i,full
    real(dp)::t1,t2,t3,t4,v,u,q
    full=size(h,2)-mod(size(h,2),4)
    do j=1,full,4
      do l=1,size(x,2)
        t1=a(j,l);t2=a(j+1,l);t3=a(j+2,l);t4=a(j+3,l)
        do i=1,size(x,1)
          v=x(i,l);u=y(i,l);q=z(i,l)
          h(i,j)=h(i,j)+v*t1;h(i,j+1)=h(i,j+1)+v*t2
          h(i,j+2)=h(i,j+2)+v*t3;h(i,j+3)=h(i,j+3)+v*t4
          g(i,j)=g(i,j)+u*t1;g(i,j+1)=g(i,j+1)+u*t2
          g(i,j+2)=g(i,j+2)+u*t3;g(i,j+3)=g(i,j+3)+u*t4
          p(i,j)=p(i,j)+q*t1;p(i,j+1)=p(i,j+1)+q*t2
          p(i,j+2)=p(i,j+2)+q*t3;p(i,j+3)=p(i,j+3)+q*t4
        end do
      end do
    end do
    do j=full+1,size(h,2)
      do l=1,size(x,2)
        t1=a(j,l)
        do i=1,size(x,1)
          h(i,j)=h(i,j)+x(i,l)*t1;g(i,j)=g(i,j)+y(i,l)*t1;p(i,j)=p(i,j)+z(i,l)*t1
        end do
      end do
    end do
  end subroutine
end module
