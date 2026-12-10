! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Coarse-node equality of native linear interaction-expansion coefficients.
program coarse_interpolation_control
  use kinds
  use symm_base
  use cell_base
  use disp
  use sctk_val
  use native_interpolation
  use iso_fortran_env, only: int64
  implicit none
  integer :: u,ios,target,iq,ii,jk,ik,ijk(3),nindmax,j
  integer,allocatable :: counts(:,:),indices(:,:,:,:),nind(:,:),ind(:,:,:,:)
  integer,allocatable :: nqsym(:),iks(:,:,:),base(:,:,:),actual(:,:,:)
  integer(int64) :: bn,an,error,maxerror,totalbase,totalactual,minb,maxb,mina,maxa
  real(dp),allocatable :: weights(:,:)
  real(dp) :: kv(3)
  character(80) :: tag,extra
  open(newunit=u,file='geometry.in',status='old')
  read(u,'(a)') tag
  if(trim(tag)/='coarse-interpolation-control-v1') error stop 'schema'
  read(u,*) nq1,nqs,nsym,time_reversal
  if(nq1/=8.or.nqs/=26.or.nsym/=48) error stop 'registered material dimensions'
  nq2=nq1;nq3=nq1;nqbz=nq1**3
  allocate(s(3,3,nsym),x_q(3,nqs))
  read(u,*) at
  read(u,*) s
  read(u,*) x_q
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'trailing control'
  close(u)
  allocate(counts(nqs,1),indices(2,nsym*2,nqs,1),nind(nqbz,nqbz), &
    nqsym(nqs),base(nqbz,nqs,nqbz),actual(nqbz,nqs,nqbz))
  call k_kplusq_sym_f(nindmax,nind,ind)
  open(newunit=u,file='coarse-interpolation.txt',status='new')
  write(u,'(a)') 'coarse-interpolation-coefficients-v1; exact normalized integer coefficients'
  do target=1,nqbz
    base=0;actual=0
    call k_kplusq_sym(target,target,counts,indices)
    do iq=1,nqs
      do ii=1,counts(iq,1)
        jk=indices(1,ii,iq,1);ik=indices(2,ii,iq,1)
        base(ik,iq,jk)=base(ik,iq,jk)+1
      end do
    end do
    ijk=[(target-1)/nq1**2,modulo((target-1)/nq1,nq1),modulo(target-1,nq1)]
    kv=real(ijk,dp)/real(nq1,dp)
    call interpol_g_v(kv,nind,nindmax,ind,nqsym,iks,weights)
    do iq=1,nqs
      do ii=1,nqsym(iq)
        ! Exactly dyadic coarse-node coordinates make every weight zero or one.
        if(weights(ii,iq)==0.0_dp) cycle
        if(weights(ii,iq)/=1.0_dp) error stop 'noninteger coarse-node weight'
        jk=iks(1,ii,iq);ik=iks(2,ii,iq)
        actual(ik,iq,jk)=actual(ik,iq,jk)+1
      end do
    end do
    maxerror=0;totalbase=0;totalactual=0
    minb=huge(minb);maxb=0;mina=huge(mina);maxa=0
    do jk=1,nqbz
      bn=sum(int(base(:,:,jk),int64));an=sum(int(actual(:,:,jk),int64))
      if(bn<=0.or.an<=0) error stop 'uncovered normalized interaction'
      error=maxval(abs(int(actual(:,:,jk),int64)*bn-int(base(:,:,jk),int64)*an))
      maxerror=max(maxerror,error)
      totalbase=totalbase+bn;totalactual=totalactual+an
      minb=min(minb,bn);maxb=max(maxb,bn);mina=min(mina,an);maxa=max(maxa,an)
    end do
    write(u,'(9i20)') target,totalbase,totalactual,maxerror,minb,maxb,mina,maxa,count(base/=0)
    flush(u)
    if(maxerror/=0) error stop 'normalized interaction coefficients differ'
    deallocate(iks,weights)
  end do
  close(u)
  print '(a)', 'COARSE_INTERPOLATION_COMPLETE; no interaction payload or gap solve'
end program
