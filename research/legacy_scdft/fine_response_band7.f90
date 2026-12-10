! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Original100 energies, band7 fine weights; shared derivative fields stored once.
program fine_response_band7
  use kinds,only:dp
  use environment,only:environment_start,environment_end
  use mp_world,only:nproc
  use input_parameters,only:calculation,restart_mode
  use elph_tetra_mod,only:lshift_q
  use sctk_stdin,only:stdin_control,stdin_scdft
  use sctk_read_file,only:degenerated_band,read_a2Fsave,read_elph
  use sctk_ini_delta,only:energy_grid
  use sctk_current_moment_geometry,only:calc_d_xi_q
  use sctk_tetra,only:calc_dosk,interpol_indx
  use sctk_val,only:nx,nqbz,xi0,dx0,d_et,d2_et,q_fflo
  use klist,only:nks
  use start_k,only:nk1,nk2,nk3
  use disp,only:nq1,nq2,nq3
  use cell_base,only:bg,tpiba,omega
  implicit none
  interface
    subroutine read_file_new(needwf)
      logical,intent(inout)::needwf
    end subroutine
  end interface
  logical :: needwf=.false.
  integer :: u,ix,ik,g,j,iv(3),ki(8)
  real(dp) :: q,kv(3),wi(8),qv(3)
  real(dp),allocatable :: fine(:,:,:),dos(:,:,:),second(:,:,:),curvature(:,:,:)
  call environment_start('SCTK')
  if(nproc/=1) error stop 'Serial response slice required'
  call stdin_control()
  if(calculation/='scdft'.or.restart_mode/='from_scratch') error stop 'Fresh slice state required'
  call read_file_new(needwf)
  call degenerated_band();call read_a2Fsave()
  lshift_q=.true.
  call stdin_scdft();call read_elph();call energy_grid()
  if(nx/=100.or.nqbz/=512.or.any([nk1,nk2,nk3]/=32)) error stop 'Registered slice grids'
  call calc_d_xi_q()
  allocate(fine(nx,6:7,nks),dos(nx,512,2),second(nx,512,2),curvature(nx,512,2))
  call calc_dosk(fine)
  dos=0;second=0;curvature=0
  do ik=1,nks
    iv=[(ik-1)/32**2,modulo((ik-1)/32,32),modulo(ik-1,32)]
    do g=1,2
      kv=real(iv,dp)/32-real(g-1,dp)*.5_dp/real([nq1,nq2,nq3],dp)
      call interpol_indx([nq1,nq2,nq3],kv,ki,wi)
      do j=1,8
        dos(:,ki(j),g)=dos(:,ki(j),g)+fine(:,7,ik)*wi(j)
        second(:,ki(j),g)=second(:,ki(j),g)+fine(:,7,ik)*d_et(7,ik)**2*wi(j)
        curvature(:,ki(j),g)=curvature(:,ki(j),g)+fine(:,7,ik)*d2_et(7,ik)*wi(j)
      end do
    end do
  end do
  qv=matmul(bg,q_fflo)*tpiba;q=sqrt(sum(qv*qv))
  open(newunit=u,file='fine-band7.bin',status='new',access='stream',form='unformatted')
  do ix=1,nx
    write(u) fine(ix,7,:)
  end do
  close(u)
  open(newunit=u,file='derivatives.bin',status='new',access='stream',form='unformatted')
  write(u) d_et(7,:),d2_et(7,:)
  close(u)
  open(newunit=u,file='projection.bin',status='new',access='stream',form='unformatted')
  write(u) dos,second,curvature
  close(u)
  open(newunit=u,file='fine-band7.meta',status='new')
  write(u,'(a)') 'fine-response-band7-v1; original100 energies; original32 nodes; no gap result'
  write(u,*) nx,nks,512,2,7
  write(u,'(2es26.17e3)') q,omega
  do ix=1,nx
    write(u,'(2es26.17e3)') xi0(ix),dx0(ix)
  end do
  close(u)
  print '(a)', 'FINE_RESPONSE_BAND7_COMPLETE; weights only'
  call environment_end('SCTK')
end program
