! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Serial exact-value memoization; no shared instance across threads.
module phonon_weight_cache
  use kinds, only: dp
  use iso_fortran_env, only: int64
  use sctk_val, only: scdft_kernel,zero_kelvin
  use sctk_kernel_weight, only: Zweight,Kweight
  use,intrinsic :: ieee_arithmetic, only: ieee_is_finite
  implicit none
  private
  integer,parameter :: slots=65536
  public :: weight_cache,weight_pair,clear_weights,cache_storage_bytes
  type weight_cache
    private
    integer(int64),allocatable :: keys(:,:)
    real(dp),allocatable :: values(:,:)
    logical,allocatable :: valid(:)
    integer(int64) :: beta_bits=0,hits=0,misses=0
    integer :: kernel=0
    logical :: zero=.false.,context_set=.false.
  contains
    procedure :: counts
  end type
contains
  subroutine clear_weights(cache)
    type(weight_cache),intent(inout) :: cache
    if(allocated(cache%valid)) cache%valid=.false.
    cache%context_set=.false.;cache%hits=0;cache%misses=0
  end subroutine

  function cache_storage_bytes() result(n)
    integer(int64) :: n
    n=int(slots,int64)*(3*storage_size(0_int64)/8+2*storage_size(0._dp)/8+storage_size(.false.)/8)
  end function

  subroutine counts(cache,hits,misses)
    class(weight_cache),intent(in) :: cache
    integer(int64),intent(out) :: hits,misses
    hits=cache%hits;misses=cache%misses
  end subroutine

  subroutine weight_pair(cache,beta,x,y,omega,z,k)
    type(weight_cache),intent(inout) :: cache
    real(dp),intent(in) :: beta,x,y,omega
    real(dp),intent(out) :: z,k
    integer(int64) :: key(3),bb,h
    integer :: slot
    if(.not.all(ieee_is_finite([beta,x,y,omega]))) error stop 'Nonfinite weight cache input'
    if(beta<=0.or.x<0.or.y<0.or.omega<=0) error stop 'Weight cache scientific domain'
    if(.not.allocated(cache%keys)) then
      allocate(cache%keys(3,slots),cache%values(2,slots),cache%valid(slots))
      cache%valid=.false.
    end if
    bb=transfer(beta,bb)
    if(.not.cache%context_set.or.bb/=cache%beta_bits.or.scdft_kernel/=cache%kernel &
       .or.(zero_kelvin.neqv.cache%zero)) then
      cache%valid=.false.;cache%beta_bits=bb;cache%kernel=scdft_kernel
      cache%zero=zero_kelvin;cache%context_set=.true.
    end if
    key=[transfer(x,bb),transfer(y,bb),transfer(omega,bb)]
    h=ieor(key(1),ishftc(key(2),21));h=ieor(h,ishftc(key(3),42))
    h=ieor(h,shiftr(h,32));h=ieor(h,shiftr(h,16))
    slot=int(iand(h,int(slots-1,int64)))+1
    if(cache%valid(slot)) then
      if(all(cache%keys(:,slot)==key)) then
        z=cache%values(1,slot);k=cache%values(2,slot)
        cache%hits=cache%hits+1;return
      end if
    end if
    z=Zweight(beta,x,y,omega);k=Kweight(beta,x,y,omega)
    cache%keys(:,slot)=key;cache%values(:,slot)=[z,k];cache%valid(slot)=.true.
    cache%misses=cache%misses+1
  end subroutine
end module
