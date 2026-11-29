! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Link against the SHA-qualified unmodified SCTK kernel source.
program phonon_weight_native_check
  use kinds,only:dp
  use iso_fortran_env,only:int64
  use sctk_val,only:scdft_kernel,zero_kelvin
  use sctk_kernel_weight,only:Zweight,Kweight
  use phonon_weight_cache
  use,intrinsic :: ieee_arithmetic,only:ieee_is_finite
  implicit none
  type(weight_cache) :: cache
  real(dp),parameter :: betas(3)=[19613.355577892344_dp,39471.87810050834_dp,78943.75620101668_dp]
  real(dp),parameter :: scaled(10)=[0._dp,0.000999_dp,0.001_dp,0.001001_dp, &
    .1_dp,1._dp,39.999_dp,40._dp,40.001_dp,100._dp]
  real(dp) :: beta,x,y,w,z,k,zn,kn
  integer :: ib,ix,iy,iw,mode,iz,repeat,checks
  integer(int64) :: hits,misses
  checks=0
  do mode=1,2
  scdft_kernel=mode
  do iz=0,1
  zero_kelvin=iz==1
  do ib=1,3
  beta=betas(ib)
  do ix=1,size(scaled)
  do iy=1,size(scaled)
  do iw=2,size(scaled)
    x=scaled(ix)/beta;y=scaled(iy)/beta;w=scaled(iw)/beta
    zn=Zweight(beta,x,y,w);kn=Kweight(beta,x,y,w)
    if(.not.all(ieee_is_finite([zn,kn]))) error stop 'Nonfinite native fixture'
    do repeat=1,2
      call weight_pair(cache,beta,x,y,w,z,k)
      if(transfer(z,0_int64)/=transfer(zn,0_int64)) error stop 'Native Z bit mismatch'
      if(transfer(k,0_int64)/=transfer(kn,0_int64)) error stop 'Native K bit mismatch'
      checks=checks+1
    end do
  end do
  end do
  end do
  end do
  end do
  end do
  call cache%counts(hits,misses)
  if(hits/=10800.or.misses/=10800) error stop 'Cold warm counts'
  print *, 'NATIVE_CACHE_BITWISE_PASS',checks,hits,misses,cache_storage_bytes()
end program
