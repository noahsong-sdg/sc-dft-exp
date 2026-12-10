! Two registered nonlinear warm starts; FULL native residual still required.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
program temperature_candidate_driver
  use kinds,only:dp
  use constants,only:RYTOEV,K_BOLTZMANN_RY
  use reduced_nonlinear_core,only:solve_reduced,occupation_ratio
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
  character(1024)::basis,geometry,oldgap,line
  character(64)::context,saved_context
  integer::unit,ios,n,rank,counts(7),config(6),actual,bytes,i,j,iterations(2),info
  real(dp)::beta,oldbeta,savedbeta,scalars(7),averages(2),minimum,scale,orth,spread
  real(dp),parameter::amplitudes(2)=[1._dp,2._dp]
  real(dp)::errors(2),means(2,2),minima(2)
  real(dp),allocatable::q(:,:),u(:,:),x(:),dk(:),discard(:),seed(:),value(:),derivative(:), &
    coefficients(:,:),starts(:,:),gaps(:,:),gram(:,:)
  open(newunit=unit,file='temperature-candidate-control.in',status='old')
  read(unit,'(a)')line
  if(line/='temperature-2K-nonlinear-warm-start-v1')error stop 'Stale candidate control'
  read(unit,'(a)')basis
  read(unit,'(a)')geometry
  read(unit,'(a)')oldgap
  read(unit,'(a)')line
  if(len_trim(line)/=64.or.verify(trim(line),'0123456789abcdef')/=0)error stop 'Invalid candidate context'
  context=line
  read(unit,*)beta,oldbeta
  read(unit,'(a)',iostat=ios)line
  close(unit)
  if(ios>=0.or.beta/=1._dp/(2._dp*K_BOLTZMANN_RY).or.oldbeta/=1._dp/(8.05_dp*K_BOLTZMANN_RY)) &
    error stop 'Invalid candidate temperatures/trailer'
  open(newunit=unit,file=trim(basis)//'/basis.meta',status='old')
  read(unit,'(a)')line
  if(line/='tc-basis-v1')error stop 'Stale candidate basis schema'
  read(unit,*)n,rank
  read(unit,*)savedbeta
  read(unit,'(a)')saved_context
  read(unit,*)config
  read(unit,'(a)',iostat=ios)line
  close(unit)
  if(ios>=0.or.n<2.or.mod(n,2)/=0.or.rank<1.or.rank>64.or.savedbeta/=beta.or.saved_context/=context) &
    error stop 'Stale candidate basis'
  allocate(q(n,rank),u(n,rank),x(n),dk(n),discard(n),seed(n),value(n),derivative(n), &
    coefficients(rank,2),starts(rank,2),gaps(n,2),gram(rank,rank))
  inquire(iolength=bytes)q,u
  inquire(file=trim(basis)//'/basis.bin',size=actual)
  if(actual/=bytes)error stop 'Candidate basis size'
  open(newunit=unit,file=trim(basis)//'/basis.bin',status='old',access='stream',form='unformatted')
  read(unit)q,u
  close(unit)
  if(.not.all(ieee_is_finite(q)).or..not.all(ieee_is_finite(u)))error stop 'Nonfinite candidate basis'
  call dgemm('T','N',rank,rank,n,1._dp,q,n,q,n,0._dp,gram,rank)
  do i=1,rank
    gram(i,i)=gram(i,i)-1
  end do
  orth=maxval(abs(gram))
  if(orth>1.e-10_dp)error stop 'Candidate Q not orthonormal'
  open(newunit=unit,file=trim(geometry)//'/native-init.meta',status='old')
  read(unit,'(a)')line
  if(line/='native-init-v1; arrays are native binary64/int32, Fortran order')error stop 'Candidate geometry schema'
  read(unit,*)counts
  read(unit,*)scalars
  read(unit,'(a)')line
  if(trim(adjustl(line))/='T')error stop 'Candidate initialization convention'
  read(unit,'(a)',iostat=ios)line
  close(unit)
  if(ios>=0.or.minval(counts)<1.or.n/=2*counts(3).or.counts(3)/=maxval(counts(:2)).or. &
     config(1)/=counts(4).or.any(config(5:6)/=counts(:2)).or..not.all(ieee_is_finite(scalars))) &
    error stop 'Candidate geometry dimensions'
  if(scalars(2)<=0)error stop 'Candidate Fermi window'
  inquire(file=trim(geometry)//'/native-init.bin',size=actual)
  if(actual/=16*counts(4)+96*counts(3))error stop 'Candidate geometry size'
  open(newunit=unit,file=trim(geometry)//'/native-init.bin',status='old',access='stream',form='unformatted')
  read(unit,pos=16*counts(4)+1)x,discard,dk
  close(unit)
  inquire(iolength=bytes)seed
  inquire(file=trim(oldgap),size=actual)
  if(actual/=bytes)error stop 'Old gap size'
  open(newunit=unit,file=trim(oldgap),status='old',access='stream',form='unformatted')
  read(unit)seed
  close(unit)
  if(.not.all(ieee_is_finite(seed)).or..not.all(ieee_is_finite(x)).or..not.all(ieee_is_finite(dk))) &
    error stop 'Nonfinite warm-start data'
  do j=1,2
    i=(j-1)*counts(3)
    if(any(q(i+counts(j)+1:j*counts(3),:)/=0).or.any(u(i+counts(j)+1:j*counts(3),:)/=0).or. &
       any(seed(i+counts(j)+1:j*counts(3))/=0).or.any(dk(i+counts(j)+1:j*counts(3))/=0).or. &
       any(x(i+counts(j)+1:j*counts(3))/=0)) &
      error stop 'Candidate padding'
  end do
  call fermi(seed,averages,minimum)
  if(averages(1)*averages(2)<=0)error stop 'Old gap conventional averages'
  if(averages(1)<0)seed=-seed
  call fermi(seed,averages,minimum)
  if(minimum<=0)error stop 'Old gap not definite on Fermi support'
  scale=abs(sum(averages))/2
  do j=1,2
    value=seed*(amplitudes(j)/(1000*RYTOEV*scale))
    call occupation_ratio(x,value,beta,discard,derivative)
    call dgemv('T',n,rank,1._dp,q,n,discard,1,0._dp,starts(:,j),1)
    coefficients(:,j)=starts(:,j)
    call solve_reduced(q,u,x,beta,coefficients(:,j),gaps(:,j),iterations(j),errors(j),info)
    if(info/=0)error stop 'Warm-start reduced solve failed'
    if(.not.all(ieee_is_finite(gaps(:,j))).or..not.all(ieee_is_finite(coefficients(:,j)))) &
      error stop 'Nonfinite candidate result'
    call fermi(gaps(:,j),means(:,j),minima(j))
    means(:,j)=means(:,j)*1000*RYTOEV;minima(j)=minima(j)*1000*RYTOEV
    if(minval(means(:,j))<=.001_dp.or.minima(j)<=0)error stop 'Warm start reached zero/nonconventional candidate'
  end do
  spread=maxval(abs(gaps(:,1)-gaps(:,2)))/maxval(abs(gaps))
  if(.not.ieee_is_finite(spread).or.spread>1.e-8_dp)error stop 'Warm starts disagree'
  open(newunit=unit,file='temperature-candidate.meta',status='new')
  write(unit,'(a)')'temperature-2K-nonlinear-candidate-v1; FULL native residual required'
  write(unit,*)counts(:4),rank,2
  write(unit,'(4es26.17e3)')beta,oldbeta,RYTOEV,scalars(2)
  write(unit,'(a)')context
  do j=1,2
    write(unit,'(es26.17e3,i6,4es26.17e3)')amplitudes(j),iterations(j),errors(j),means(:,j),minima(j)
  end do
  write(unit,'(2es26.17e3)')spread,orth
  close(unit)
  open(newunit=unit,file='temperature-candidate.bin',status='new',access='stream',form='unformatted')
  write(unit)coefficients,gaps
  close(unit)
  open(newunit=unit,file='start-coefficients.bin',status='new',access='stream',form='unformatted')
  write(unit)starts
  close(unit)
  write(*,'(a)')'TEMPERATURE_2K_NONLINEAR_CANDIDATE_PASS'
contains
  subroutine fermi(vector,average,minimum)
    real(dp),intent(in)::vector(:)
    real(dp),intent(out)::average(2),minimum
    real(dp)::denominator
    integer::side,offset,k
    minimum=huge(1._dp)
    do side=1,2
      offset=(side-1)*counts(3);denominator=0;average(side)=0
      do k=1,counts(side)
        i=offset+k
        if(abs(x(i))>=scalars(2))cycle
        denominator=denominator+dk(i);average(side)=average(side)+dk(i)*vector(i)
        if(dk(i)>0)minimum=min(minimum,vector(i))
      end do
      if(denominator<=0)error stop 'Candidate Fermi normalization'
      average(side)=average(side)/denominator
    end do
  end subroutine
end program
