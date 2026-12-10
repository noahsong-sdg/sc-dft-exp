! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_z_control
  use kinds,only:dp
  use,intrinsic :: ieee_arithmetic,only:ieee_is_finite
  implicit none
contains
  subroutine read_temperature_control(path,geometry,context,temperature,first,last,previous,mode)
    character(*),intent(in) :: path
    character(*),intent(out) :: geometry,context,previous,mode
    real(dp),intent(out) :: temperature
    integer,intent(out) :: first,last
    integer :: unit,ios,i
    character(64) :: header
    character(1024) :: digest_line
    character :: extra
    open(newunit=unit,file=path,status='old')
    read(unit,'(a)') header
    if(header/='temperature-Z-control-v1') error stop 'Stale temperature Z control'
    read(unit,'(a)') geometry
    read(unit,'(a)') digest_line
    if(len_trim(digest_line)/=64) error stop 'Context digest length'
    context=digest_line
    read(unit,*) temperature
    read(unit,*) first,last
    read(unit,'(a)') previous
    read(unit,'(a)') mode
    read(unit,'(a)',iostat=ios) extra
    close(unit)
    if(ios>=0) error stop 'Trailing temperature Z control'
    if(len_trim(geometry)==0.or.len_trim(context)/=64) error stop 'Missing geometry/context'
    do i=1,64
      if(index('0123456789abcdef',context(i:i))==0) error stop 'Invalid context digest'
    end do
    if(.not.ieee_is_finite(temperature)) error stop 'Nonfinite registered temperature'
    if(.not.any(temperature==[2._dp,4._dp,8.05_dp])) error stop 'Unregistered temperature'
    if(first<1.or.last<first.or.last-first+1>8192) error stop 'Bounded temperature Z range'
    if(mode=='qualify') then
      if(first/=1.or.last/=256.or.previous/='-') error stop 'Registered direct/split pilot'
    else if(mode=='sweep') then
      if((first==1).neqv.(previous=='-')) error stop 'Temperature Z predecessor boundary'
    else
      error stop 'Invalid temperature Z mode'
    end if
  end subroutine
end module
