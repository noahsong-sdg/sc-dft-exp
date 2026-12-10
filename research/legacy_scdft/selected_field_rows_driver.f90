! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
program selected_field_rows_driver
  use kinds
  use selected_field_row
  implicit none
  integer,parameter :: n=67940
  real(dp) :: x(n),d(n),gap(n),vc(20,26,512),gg(3,6:7,512),omega(3,512)
  real(dp) :: targets(4),beta,z,image,mapped,energy,chi(n)
  integer :: cells(n),bands(n),target_cells(4),row,tr,point,arm,u,out,j,ios
  character :: extra
  open(newunit=u,file='partners.bin',status='old',access='stream',form='unformatted')
  read(u) x,d,gap,cells,bands
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing partners'
  close(u)
  open(newunit=u,file='rows.in',status='old')
  read(u,*) beta;read(u,*) targets;read(u,*) target_cells
  if(beta/=19613.355577892344_dp.or.any(target_cells/=[1,1,1,512])) error stop 'Registered target context'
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
  do point=1,2
  do arm=1,2
    read(u) vc,gg,omega
    do row=1,4
      if((point==1.and.target_cells(row)/=1).or.(point==2.and.target_cells(row)/=512)) cycle
      call evaluate_row(beta,targets(row),x,d,gap,cells,bands,vc,gg,omega,0._dp,z,image,mapped)
      write(out,'(3i8,3es26.17e3)') tr,arm,row,z,image,mapped
      flush(out)
    end do
  end do
  end do
  end do
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing expansion payload'
  close(u);close(out)
  print '(a)', 'SELECTED_FIELD_ROWS_COMPLETE; reproduction only'
end program
