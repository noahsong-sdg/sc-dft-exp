! Strict2K candidate handoff and nonlinear occupations; no equilibrium certificate.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_residual_candidate
  use kinds,only:dp
  use constants,only:K_BOLTZMANN_RY,RYTOEV
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::read_candidate,nonlinear_weights
contains
  subroutine read_candidate(root,context,counts,beta,emin,x,dk,gap)
    character(*),intent(in)::root,context
    integer,intent(in)::counts(4)
    real(dp),intent(in)::beta,emin,x(:,:),dk(:,:)
    real(dp),intent(out)::gap(:,:)
    character(1024)::line
    integer::unit,ios,dimensions(6),rank,bytes,actual,j,g,i
    real(dp)::scalars(4),rows(6,2),diagnostics(2),spread,denominator,mean,minimum
    real(dp),allocatable::coefficients(:,:),gaps(:,:,:)
    if(len_trim(context)/=64.or.verify(trim(context),'0123456789abcdef')/=0)error stop 'Residual context'
    if(minval(counts)<1.or.counts(3)/=maxval(counts(:2)))error stop 'Residual dimensions'
    if(any(shape(x)/=[counts(3),2]).or.any(shape(dk)/=shape(x)).or.any(shape(gap)/=shape(x))) &
      error stop 'Residual state shape'
    if(beta/=1._dp/(2._dp*K_BOLTZMANN_RY).or..not.ieee_is_finite(emin).or.emin<=0) &
      error stop 'Residual requires2K and positive Fermi window'
    if(.not.all(ieee_is_finite(x)).or..not.all(ieee_is_finite(dk)))error stop 'Nonfinite residual state'
    open(newunit=unit,file=trim(root)//'/temperature-candidate.meta',status='old')
    read(unit,'(a)')line
    if(line/='temperature-2K-nonlinear-candidate-v1; FULL native residual required')error stop 'Residual candidate schema'
    read(unit,*)dimensions
    rank=dimensions(5)
    if(any(dimensions(:4)/=counts).or.dimensions(6)/=2.or.rank<1.or.rank>64)error stop 'Residual candidate dimensions'
    read(unit,*)scalars
    if(any(scalars/=[beta,1._dp/(8.05_dp*K_BOLTZMANN_RY),RYTOEV,emin]))error stop 'Stale residual candidate temperature'
    read(unit,'(a)')line
    if(line/=context)error stop 'Stale residual candidate context'
    do j=1,2
      read(unit,*)rows(:,j)
      if(.not.all(ieee_is_finite(rows(:,j))))error stop 'Nonfinite candidate summary'
      if(rows(1,j)/=real(j,dp).or.rows(2,j)<1.or.rows(2,j)>40.or.rows(2,j)/=int(rows(2,j)).or. &
        rows(3,j)<0.or.rows(3,j)>1.e-13_dp.or.minval(rows(4:5,j))<=.001_dp.or.rows(6,j)<=0) &
        error stop 'Unaccepted candidate summary'
    end do
    read(unit,*)diagnostics
    read(unit,'(a)',iostat=ios)line
    close(unit)
    if(ios>=0.or..not.all(ieee_is_finite(diagnostics)).or.minval(diagnostics)<0.or. &
       diagnostics(1)>1.e-8_dp.or.diagnostics(2)>1.e-10_dp)error stop 'Residual candidate trailer/diagnostics'
    allocate(coefficients(rank,2),gaps(counts(3),2,2))
    inquire(iolength=bytes)coefficients,gaps
    inquire(file=trim(root)//'/temperature-candidate.bin',size=actual)
    if(actual/=bytes)error stop 'Residual candidate binary size'
    open(newunit=unit,file=trim(root)//'/temperature-candidate.bin',status='old',access='stream',form='unformatted')
    read(unit)coefficients,gaps
    close(unit)
    if(.not.all(ieee_is_finite(coefficients)).or..not.all(ieee_is_finite(gaps)))error stop 'Nonfinite residual candidate'
    do g=1,2
      if(any(gaps(counts(g)+1:,g,:)/=0).or.any(x(counts(g)+1:,g)/=0).or.any(dk(counts(g)+1:,g)/=0)) &
        error stop 'Residual candidate padding'
    end do
    do j=1,2
      minimum=huge(1._dp)
      do g=1,2
        denominator=0;mean=0
        do i=1,counts(g)
          if(abs(x(i,g))>=emin)cycle
          denominator=denominator+dk(i,g);mean=mean+dk(i,g)*gaps(i,g,j)
          if(dk(i,g)>0)minimum=min(minimum,gaps(i,g,j))
        end do
        if(denominator<=0)error stop 'Residual Fermi normalization'
        mean=mean/denominator*1000*RYTOEV
        if(mean<=.001_dp.or.abs(mean-rows(3+g,j))>1.e-10_dp)error stop 'Residual candidate Fermi mean'
      end do
      minimum=minimum*1000*RYTOEV
      if(minimum<=0.or.abs(minimum-rows(6,j))>1.e-10_dp)error stop 'Residual candidate Fermi support'
    end do
    spread=maxval(abs(gaps(:,:,1)-gaps(:,:,2)))/maxval(abs(gaps))
    if(.not.ieee_is_finite(spread).or.spread>1.e-8_dp.or.abs(spread-diagnostics(1))>1.e-12_dp) &
      error stop 'Residual candidate starts disagree'
    gap=gaps(:,:,1)
  end subroutine

  subroutine nonlinear_weights(x,gap,dk,beta,counts,chi)
    real(dp),intent(in)::x(:,:),gap(:,:),dk(:,:),beta
    integer,intent(in)::counts(2)
    real(dp),intent(out)::chi(:,:)
    real(dp)::energy
    integer::g,i
    if(any(shape(gap)/=shape(x)).or.any(shape(dk)/=shape(x)).or.any(shape(chi)/=shape(x)).or. &
       size(x,2)/=2.or.minval(counts)<1.or.maxval(counts)>size(x,1))error stop 'Nonlinear occupation shape'
    if(.not.ieee_is_finite(beta).or.beta<=0.or..not.all(ieee_is_finite(x)).or. &
       .not.all(ieee_is_finite(gap)).or..not.all(ieee_is_finite(dk)))error stop 'Nonfinite nonlinear occupation input'
    chi=0
    do g=1,2
      if(any(x(counts(g)+1:,g)/=0).or.any(gap(counts(g)+1:,g)/=0).or.any(dk(counts(g)+1:,g)/=0)) &
        error stop 'Nonlinear occupation padding'
      do i=1,counts(g)
        energy=hypot(x(i,g),gap(i,g))
        if(energy/=0)chi(i,g)=dk(i,g)/2*(gap(i,g)/energy)*tanh(beta*energy/2)
      end do
    end do
    if(.not.all(ieee_is_finite(chi)))error stop 'Nonfinite nonlinear occupation'
  end subroutine
end module
