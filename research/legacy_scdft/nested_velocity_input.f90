! Diagnostic velocity-only input. Copyright 2026 Noah Song. GPL-2.0-or-later.
module nested_velocity_input
  use iso_fortran_env, only: real64
  use, intrinsic :: ieee_arithmetic, only: ieee_is_finite
  implicit none
contains
  subroutine apply_nested_velocity(n,bands,q,velocity)
    integer,intent(in) :: n,bands
    real(real64),intent(in) :: q(3)
    real(real64),intent(inout) :: velocity(bands,n**3)
    integer :: u,ios,declared,b,source_grid,order,bytes
    real(real64) :: declared_q(3)
    character(80) :: tag,extra
    open(newunit=u,file='nested-velocity.in',status='old',action='read')
    read(u,'(a)') tag
    if(trim(tag)/='nested-velocity-v1') error stop 'velocity schema'
    read(u,*) declared,b,source_grid,order
    if(n<2.or.n>64.or.bands<1.or.bands>26) error stop 'velocity dimensions'
    if(declared/=n.or.b/=bands.or.order/=4) error stop 'velocity context'
    if(source_grid/=n.and.source_grid/=2*n) error stop 'velocity source grid'
    if(source_grid>64) error stop 'velocity source capacity'
    read(u,*) declared_q
    if(.not.all(ieee_is_finite(q)).or..not.all(ieee_is_finite(declared_q))) error stop 'velocity q finite'
    if(any(q/=declared_q).or.all(q==0)) error stop 'velocity direction'
    read(u,*,iostat=ios) extra
    if(ios>=0) error stop 'velocity trailing control'
    close(u)
    inquire(file='nested-velocity.bin',size=bytes)
    if(bytes/=8*bands*n**3) error stop 'velocity payload shape'
    open(newunit=u,file='nested-velocity.bin',access='stream',form='unformatted',status='old',action='read')
    read(u) velocity
    close(u)
    if(.not.all(ieee_is_finite(velocity))) error stop 'velocity payload finite'
  end subroutine
end module
