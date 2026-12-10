! Explicit2K full nonlinear residual action, not a conditioning/response proof.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
program temperature_completion_driver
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
  use sctk_val,only:ngap,ngapmax,nx,nmf,ne,beta,zero_kelvin,initial_delta,Z,xi,dk,delta,emin,dxq,xic
  use temperature_residual_candidate,only:read_candidate,nonlinear_weights
  use temperature_residual_apply,only:apply_rows
  use temperature_completion_controls,only:qualify_completion
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
  interface
    subroutine read_file_new(needwf)
      logical,intent(inout)::needwf
    end subroutine
  end interface
  character(1024)::geometry,completed,candidate,line,previous
  character(64)::candidate_context,context
  character(16)::phase
  integer::unit,ios,done
  real(dp),allocatable::full(:,:),chi(:,:)
  logical::needwf=.false.
  open(newunit=unit,file='temperature-completion-control.in',status='old')
  read(unit,'(a)')line
  if(line/='temperature-2K-prefix-completion-v1')error stop 'Stale full residual control'
  read(unit,'(a)')geometry
  read(unit,'(a)')completed
  read(unit,'(a)')candidate
  read(unit,'(a)')line
  call digest_line(line);candidate_context=line
  read(unit,'(a)')line
  call digest_line(line);context=line
  read(unit,'(a)')line
  if(line/='completion')error stop 'Completion phase'
  phase=line
  read(unit,'(a)')previous
  read(unit,*)done
  if(done<64.or.mod(done,64)/=0.or.len_trim(previous)==0)error stop 'Completion predecessor'
  read(unit,'(a)',iostat=ios)line
  close(unit)
  if(ios>=0.or.min(len_trim(geometry),len_trim(completed),len_trim(candidate))==0)error stop 'Residual roots/trailer'
  call environment_start('SCTK')
  if(nproc/=1)error stop 'Serial residual required'
  call stdin_control()
  if(calculation/='scdft'.or.restart_mode/='from_scratch')error stop 'Fresh SCDFT required'
  call read_file_new(needwf);call degenerated_band();call read_a2Fsave()
  lshift_q=.true.;call stdin_scdft()
  if(nx/=100.or.nmf/=10.or.ne/=50.or.initial_delta/='constant'.or..not.zero_kelvin.or.xic>=0) &
    error stop 'Registered Q0 initialization changed'
  call read_elph();call read_saved_coulomb();call check_saved_coefficients()
  call energy_grid();call ini_delta(.true.)
  call verify_initialized_state(trim(geometry))
  if(any(dxq/=0))error stop 'Registered Q0 displacement changed'
  if(any(ngap/=[66867,67940]))error stop 'Registered residual state counts'
  beta=1._dp/(2._dp*K_BOLTZMANN_RY);zero_kelvin=.false.
  allocate(full(ngapmax,2),chi(ngapmax,2))
  call read_full_Z(trim(completed),1,full);Z=full
  if(.not.all(ieee_is_finite(Z)).or.any(1+Z<=0))error stop 'Invalid2K residual Z'
  call read_candidate(trim(candidate),candidate_context,[ngap,ngapmax,nx],beta,emin,xi,dk,delta)
  call nonlinear_weights(xi,delta,dk,beta,ngap,chi)
  open(newunit=unit,file='nonlinear-weights.bin',status='new',access='stream',form='unformatted')
  write(unit)chi
  close(unit)
  call apply_rows('full',context,done+1,ngap(1),trim(previous),chi)
  call qualify_completion('full',context,done,chi)
  write(*,'(a)')'TEMPERATURE_2K_COMPLETION_ACTION_PASS'
  call environment_end('SCTK')
contains
  subroutine digest_line(value)
    character(*),intent(in)::value
    if(len_trim(value)/=64.or.verify(trim(value),'0123456789abcdef')/=0)error stop 'Invalid residual digest'
  end subroutine
end program
