! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Same owning native moment path, one independent energy row retained.
program fine_response_slice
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
  integer :: u,ix,ik,g,j,iv(3),ki(8),selected
  real(dp) :: target,step,q,kv(3),wi(8),qv(3)
  real(dp),allocatable :: fine(:,:,:),dos(:,:),second(:,:),curvature(:,:)
  open(newunit=u,file='slice.in',status='old')
  read(u,*) target
  close(u)
  call environment_start('SCTK')
  if(nproc/=1) error stop 'Serial response slice required'
  call stdin_control()
  if(calculation/='scdft'.or.restart_mode/='from_scratch') error stop 'Fresh slice state required'
  call read_file_new(needwf)
  call degenerated_band();call read_a2Fsave()
  lshift_q=.true.
  call stdin_scdft();call read_elph();call energy_grid()
  if(nx/=100.or.nqbz/=512.or.any([nk1,nk2,nk3]/=32)) error stop 'Registered slice grids'
  selected=0
  do ix=1,nx
    if(xi0(ix)==target) selected=ix
  end do
  if(selected==0) error stop 'Exact native energy row required'
  step=dx0(selected)
  call calc_d_xi_q()
  ! calc_dosk is independent in ix: retain one existing energy, not a new grid.
  nx=1;xi0(1)=target
  allocate(fine(1,6:7,nks),dos(512,2),second(512,2),curvature(512,2))
  call calc_dosk(fine)
  dos=0;second=0;curvature=0
  do ik=1,nks
    iv=[(ik-1)/32**2,modulo((ik-1)/32,32),modulo(ik-1,32)]
    do g=1,2
      kv=real(iv,dp)/32-real(g-1,dp)*.5_dp/real([nq1,nq2,nq3],dp)
      call interpol_indx([nq1,nq2,nq3],kv,ki,wi)
      do j=1,8
        dos(ki(j),g)=dos(ki(j),g)+fine(1,7,ik)*wi(j)
        second(ki(j),g)=second(ki(j),g)+fine(1,7,ik)*d_et(7,ik)**2*wi(j)
        curvature(ki(j),g)=curvature(ki(j),g)+fine(1,7,ik)*d2_et(7,ik)*wi(j)
      end do
    end do
  end do
  qv=matmul(bg,q_fflo)*tpiba;q=sqrt(sum(qv*qv))
  open(newunit=u,file='fine-slice.bin',status='new',access='stream',form='unformatted')
  write(u) fine(1,7,:),d_et(7,:),d2_et(7,:)
  close(u)
  open(newunit=u,file='projection.bin',status='new',access='stream',form='unformatted')
  write(u) dos,second,curvature
  close(u)
  open(newunit=u,file='fine-slice.meta',status='new')
  write(u,'(a)') 'fine-response-slice-v1; original32 nodes; band7; no gap or response result'
  write(u,*) 32,8,7,nks,selected
  write(u,'(4es26.17e3)') target,step,q,omega
  close(u)
  print '(a)', 'FINE_RESPONSE_SLICE_COMPLETE; weights only'
  call environment_end('SCTK')
end program
