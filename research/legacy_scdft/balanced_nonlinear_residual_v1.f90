! Tile side channel for F0 = gap + K*chi/(1+Z); no derivative weighting.
module balanced_nonlinear_residual_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic,only:ieee_is_finite
  use balanced_product_tree_v1,only:product_tree,start_tree,push_product,finish_tree
  implicit none
  private
  public::residual_accumulator,start_residual,accumulate_residual,finish_residual
  type::residual_accumulator
    private
    type(product_tree)::right_tree
    real(dp),allocatable::chi(:),left_image(:)
    integer::left=0,next=1
  end type
contains
  subroutine start_residual(state,left,chi)
    type(residual_accumulator),intent(inout)::state
    integer,intent(in)::left
    real(dp),intent(in)::chi(:)
    if(left<1.or.left>=size(chi))error stop 'Invalid residual side counts'
    if(.not.all(ieee_is_finite(chi)))error stop 'Nonfinite residual occupation'
    call start_tree(state%right_tree,left,size(chi)-left)
    if(allocated(state%chi))deallocate(state%chi,state%left_image)
    allocate(state%chi(size(chi)),state%left_image(left))
    state%chi=chi;state%left_image=0;state%left=left;state%next=1
  end subroutine

  subroutine accumulate_residual(state,first,block)
    type(residual_accumulator),intent(inout)::state
    integer,intent(in)::first
    real(dp),intent(in)::block(:,:,:)
    type(product_tree)::left_tree
    integer::right,width,i,j
    if(.not.allocated(state%chi))error stop 'Uninitialized residual accumulator'
    right=size(state%chi)-state%left;width=size(block,2)
    if(first/=state%next.or.width<1.or.width>32.or.first+width-1>state%left) &
      error stop 'Invalid residual tile coverage'
    if(size(block,1)/=right.or.size(block,3)/=2)error stop 'Invalid residual tile shape'
    if(.not.all(ieee_is_finite(block)))error stop 'Nonfinite residual kernel'
    ! LEFT outputs each see all RIGHT leaves; distinct K plane1, no symmetry assumed.
    call start_tree(left_tree,right,width)
    do i=1,right
      call push_product(left_tree,i,block(i,:,1),state%chi(state%left+i))
    end do
    call finish_tree(left_tree,state%left_image(first:first+width-1))
    ! RIGHT outputs see LEFT leaves in global order across all tile boundaries.
    do j=1,width
      call push_product(state%right_tree,first+j-1,block(:,j,2),state%chi(first+j-1))
    end do
    state%next=first+width
  end subroutine

  subroutine finish_residual(state,z,gap,result)
    type(residual_accumulator),intent(in)::state
    real(dp),intent(in)::z(:),gap(:)
    real(dp),intent(out)::result(:)
    integer::n,i
    if(.not.allocated(state%chi))error stop 'Uninitialized residual accumulator'
    n=size(state%chi)
    if(state%next/=state%left+1)error stop 'Incomplete nonlinear residual'
    if(size(z)/=n.or.size(gap)/=n.or.size(result)/=n)error stop 'Invalid residual vector shape'
    if(.not.all(ieee_is_finite(z)).or..not.all(ieee_is_finite(gap))) &
      error stop 'Nonfinite residual normalization input'
    if(any(1._dp+z<=0))error stop 'Invalid residual normalization'
    call finish_tree(state%right_tree,result(state%left+1:))
    result(:state%left)=state%left_image
    ! The historical residual R is -F0, not this sign. B and eta use this F0.
    do i=1,n
      result(i)=gap(i)+result(i)/(1._dp+z(i))
    end do
    if(.not.all(ieee_is_finite(result)))error stop 'Nonfinite nonlinear residual'
  end subroutine
end module
