! Explicit2K ordered image control; old pilot/production controls cannot enter.
! Copyright (C) 2026 Noah Song. GPL-2.0-or-later.
module temperature_image_control
  use temperature_trial_q,only:check_digest
  implicit none
contains
  subroutine read_control(path,geometry,completed,trials,context,first,last,previous)
    character(*),intent(in)::path
    character(*),intent(out)::geometry,completed,trials,context,previous
    integer,intent(out)::first,last
    character(1024)::line
    integer::unit,ios
    open(newunit=unit,file=path,status='old')
    read(unit,'(a)')line
    if(line/='temperature-2K-ordered-images-v1')error stop 'Stale ordered image control'
    read(unit,'(a)')geometry
    read(unit,'(a)')completed
    read(unit,'(a)')trials
    read(unit,'(a)')line
    call check_digest(line)
    if(len(context)/=64)error stop 'Ordered image context destination'
    context=line
    read(unit,*)first,last
    read(unit,'(a)')previous
    read(unit,'(a)',iostat=ios)line
    close(unit)
    if(ios>=0.or.min(len_trim(geometry),len_trim(completed),len_trim(trials),len_trim(previous))==0) &
      error stop 'Invalid ordered image roots/trailer'
    if(first<1.or.last<first.or.last>66867.or.last-first+1>8192)error stop 'Ordered image range'
    if(mod(first-1,64)/=0.or.(last/=66867.and.mod(last,64)/=0))error stop 'Ordered image tile boundary'
    if((first==1).neqv.(previous=='-'))error stop 'Ordered image predecessor boundary'
  end subroutine
end module
