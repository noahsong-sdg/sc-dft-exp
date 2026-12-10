! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
program offgrid_field_rows_driver
  use kinds
  use selected_field_row
  implicit none
  integer,parameter :: n=67940
  real(dp) :: x(n),d(n),gap(n),vc(20,26,512),gg(3,6:7,512),omega(3,512)
  real(dp) :: target,beta,z,image,mapped,energy,chi(n)
  integer :: cells(n),bands(n),tr,point,u,out,j,ios
  character :: extra
  open(newunit=u,file='partners.bin',status='old',access='stream',form='unformatted')
  read(u) x,d,gap,cells,bands
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing partners'
  close(u)
  open(newunit=u,file='rows.in',status='old')
  read(u,*) beta;read(u,*) target
  if(beta/=19613.355577892344_dp) error stop 'Registered target context'
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'Trailing row controls'
  close(u)
  call initialize_native_field_weights()
  do j=1,n
    energy=sqrt(x(j)**2+gap(j)**2)
    if(energy==0._dp) then
      chi(j)=beta*d(j)*gap(j)/4
    else
      chi(j)=.5_dp*d(j)*gap(j)*tanh(.5_dp*beta*energy)/energy
    end if
  end do
  open(newunit=u,file='occupation.bin',status='new',access='stream',form='unformatted')
  write(u) chi
  close(u)
  open(newunit=u,file='expanded.bin',status='old',access='stream',form='unformatted')
  open(newunit=out,file='rows.txt',status='new')
  do tr=1,2
  do point=1,8
    read(u) vc,gg,omega
    call evaluate_row(beta,target,x,d,gap,cells,bands,vc,gg,omega,0._dp,z,image,mapped)
    write(out,'(2i8,3es26.17e3)') tr,point,z,image,mapped
    flush(out)
  end do
  end do
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing expansion payload'
  close(u);close(out)
  print '(a)', 'OFFGRID_FIELD_ROWS_COMPLETE; fixed coarse partners'
end program
