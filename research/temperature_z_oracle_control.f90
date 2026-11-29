! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_z_oracle_control
  implicit none
contains
  subroutine read_oracle_control(path,geometry,completed,context)
    character(*),intent(in)::path
    character(*),intent(out)::geometry,completed,context
    character(1024)::header,digest_line
    character::extra
    integer::unit,ios,i
    open(newunit=unit,file=path,status='old')
    read(unit,'(a)')header
    read(unit,'(a)')geometry
    read(unit,'(a)')completed
    read(unit,'(a)')digest_line
    read(unit,'(a)',iostat=ios)extra
    close(unit)
    if(header/='temperature-2K-Z-oracle-v1'.or.ios>=0)error stop 'Stale2K oracle control'
    if(len_trim(geometry)==0.or.len_trim(completed)==0)error stop 'Missing2K oracle roots'
    if(len_trim(digest_line)/=64.or.len(context)/=64)error stop 'Oracle context digest length'
    do i=1,64
      if(index('0123456789abcdef',digest_line(i:i))==0)error stop 'Invalid oracle context'
    end do
    context=digest_line
  end subroutine
end module
