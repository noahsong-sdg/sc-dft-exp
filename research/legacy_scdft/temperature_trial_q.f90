! Q-only cross-temperature trials; never load old operator images.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_trial_q
  use kinds,only:dp
  use iso_fortran_env,only:int64
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
contains
  subroutine read_pilot_control(path,geometry,completed,trials,context)
    character(*),intent(in)::path
    character(*),intent(out)::geometry,completed,trials,context
    character(1024)::line
    integer::unit,ios
    open(newunit=unit,file=path,status='old')
    read(unit,'(a)')line
    if(line/='temperature-2K-trial-image-pilot-v1')error stop 'Stale trial image control'
    read(unit,'(a)')geometry
    read(unit,'(a)')completed
    read(unit,'(a)')trials
    read(unit,'(a)')line
    call check_digest(line)
    if(len(context)/=64)error stop 'Trial context destination length'
    context=line
    read(unit,'(a)',iostat=ios)line
    close(unit)
    if(ios>=0.or.min(len_trim(geometry),len_trim(completed),len_trim(trials))==0) &
      error stop 'Invalid trial image control roots/trailer'
  end subroutine

  subroutine check_digest(line)
    character(*),intent(in)::line
    if(len_trim(line)/=64.or.verify(trim(line),'0123456789abcdef')/=0)error stop 'Invalid trial identity'
  end subroutine

  subroutine read_trial_Q(directory,counts,source_beta,vectors,orth)
    character(*),intent(in)::directory
    integer,intent(in)::counts(3)
    real(dp),intent(in)::source_beta
    real(dp),intent(out)::vectors(:,:,:),orth
    character(1024)::line
    integer::unit,ios,saved(4),side,i,j
    integer(int64)::bytes
    real(dp)::beta,norm
    open(newunit=unit,file=trim(directory)//'/trial-Q.meta',status='old')
    read(unit,'(a)')line
    if(line/='cross-temperature-trial-Q-v1')error stop 'Stale Q-only schema'
    read(unit,*)saved
    read(unit,*)beta
    do i=1,3
      read(unit,'(a)')line
      call check_digest(line)
    end do
    read(unit,'(a)',iostat=ios)line
    close(unit)
    if(ios>=0.or.any(saved/=[counts,51]).or.any(shape(vectors)/=[counts(3),2,51])) &
      error stop 'Q-only dimensions/trailer mismatch'
    if(transfer(beta,0_int64)/=transfer(source_beta,0_int64))error stop 'Q-only source temperature mismatch'
    inquire(file=trim(directory)//'/trial-Q.bin',size=bytes)
    if(bytes/=8_int64*size(vectors,kind=int64))error stop 'Q-only payload shape; old images forbidden'
    open(newunit=unit,file=trim(directory)//'/trial-Q.bin',status='old',access='stream',form='unformatted')
    read(unit)vectors
    close(unit)
    if(.not.all(ieee_is_finite(vectors)))error stop 'Nonfinite trial vectors'
    do side=1,2
      if(any(vectors(counts(side)+1:,side,:)/=0))error stop 'Nonzero trial padding'
    end do
    orth=0
    do j=1,51
      do i=1,51
        norm=sum(vectors(:,:,i)*vectors(:,:,j))
        if(i==j)norm=norm-1
        orth=max(orth,abs(norm))
      end do
    end do
    if(orth>1.e-10_dp)error stop 'Trial Q orthogonality failed'
  end subroutine
end module
