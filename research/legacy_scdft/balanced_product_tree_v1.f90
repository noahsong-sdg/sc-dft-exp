! One product per leaf, followed by the complete zero-padded binary tree.
! Bounds require strict compilation: nearest/gradual binary64, no reassociation/FMA.
module balanced_product_tree_v1
  use iso_fortran_env,only:dp=>real64
  use ieee_arithmetic
  implicit none
  private
  public::product_tree,start_tree,push_product,finish_tree
  type::product_tree
    private
    real(dp),allocatable::bins(:,:)
    integer::leaves=0,used=0,depth=0
  end type
contains
  subroutine strict_arithmetic()
    type(ieee_round_type)::mode
    logical::gradual
    if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.maxexponent(0._dp)/=1024.or. &
       minexponent(0._dp)/=-1021.or.storage_size(0._dp)/=64)error stop 'Tree requires binary64'
    if(.not.ieee_support_rounding(ieee_nearest,0._dp).or. &
       .not.ieee_support_underflow_control(0._dp))error stop 'Unsupported tree arithmetic'
    call ieee_get_rounding_mode(mode);call ieee_get_underflow_mode(gradual)
    if(mode/=ieee_nearest.or..not.gradual)error stop 'Tree requires nearest and gradual'
  end subroutine

  subroutine start_tree(tree,leaves,outputs)
    type(product_tree),intent(inout)::tree
    integer,intent(in)::leaves,outputs
    integer::p
    call strict_arithmetic()
    if(leaves<1.or.outputs<1)error stop 'Invalid product tree dimensions'
    tree%depth=0;p=1
    do while(p<leaves)
      if(p>huge(p)/2)error stop 'Product tree count overflow'
      p=2*p;tree%depth=tree%depth+1
    end do
    if(allocated(tree%bins))deallocate(tree%bins)
    allocate(tree%bins(outputs,tree%depth+1))
    tree%bins=0;tree%leaves=leaves;tree%used=0
  end subroutine

  subroutine push_product(tree,index,a,x)
    type(product_tree),intent(inout)::tree
    integer,intent(in)::index
    real(dp),intent(in)::a(:),x
    real(dp)::carry
    integer::i,k
    call strict_arithmetic()
    if(.not.allocated(tree%bins))error stop 'Uninitialized product tree'
    if(index/=tree%used+1.or.index>tree%leaves)error stop 'Invalid product tree coverage'
    if(size(a)/=size(tree%bins,1))error stop 'Invalid product tree shape'
    if(.not.all(ieee_is_finite(a)).or..not.ieee_is_finite(x))error stop 'Nonfinite tree input'
    do i=1,size(a)
      carry=a(i)*x;k=1
      if(.not.ieee_is_finite(carry))error stop 'Nonfinite tree product'
      do while(btest(tree%used,k-1))
        carry=tree%bins(i,k)+carry;k=k+1
        if(.not.ieee_is_finite(carry))error stop 'Nonfinite tree sum'
      end do
      tree%bins(i,k)=carry
    end do
    tree%used=tree%used+1
  end subroutine

  subroutine finish_tree(tree,result)
    type(product_tree),intent(in)::tree
    real(dp),intent(out)::result(:)
    real(dp)::carry
    integer::i,k
    call strict_arithmetic()
    if(.not.allocated(tree%bins))error stop 'Uninitialized product tree'
    if(tree%used/=tree%leaves)error stop 'Incomplete product tree'
    if(size(result)/=size(tree%bins,1))error stop 'Invalid tree result shape'
    do i=1,size(result)
      if(btest(tree%used,tree%depth))then
        carry=tree%bins(i,tree%depth+1)
      else
        carry=0
        ! Pad the unfinished RIGHT subtree at every level; never fold bins flat.
        do k=1,tree%depth
          if(btest(tree%used,k-1))then
            carry=tree%bins(i,k)+carry
          else
            carry=carry+0._dp
          end if
          if(.not.ieee_is_finite(carry))error stop 'Nonfinite padded tree sum'
        end do
      end if
      result(i)=carry
    end do
  end subroutine
end module
