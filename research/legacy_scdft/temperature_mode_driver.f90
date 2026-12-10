! Fresh2K normalization/Ritz from complete ordered images; no new kernel apply.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
program temperature_mode_driver
  use kinds,only:dp
  use constants,only:K_BOLTZMANN_RY
  use environment,only:environment_start,environment_end
  use mp_world,only:nproc
  use input_parameters,only:calculation,restart_mode
  use elph_tetra_mod,only:lshift_q
  use sctk_stdin,only:stdin_control,stdin_scdft
  use sctk_read_file,only:degenerated_band,read_a2Fsave,read_elph
  use sctk_ini_delta,only:energy_grid,ini_delta
  use saved_coulomb,only:read_saved_coulomb,check_saved_coefficients
  use native_state_io,only:verify_initialized_state,read_full_Z
  use sctk_val,only:ngap,ngapmax,nx,nmf,ne,beta,zero_kelvin,initial_delta,Z
  use temperature_trial_q,only:read_trial_Q,check_digest
  use linear_image_checkpoint,only:read_linear_image_checkpoint
  use tc_subspace,only:ritz_checkpoint
  implicit none
  interface
    subroutine read_file_new(needwf)
      logical,intent(inout)::needwf
    end subroutine
  end interface
  character(1024)::geometry,completed,trials,checkpoint,line
  character(64)::context
  integer::unit,ios,v
  real(dp),allocatable::full(:,:),vectors(:,:,:),images(:,:,:)
  real(dp)::orth
  logical::needwf=.false.
  open(newunit=unit,file='temperature-mode-control.in',status='old')
  read(unit,'(a)')line
  if(line/='temperature-2K-complete-image-Ritz-v1')error stop 'Stale fresh mode control'
  read(unit,'(a)')geometry
  read(unit,'(a)')completed
  read(unit,'(a)')trials
  read(unit,'(a)')checkpoint
  read(unit,'(a)')line
  call check_digest(line);context=line
  read(unit,'(a)',iostat=ios)line
  close(unit)
  if(ios>=0.or.min(len_trim(geometry),len_trim(completed),len_trim(trials),len_trim(checkpoint))==0) &
    error stop 'Invalid fresh mode roots/trailer'
  call environment_start('SCTK')
  if(nproc/=1)error stop 'Serial fresh mode required'
  call stdin_control()
  if(calculation/='scdft'.or.restart_mode/='from_scratch')error stop 'Fresh SCDFT required'
  call read_file_new(needwf);call degenerated_band();call read_a2Fsave()
  lshift_q=.true.;call stdin_scdft()
  if(nx/=100.or.nmf/=10.or.ne/=50.or.initial_delta/='constant'.or..not.zero_kelvin) &
    error stop 'Registered initialization changed'
  call read_elph();call read_saved_coulomb();call check_saved_coefficients()
  call energy_grid();call ini_delta(.true.)
  call verify_initialized_state(trim(geometry))
  if(any(ngap/=[66867,67940]))error stop 'Registered mode state counts'
  beta=1._dp/(2._dp*K_BOLTZMANN_RY);zero_kelvin=.false.
  allocate(full(ngapmax,2),vectors(ngapmax,2,51),images(ngapmax,2,51))
  call read_full_Z(trim(completed),1,full);Z=full
  call read_trial_Q(trim(trials),[ngap,ngapmax],1._dp/(8.05_dp*K_BOLTZMANN_RY),vectors,orth)
  call read_linear_image_checkpoint(trim(checkpoint),context,[ngap,ngapmax,51],beta,ngap(1),images)
  do v=1,51
    images(:,:,v)=-images(:,:,v)/(1._dp+Z)
  end do
  call ritz_checkpoint(vectors,images,51,'-','.',context)
  write(*,'(a)')'TEMPERATURE_2K_FRESH_RITZ_COMPUTATION_PASS'
  call environment_end('SCTK')
end program
