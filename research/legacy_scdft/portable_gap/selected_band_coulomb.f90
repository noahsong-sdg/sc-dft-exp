! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Same native two-channel transform and whole-input hash, one target band retained.
module selected_band_coulomb
  use kinds, only: dp
  use iso_c_binding, only: c_ptr,c_int64_t,c_char
  use iso_fortran_env, only: int64,iostat_end
  use streamed_coulomb, only: read_header,record_tag,finish_record, &
    hash_stream_begin,hash_stream_update,hash_stream_finish
  use,intrinsic :: ieee_arithmetic, only: ieee_is_finite
  implicit none
contains
  subroutine read_selected_band(directory,prefix,nb,nk,nq,nc,grid,bg,xq,band,lz,expected,values,selected_sha)
    character(*),intent(in) :: directory,prefix,expected
    integer,intent(in) :: nb,nk,nq,nc,grid(3),band
    real(dp),intent(in) :: bg(3,3),xq(3,nq)
    logical,intent(in) :: lz
    real(dp),allocatable,intent(out) :: values(:,:,:,:)
    character(64),intent(out) :: selected_sha
    real(dp),allocatable :: block(:,:,:,:)
    type(c_ptr) :: full_hash,selected_hash
    character(c_char) :: sha(64)
    character(64) :: full_text
    character(24) :: suffix
    character :: extra
    integer :: iq,unit,ios,got_grid(3),got_nb,got_nc,i,record_bytes
    real(dp) :: q(3)
    if(nb<1.or.nb>26.or.nk<1.or.nk>512.or.nq<1.or.nq>26.or.nc<1.or.nc>10 &
       .or.band<1.or.band>nb.or.any(grid<1).or.any(grid>8)) error stop 'Selected-band domain'
    if(product(grid)/=nk) error stop 'Selected-band grid shape'
    if(len_trim(expected)/=64.or.verify(expected,'0123456789abcdef')/=0) error stop 'Full SHA required'
    if(.not.all(ieee_is_finite(bg)).or..not.all(ieee_is_finite(xq))) error stop 'Nonfinite q context'
    record_bytes=8*nc*nb*nb*nk
    allocate(values(2*nc,nb,nk,nq),block(2*nc,nb,nb,nk))
    if(hash_stream_begin(full_hash)/=0) error stop 'Full SHA start failed'
    if(hash_stream_begin(selected_hash)/=0) error stop 'Selected SHA start failed'
    do iq=1,nq
      write(suffix,'(i0)') iq
      open(newunit=unit,file=trim(directory)//trim(prefix)//'.vel'//trim(suffix), &
        status='old',access='stream',form='unformatted',iostat=ios)
      if(ios/=0) error stop 'Missing native coefficient file'
      call read_header(unit,got_grid,got_nb,q,got_nc)
      if(any(got_grid/=grid).or.got_nb/=nb.or.got_nc/=nc) error stop 'Stale native coefficient metadata'
      if(.not.all(ieee_is_finite(q))) error stop 'Nonfinite native q metadata'
      q=matmul(bg,q)
      if(any(abs(q-xq(:,iq))>1.e-5_dp)) error stop 'Stale native q context'
      call record_tag(unit,record_bytes)
      read(unit,iostat=ios) block(1:nc,:,:,:)
      if(ios/=0) error stop 'Truncated Coulomb channel'
      call finish_record(unit,record_bytes)
      call record_tag(unit,record_bytes)
      read(unit,iostat=ios) block(nc+1:2*nc,:,:,:)
      if(ios/=0) error stop 'Truncated spin channel'
      call finish_record(unit,record_bytes)
      read(unit,iostat=ios) extra
      if(ios/=iostat_end) error stop 'Extra native coefficient bytes'
      close(unit)
      if(.not.all(ieee_is_finite(block))) error stop 'Nonfinite raw coefficient'
      block(1:nc,:,:,:)=block(1:nc,:,:,:)+block(nc+1:2*nc,:,:,:)
      if(lz) block(nc+1:2*nc,:,:,:)=block(nc+1:2*nc,:,:,:)*2._dp-block(1:nc,:,:,:)
      if(.not.all(ieee_is_finite(block))) error stop 'Nonfinite transformed coefficient'
      if(hash_stream_update(full_hash,block,int(size(block),c_int64_t))/=0) error stop 'Full SHA update failed'
      values(:,:,:,iq)=block(:,:,band,:)
      if(hash_stream_update(selected_hash,values(:,:,:,iq),int(size(values(:,:,:,iq)),c_int64_t))/=0) &
        error stop 'Selected SHA update failed'
    end do
    if(hash_stream_finish(full_hash,sha)/=0) error stop 'Full SHA finish failed'
    do i=1,64
      full_text(i:i)=sha(i)
    end do
    if(full_text/=expected) error stop 'Full transformed identity failed'
    if(hash_stream_finish(selected_hash,sha)/=0) error stop 'Selected SHA finish failed'
    do i=1,64
      selected_sha(i:i)=sha(i)
    end do
    write(*,'(a,1x,a)') 'NATIVE_FULL_TRANSFORMED_HASH',full_text
    write(*,'(a,1x,a)') 'NATIVE_SELECTED_BOTH_CHANNELS_HASH',selected_sha
  end subroutine
end module
