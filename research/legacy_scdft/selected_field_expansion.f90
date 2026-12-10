! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
program selected_field_expansion
  use kinds
  use symm_base
  use cell_base
  use disp
  use sctk_val
  use native_interpolation
  use streamed_coulomb,only:hash_stream_begin,hash_stream_update,hash_stream_finish
  use iso_c_binding,only:c_ptr,c_char,c_int64_t
  use,intrinsic::ieee_arithmetic,only:ieee_is_finite
  implicit none
  real(dp),allocatable :: compact(:,:,:,:),gg0(:,:,:,:,:),omg0(:,:),ggc(:,:,:,:,:)
  real(dp),allocatable :: vc(:,:,:,:),gg(:,:,:,:),omega(:,:,:),weights(:,:)
  integer,allocatable :: counts(:,:),indices(:,:,:,:),nind(:,:),ind(:,:,:,:),nqsym(:),iks(:,:,:)
  real(dp) :: bg(3,3),q(3),det,kv(3),normal(512),w,error(3),scale(3)
  integer :: u,out,log,ios,iq,j,ii,jk,ik,target,arm,tr,caseid,nindmax,grid(3),bands(2),modes,ijk(3)
  integer :: targets(2)=[1,512]
  character(1024) :: directory,payload
  character(80) :: tag,extra,suffix
  open(newunit=u,file='geometry.in',status='old')
  read(u,'(a)') tag
  if(trim(tag)/='shifted-kernel-geometry-v1') error stop 'Field geometry schema'
  read(u,*) nq1,nqs,nsym,time_reversal
  if(nq1/=8.or.nqs/=26.or.nsym/=48) error stop 'Field geometry dimensions'
  nq2=8;nq3=8;nqbz=512
  allocate(s(3,3,nsym),x_q(3,nqs))
  read(u,*) at;read(u,*) s;read(u,*) x_q
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'Trailing geometry'
  close(u)
  do j=1,3
    bg(:,j)=cross(at(:,modulo(j,3)+1),at(:,modulo(j+1,3)+1))
  end do
  det=dot_product(at(:,1),bg(:,1))
  if(abs(det)<1.e-12_dp) error stop 'Singular field cell'
  bg=bg/det
  open(newunit=u,file='expansion-control.in',status='old')
  read(u,'(a)') directory;read(u,'(a)') payload
  read(u,*,iostat=ios) extra
  if(ios>=0) error stop 'Trailing expansion control'
  close(u)
  allocate(compact(20,26,512,26),gg0(3,6:7,6:7,512,26),omg0(3,26),ggc(2,3,6:7,6:7,512))
  open(newunit=u,file=trim(payload),status='old',access='stream',form='unformatted')
  read(u) compact
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing selected payload'
  close(u)
  do iq=1,26
    write(suffix,'(i0)') iq
    open(newunit=u,file=trim(directory)//'/_ph0/pwscf.q_'//trim(suffix)//'/pwscf.elph'//trim(suffix),status='old')
    read(u,*) grid;read(u,*) bands;read(u,*) q;read(u,*) modes
    if(any(grid/=8).or.any(bands/=[6,7]).or.modes/=3) error stop 'Stale elph dimensions'
    if(any(abs(matmul(bg,q)-x_q(:,iq))>1.e-5_dp)) error stop 'Stale elph q ID'
    read(u,*) omg0(:,iq)
    read(u,*) ggc
    read(u,*,iostat=ios) extra
    if(ios>=0) error stop 'Trailing elph data'
    close(u)
    gg0(:,:,:,:,iq)=ggc(1,:,:,:,:)**2+ggc(2,:,:,:,:)**2
  end do
  call check_hash(gg0,size(gg0,kind=c_int64_t),'ba64fb182bd0a2fbeb2db7f3689aac7708ce1caba2467a806d366fce012d0831')
  call check_hash(omg0,size(omg0,kind=c_int64_t),'23e776d13c56d881f367b91db7f9a4c92584945f6d24a19c629723f3920490f5')
  if(.not.all(ieee_is_finite(compact)).or..not.all(ieee_is_finite(gg0)) &
     .or..not.all(ieee_is_finite(omg0))) error stop 'Nonfinite compact field input'
  allocate(vc(20,26,512,2),gg(3,6:7,512,2),omega(3,512,2),counts(26,1),indices(2,96,26,1), &
    nind(512,512),nqsym(26))
  open(newunit=out,file='expanded.bin',status='new',access='stream',form='unformatted')
  open(newunit=log,file='expansion.txt',status='new')
  do tr=1,2
    time_reversal=tr==2
    call k_kplusq_sym_f(nindmax,nind,ind)
    do caseid=1,2
      target=targets(caseid);vc=0;gg=0;omega=0
      call k_kplusq_sym(target,target,counts,indices)
      normal=0
      do iq=1,26
        do ii=1,counts(iq,1)
          jk=indices(1,ii,iq,1);ik=indices(2,ii,iq,1)
          call accumulate(1,1._dp)
        end do
      end do
      call normalize(1)
      ijk=[(target-1)/64,modulo((target-1)/8,8),modulo(target-1,8)]
      kv=real(ijk,dp)/8
      call interpol_g_v(kv,nind,nindmax,ind,nqsym,iks,weights)
      normal=0
      do iq=1,26
        do ii=1,nqsym(iq)
          w=weights(ii,iq)
          if(w==0._dp) cycle
          if(w/=1._dp) error stop 'Noninteger coarse interpolation weight'
          jk=iks(1,ii,iq);ik=iks(2,ii,iq)
          call accumulate(2,w)
        end do
      end do
      call normalize(2)
      error=[maxval(abs(vc(:,:,:,1)-vc(:,:,:,2))),maxval(abs(gg(:,:,:,1)-gg(:,:,:,2))), &
             maxval(abs(omega(:,:,1)-omega(:,:,2)))]
      scale=[maxval(abs(vc)),maxval(abs(gg)),maxval(abs(omega))]
      write(log,*) tr,target,error,scale
      if(any(error>2.e-13_dp+2.e-12_dp*scale)) error stop 'Floating coarse expansion mismatch'
      do arm=1,2
        write(out) vc(:,:,:,arm),gg(:,:,:,arm),omega(:,:,arm)
      end do
      deallocate(iks,weights)
    end do
    deallocate(ind)
  end do
  close(out);close(log)
  print '(a)', 'SELECTED_FIELD_EXPANSION_COMPLETE'
contains
  subroutine accumulate(arm,w)
    integer,intent(in) :: arm
    real(dp),intent(in) :: w
    vc(:,:,jk,arm)=vc(:,:,jk,arm)+w*compact(:,:,ik,iq)
    gg(:,:,jk,arm)=gg(:,:,jk,arm)+w*gg0(:,:,7,ik,iq)
    omega(:,jk,arm)=omega(:,jk,arm)+w*omg0(:,iq)
    normal(jk)=normal(jk)+w
  end subroutine
  subroutine normalize(arm)
    integer,intent(in) :: arm
    if(any(normal<=0)) error stop 'Uncovered field expansion'
    do jk=1,512
      vc(:,:,jk,arm)=vc(:,:,jk,arm)/normal(jk)
      gg(:,:,jk,arm)=gg(:,:,jk,arm)/normal(jk)
      omega(:,jk,arm)=omega(:,jk,arm)/normal(jk)
    end do
  end subroutine
  function cross(a,b) result(c)
    real(dp),intent(in) :: a(3),b(3)
    real(dp) :: c(3)
    c=[a(2)*b(3)-a(3)*b(2),a(3)*b(1)-a(1)*b(3),a(1)*b(2)-a(2)*b(1)]
  end function
  subroutine check_hash(values,n,expected)
    real(dp),intent(in) :: values(*)
    integer(c_int64_t),intent(in) :: n
    character(*),intent(in) :: expected
    type(c_ptr) :: handle
    character(c_char) :: sha(64)
    character(64) :: actual
    integer :: i
    if(hash_stream_begin(handle)/=0) error stop 'Field hash begin'
    if(hash_stream_update(handle,values,n)/=0) error stop 'Field hash update'
    if(hash_stream_finish(handle,sha)/=0) error stop 'Field hash finish'
    do i=1,64
      actual(i:i)=sha(i)
    end do
    if(actual/=expected) error stop 'Compact phonon identity'
    print '(a,1x,a)', 'FIELD_COMPACT_HASH',actual
  end subroutine
end program
