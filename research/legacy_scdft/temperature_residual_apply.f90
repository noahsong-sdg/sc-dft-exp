! Ordered rank1 nonlinear map: exact native pair kernel, bounded64row tile.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_residual_apply
  use kinds,only:dp
  use iso_fortran_env,only:int64
  use sctk_val,only:ngap,ngapmax,beta,kindx
  use linear_image_checkpoint,only:read_linear_image_checkpoint,write_linear_image_checkpoint
  use tiled_operator,only:build_tile
  use slab_operator,only:ensure_slab,clear_slab
  use tc_native_oracle,only:native_pair
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::apply_rows
contains
  subroutine apply_rows(root,context,first,last,previous,chi)
    character(*),intent(in)::root,context,previous
    integer,intent(in)::first,last
    real(dp),intent(in)::chi(:,:)
    real(dp),allocatable::images(:,:,:),tile(:,:,:)
    real(dp)::before(3),expected(3,2),actual(3,2),pair(2),reference,error,bound,largest,wall
    integer::next,stopat,i,j,k,left(3),right(3),unit,g
    integer(int64)::rate,t0,t1
    character(1024)::directory
    character(6)::label
    if(first<1.or.last<first.or.last>ngap(1).or.mod(first-1,64)/=0.or. &
       (last/=ngap(1).and.mod(last,64)/=0))error stop 'Residual row boundary'
    if((first==1).neqv.(previous=='-'))error stop 'Residual predecessor boundary'
    if(any(shape(chi)/=[ngapmax,2]).or..not.all(ieee_is_finite(chi)))error stop 'Residual occupation shape/data'
    do g=1,2
      if(any(chi(ngap(g)+1:,g)/=0))error stop 'Residual occupation padding'
    end do
    allocate(images(ngapmax,2,1));images=0
    if(first>1)call read_linear_image_checkpoint(previous,context,[ngap,ngapmax,1],beta,first-1,images)
    left=[first,(first+last)/2,last];right=[1,max(1,ngap(2)/2),ngap(2)]
    before=images(right,2,1)
    call clear_slab();call system_clock(t0,rate)
    do next=first,last,64
      stopat=min(next+63,last)
      allocate(tile(ngap(2),next:stopat,2))
      call build_tile(next,stopat,tile,1)
      call dgemv('T',ngap(2),stopat-next+1,1._dp,tile(:,:,1),ngap(2),chi(:,2),1, &
        1._dp,images(next:stopat,1,1),1)
      call dgemv('N',ngap(2),stopat-next+1,1._dp,tile(:,:,2),ngap(2),chi(next:stopat,1),1, &
        1._dp,images(:,2,1),1)
      deallocate(tile)
      if(mod(stopat,8192)==0.or.stopat==last)then
        write(label,'(i6.6)')stopat
        directory=trim(root)//'/checkpoint-'//label
        call write_linear_image_checkpoint(trim(directory),context,[ngap,ngapmax,1],beta,stopat,images)
      end if
    end do
    call system_clock(t1);wall=real(t1-t0,dp)/rate
    ! Independent uncached full left rows and this pass's right increments.
    expected=0
    do k=1,3
      i=left(k);reference=0
      call ensure_slab(kindx(i,1),1)
      do j=1,ngap(2)
        call native_pair(i,j,pair);reference=reference+pair(1)*chi(j,2)
      end do
      expected(k,1)=reference;actual(k,1)=images(i,1,1)
    end do
    do i=first,last
      call ensure_slab(kindx(i,1),1)
      do k=1,3
        j=right(k);call native_pair(i,j,pair)
        expected(k,2)=expected(k,2)+pair(2)*chi(i,1)
      end do
    end do
    actual(:,2)=images(right,2,1)-before
    error=maxval(abs(actual-expected));largest=maxval(abs(expected));bound=2.e-13_dp+2.e-12_dp*largest
    if(.not.all(ieee_is_finite(images)).or..not.all(ieee_is_finite(expected)).or.error>bound) &
      error stop 'Uncached nonlinear map mismatch'
    open(newunit=unit,file=trim(root)//'/residual-diagnostics.meta',status='new')
    write(unit,'(a)')'temperature-2K-native-residual-action-v1; unnormalized'
    write(unit,'(a)')context
    write(unit,*)first,last
    write(unit,'(4es26.17e3)')wall,error,bound,largest
    close(unit)
    open(newunit=unit,file=trim(root)//'/residual-controls.bin',status='new',access='stream',form='unformatted')
    write(unit)expected,actual
    close(unit)
  end subroutine
end module
