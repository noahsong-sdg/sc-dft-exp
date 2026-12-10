! Candidate: reuse each RIGHT factor row across independent LEFT input columns.
! Preserves each scalar reduction order; numerical summaries, NOT enclosures.
module direct_projection_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::accumulate_direct
contains
  subroutine accumulate_direct(layout,left,first,block,w,z,points,g,next)
    character(*),intent(in)::layout
    integer,intent(in)::left,first
    real(dp),intent(in),contiguous::block(:,:,:),w(:),z(:),points(:,:)
    real(dp),intent(inout),contiguous::g(:,:)
    integer,intent(inout)::next
    real(dp)::a
    integer::n,right,width,r,i,j,k
    ! A caller must verify file identities and formation errors separately.
    if(layout/='direction-fast-points-v1')error stop 'Invalid direct point layout'
    n=size(w);right=n-left;width=size(block,2);r=size(points,1)
    if(left<1.or.right<1.or.width<1.or.width>32.or.size(z)/=n.or. &
       size(block,1)/=right.or.size(block,3)/=2)error stop 'Invalid direct tile'
    if(r<1.or.r>64.or.size(points,2)/=n.or.any(shape(g)/=[r,n]))error stop 'Invalid direct shape'
    if(first/=next.or.first<1.or.first+width-1>left)error stop 'Invalid direct coverage'
    if(.not.all(ieee_is_finite(block)).or..not.all(ieee_is_finite(w)).or. &
       .not.all(ieee_is_finite(z)).or..not.all(ieee_is_finite(points)).or. &
       .not.all(ieee_is_finite(g)))error stop 'Nonfinite direct input'
    if(any(1._dp+z<=0))error stop 'Invalid direct normalization'
    if(first==1.and.any(g/=0))error stop 'Stale initial direct projection'
    ! RIGHT input columns: successive LEFT output tiles accumulate in order.
    do i=1,right
      do j=1,width
        a=-block(i,j,1)*w(left+i)/(1+z(first+j-1))
        if(.not.ieee_is_finite(a))error stop 'Nonfinite direct A01'
        do k=1,r
          g(k,left+i)=g(k,left+i)+points(k,first+j-1)*a
        end do
      end do
    end do
    ! LEFT input columns: each is reduced over every RIGHT output once.
    g(:,first:first+width-1)=0
    do i=1,right
      do j=1,width
        a=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
        if(.not.ieee_is_finite(a))error stop 'Nonfinite direct A10'
        do k=1,r
          g(k,first+j-1)=g(k,first+j-1)+points(k,left+i)*a
        end do
      end do
    end do
    if(.not.all(ieee_is_finite(g)))error stop 'Nonfinite direct projection'
    next=first+width
  end subroutine
end module
