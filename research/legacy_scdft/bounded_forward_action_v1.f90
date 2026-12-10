! Ordered A times RHS columns in direction-fast storage; numerical actions only.
module bounded_forward_action_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::accumulate_forward,require_complete
contains
  subroutine accumulate_forward(left,first,block,w,z,trial,actions,next)
    integer,intent(in)::left,first
    real(dp),intent(in),contiguous::block(:,:,:),w(:),z(:),trial(:,:)
    real(dp),intent(inout),contiguous::actions(:,:)
    integer,intent(inout)::next
    integer::n,right,width,r,i,j,k
    real(dp)::a
    n=size(w);right=n-left;width=size(block,2);r=size(trial,1)
    if(left<1.or.right<1.or.width<1.or.width>32.or.size(z)/=n.or. &
       size(block,1)/=right.or.size(block,3)/=2)error stop 'Invalid forward tile'
    if(r<1.or.r>138.or.size(trial,2)/=n.or.any(shape(actions)/=[r,n])) &
       error stop 'Invalid forward RHS shape'
    if(first/=next.or.first<1.or.first+width-1>left)error stop 'Invalid forward coverage'
    if(.not.all(ieee_is_finite(block)).or..not.all(ieee_is_finite(w)).or. &
       .not.all(ieee_is_finite(z)).or..not.all(ieee_is_finite(trial)).or. &
       .not.all(ieee_is_finite(actions)))error stop 'Nonfinite forward input'
    if(any(w<0).or.any(1._dp+z<=0))error stop 'Invalid forward normalization'
    if(first==1.and.any(actions/=0))error stop 'Stale initial forward actions'
    ! RIGHT outputs accumulate successive LEFT input tiles in ascending order.
    do i=1,right
      do j=1,width
        a=-block(i,j,2)*w(first+j-1)/(1+z(left+i))
        if(.not.ieee_is_finite(a))error stop 'Nonfinite forward A10'
        do k=1,r
          actions(k,left+i)=actions(k,left+i)+a*trial(k,first+j-1)
        end do
      end do
    end do
    ! Each LEFT output is completed once over every RIGHT input in order.
    actions(:,first:first+width-1)=0
    do i=1,right
      do j=1,width
        a=-block(i,j,1)*w(left+i)/(1+z(first+j-1))
        if(.not.ieee_is_finite(a))error stop 'Nonfinite forward A01'
        do k=1,r
          actions(k,first+j-1)=actions(k,first+j-1)+a*trial(k,left+i)
        end do
      end do
    end do
    if(.not.all(ieee_is_finite(actions)))error stop 'Nonfinite forward result'
    next=first+width
  end subroutine

  subroutine require_complete(left,next)
    integer,intent(in)::left,next
    if(left<1.or.next/=left+1)error stop 'Incomplete forward actions'
  end subroutine
end module
