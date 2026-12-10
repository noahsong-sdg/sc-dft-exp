! Independent complete sums, including an interrupted imported prefix.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_completion_controls
  use kinds,only:dp
  use sctk_val,only:ngap,ngapmax,beta,kindx
  use tc_native_oracle,only:native_pair
  use slab_operator,only:ensure_slab
  use linear_image_checkpoint,only:read_linear_image_checkpoint
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
contains
  subroutine qualify_completion(root,context,done,chi)
    character(*),intent(in)::root,context
    integer,intent(in)::done
    real(dp),intent(in)::chi(:,:)
    real(dp),allocatable::image(:,:,:)
    real(dp)::expected(9),actual(9),pair(2),error,bound,largest
    integer::left(6),right(3),i,j,k,unit
    character(6)::label
    if(done<1.or.done>=ngap(1).or.mod(done,64)/=0)error stop 'Completion prefix boundary'
    if(any(shape(chi)/=[ngapmax,2]).or..not.all(ieee_is_finite(chi)))error stop 'Completion weights'
    allocate(image(ngapmax,2,1))
    write(label,'(i6.6)')ngap(1)
    call read_linear_image_checkpoint(trim(root)//'/checkpoint-'//label,context,[ngap,ngapmax,1],beta,ngap(1),image)
    left=[1,max(1,done/2),done,done+1,(done+1+ngap(1))/2,ngap(1)]
    right=[1,max(1,ngap(2)/2),ngap(2)]
    expected=0
    do k=1,6
      i=left(k);call ensure_slab(kindx(i,1),1)
      do j=1,ngap(2)
        call native_pair(i,j,pair)
        expected(k)=expected(k)+pair(1)*chi(j,2)
      end do
      actual(k)=image(i,1,1)
    end do
    ! These are COMPLETE right sums: deliberately start at1, not done+1.
    do i=1,ngap(1)
      call ensure_slab(kindx(i,1),1)
      do k=1,3
        j=right(k);call native_pair(i,j,pair)
        expected(6+k)=expected(6+k)+pair(2)*chi(i,1)
      end do
    end do
    actual(7:9)=image(right,2,1)
    error=maxval(abs(expected-actual));largest=maxval(abs(expected));bound=2.e-13_dp+2.e-12_dp*largest
    if(.not.all(ieee_is_finite(expected)).or.error>bound)error stop 'Complete imported/new controls failed'
    open(newunit=unit,file='completion-controls.bin',status='new',access='stream',form='unformatted')
    write(unit)expected,actual
    close(unit)
    open(newunit=unit,file='completion-controls.meta',status='new')
    write(unit,'(a)')'temperature-2K-complete-prefix-controls-v1'
    write(unit,'(a)')context
    write(unit,*)done,left,right
    write(unit,'(3es26.17e3)')error,bound,largest
    close(unit)
  end subroutine
end module
