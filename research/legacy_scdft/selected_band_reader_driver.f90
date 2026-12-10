! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
program selected_band_reader_driver
  use kinds
  use selected_band_coulomb
  implicit none
  real(dp) :: at(3,3),bg(3,3),xq(3,26),det
  real(dp),allocatable :: values(:,:,:,:)
  integer :: u,n,nq,nsym,j,ios,s(3,3,48)
  logical :: tr
  character(1024) :: directory,extra
  character(80) :: tag
  character(64) :: sha
  open(newunit=u,file='geometry.in',status='old')
  read(u,'(a)') tag
  if(trim(tag)/='shifted-kernel-geometry-v1') error stop 'geometry schema'
  read(u,*) n,nq,nsym,tr
  if(n/=8.or.nq/=26.or.nsym/=48) error stop 'registered geometry'
  read(u,*) at
  read(u,*) s
  read(u,*) xq
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'trailing geometry'
  close(u)
  do j=1,3
    bg(:,j)=cross(at(:,modulo(j,3)+1),at(:,modulo(j+1,3)+1))
  end do
  det=dot_product(at(:,1),bg(:,1))
  if(abs(det)<1.e-12_dp) error stop 'singular cell'
  bg=bg/det
  open(newunit=u,file='reader-control.in',status='old')
  read(u,'(a)') tag
  if(trim(tag)/='selected-band-reader-v1') error stop 'reader schema'
  read(u,'(a)') directory
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'trailing reader control'
  close(u)
  call read_selected_band(trim(directory),'pwscf',26,512,26,10,[8,8,8],bg,xq,7,.true., &
    '7b304e91a264759dc1e94b9e68d8c2e5c4b3d6094cf553f8619260fce0ecb6fe',values,sha)
  if(any(shape(values)/=[20,26,512,26])) error stop 'selected payload shape'
  open(newunit=u,file='selected-both-channels.bin',status='new',access='stream',form='unformatted')
  write(u) values
  close(u)
  write(*,'(a)') 'SELECTED_BAND_READER_COMPLETE; no field, Z or gap solve'
contains
  function cross(a,b) result(c)
    real(dp),intent(in) :: a(3),b(3)
    real(dp) :: c(3)
    c=[a(2)*b(3)-a(3)*b(2),a(3)*b(1)-a(1)*b(3),a(1)*b(2)-a(2)*b(1)]
  end function
end program
