! Arbitrary signed test weights in rank-major storage; same two oriented kernels.
module cross_projection_core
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
    call dgemm('N','T',r,right,width,1._dp,cd(1,first),r,a(1,1),right,1._dp,h(1,left+1),r)
    do j=1,width
      do i=1,right
        a(i,j)=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
      end do
    end do
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite H A10'
    call dgemm('N','N',r,width,right,1._dp,cd(1,left+1),r,a(1,1),right,0._dp,h(1,first),r)
    if(.not.all(ieee_is_finite(h)))error stop 'Nonfinite accumulated H'
    next=first+width
  end subroutine
end module
