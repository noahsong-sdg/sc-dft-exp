! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Exact ordered four-left-row arithmetic over compact saved material slabs.
program z_path_profile_driver
  use kinds,only:dp
  use iso_fortran_env,only:int64
  use sctk_val
  use el_phon
  use prefix_operator,only:baseline=>accumulate_Z_block
  use cached_prefix_operator,only:cached=>accumulate_Z_block
  use zsf_reuse,only:initialize_zsf_cache,get_zsf_cache_stats
  use z_path_weight_wrapper,only:cache
  use phonon_weight_cache,only:clear_weights
  implicit none
  integer,parameter :: n=67940
  real(dp) :: px(n),pd(n),gap(n),targets(4),left_d(4),v(20,26,512),g(3,2,512),w(3,512)
  real(dp),allocatable :: reference(:,:)
  integer :: cells(n),bands(n),target_cells(4),u,block,pass,ios,ik
  integer(int64) :: began,ended,rate,hits,misses,zh,zm,zreset,zcollision,zbytes
  character :: extra
  open(newunit=u,file='partners.bin',status='old',access='stream',form='unformatted')
  read(u) px,pd,gap,cells,bands
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing partners'
  close(u)
  open(newunit=u,file='rows.in',status='old')
  read(u,*) beta;read(u,*) targets;read(u,*) target_cells
  close(u)
  if(beta/=19613.355577892344_dp.or.any(target_cells/=[1,1,1,512])) error stop 'Registered targets'
  open(newunit=u,file='left-weights.in',status='old');read(u,*) left_d;close(u)
  allocate(kindx(n,2),bindx(n,2),xi(n,2),dk(n,2),Z(n,2),reference(n,2))
  kindx=0;bindx=0;xi=0;dk=0
  kindx(:4,1)=[1,1,1,2];bindx(:4,1)=7;xi(:4,1)=targets;dk(:4,1)=left_d
  kindx(:,2)=cells;bindx(:,2)=bands;xi(:,2)=px;dk(:,2)=pd
  allocate(Vc(20,26,512,7:7,2),gg(3,6:7,512,7:7,2),omg(3,512,2))
  open(newunit=u,file='expanded.bin',status='old',access='stream',form='unformatted')
  do block=1,8
    read(u) v,g,w
    if(block/=1.and.block/=3) cycle
    ik=(block+1)/2
    Vc(:,:,:,7,ik)=v;gg(:,:,:,7,ik)=g;omg(:,:,ik)=w
  end do
  close(u)
  call initialize_native_field_weights()
  open(newunit=u,file='profile.txt',status='new')
  do pass=1,6
    Z=0
    call initialize_zsf_cache(65536)
    call clear_weights(cache)
    lsf=2;elph_nbnd_min=6;elph_nbnd_max=7
    if(pass==5) then
      elph_nbnd_min=27;elph_nbnd_max=27
    end if
    if(pass==6) lsf=0
    call system_clock(began,rate)
    if(pass==2.or.pass==3) then
      call cached(1,4,.true.)
    else
      call baseline(1,4,.true.)
    end if
    call system_clock(ended)
    call cache%counts(hits,misses)
    call get_zsf_cache_stats(zh,zm,zreset,zcollision,zbytes)
    write(u,'(i3,es26.17e3,7i14)')pass,real(ended-began,dp)/real(rate,dp), &
      hits,misses,zh,zm,zreset,zcollision,zbytes
    flush(u)
    if(pass==1) reference=Z
    if(pass>=2.and.pass<=4) then
      if(any(transfer(Z,[0_int64],size(Z))/=transfer(reference,[0_int64],size(reference)))) &
        error stop 'Ordered Z cache bit mismatch'
    end if
    if(pass==1) then
      open(unit=77,file='ordered-z.bin',status='new',access='stream',form='unformatted')
      write(77) Z
      close(77)
    end if
  end do
  close(u)
  print '(a)', 'Z_PATH_PROFILE_BITWISE_PASS; compact slabs only'
end program
