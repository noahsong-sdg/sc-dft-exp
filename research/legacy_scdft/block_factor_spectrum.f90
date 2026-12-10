! Singular norms of saved F*G factors; ordinary binary64, not outward certified.
program block_factor_spectrum
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  integer::left,right,n,r,unit,ios,side,first,last,m,i,j,info,lwork
  character(4096)::u_path,c_path,d_path,h_path,line,extra,name
  real(dp),allocatable::u(:,:),c(:,:),d(:),h(:),f(:,:),g(:,:),s(:),t(:),vt(:,:),y(:,:),work(:),v(:),a(:),small(:)
  real(dp)::query(1),dummy(1,1),sigma
  open(newunit=unit,file='block-factor-control.in',status='old')
  read(unit,'(a)')line
  if(line/='saved-block-factor-spectrum-v1')error stop 'Stale block spectrum control'
  read(unit,'(a)')u_path;read(unit,'(a)')c_path;read(unit,'(a)')d_path;read(unit,'(a)')h_path
  read(unit,'(a)')line
  if(verify(trim(line),'0123456789 +')/=0)error stop 'Invalid block dimensions syntax'
  read(line,*,iostat=ios)left,right,r
  if(ios/=0)error stop 'Missing block dimensions'
  read(line,*,iostat=ios)left,right,r,extra
  if(ios>=0)error stop 'Trailing block dimensions'
  read(unit,'(a)',iostat=ios)line;close(unit)
  if(ios/=iostat_end)error stop 'Trailing block control'
  if(min(left,right)<r.or.r<1.or.r>64.or.int(left,int64)+int(right,int64)>huge(0))error stop 'Invalid block dimensions'
  n=left+right;allocate(u(n,r),c(r,n),d(n),h(n))
  call load2(trim(u_path),u);call load2(trim(c_path),c)
  call load1(trim(d_path),d);call load1(trim(h_path),h)
  if(any(d<0).or.any(h<=0))error stop 'Invalid positive block scaling'
  do side=1,2
    first=1;last=left
    if(side==2)then
      first=left+1;last=n
    end if
    m=last-first+1
    allocate(f(m,r),g(r,m),s(r),t(r),vt(r,r),y(r,r),v(m),a(m),small(r))
    do j=1,r
      f(:,j)=u(first:last,j)/h(first:last)
    end do
    if(.not.all(ieee_is_finite(f)))error stop 'Nonfinite scaled U'
    call dgesvd('N','A',m,r,f,m,s,dummy,1,vt,r,query,-1,info)
    if(info/=0.or..not.ieee_is_finite(query(1)))error stop 'First SVD workspace failure'
    lwork=max(1,ceiling(query(1)));allocate(work(lwork))
    call dgesvd('N','A',m,r,f,m,s,dummy,1,vt,r,work,lwork,info)
    if(info/=0.or..not.all(ieee_is_finite(s)).or..not.all(ieee_is_finite(vt)))error stop 'First SVD failure'
    deallocate(work,f)
    call dgemm('N','N',r,m,r,1._dp,vt,r,c(1,first),r,0._dp,g,r)
    do j=1,m
      g(:,j)=s*g(:,j)*d(first+j-1)*h(first+j-1)
    end do
    if(.not.all(ieee_is_finite(g)))error stop 'Nonfinite transformed block'
    ! Keep G for independent top-direction reconstruction after the second SVD.
    allocate(f(r,m));f=g
    call dgesvd('A','N',r,m,f,r,t,y,r,dummy,1,query,-1,info)
    if(info/=0.or..not.ieee_is_finite(query(1)))error stop 'Second SVD workspace failure'
    lwork=max(1,ceiling(query(1)));allocate(work(lwork))
    call dgesvd('A','N',r,m,f,r,t,y,r,dummy,1,work,lwork,info)
    if(info/=0.or..not.all(ieee_is_finite(t)).or..not.all(ieee_is_finite(y)))error stop 'Second SVD failure'
    sigma=t(1)
    if(sigma<0)error stop 'Invalid block singular norm'
    if(sigma==0)then
      v=0;v(1)=1
    else
      call dgemv('T',r,m,1._dp/sigma,g,r,y(:,1),1,0._dp,v,1)
    end if
    ! Reapply ORIGINAL factors, without the SVD transformation.
    small=matmul(c(:,first:last),d(first:last)*h(first:last)*v)
    a=matmul(u(first:last,:),small)/h(first:last)
    if(.not.all(ieee_is_finite(v)).or..not.all(ieee_is_finite(a)))error stop 'Nonfinite block witness'
    write(name,'(a,i0)')'block-',side
    call save1(trim(name)//'-factor-singular.bin',s);call save2(trim(name)//'-factor-vt.bin',vt)
    call save1(trim(name)//'-singular.bin',t);call save1(trim(name)//'-input.bin',v);call save1(trim(name)//'-image.bin',a)
    deallocate(f,g,s,t,vt,y,work,v,a,small)
  end do
  write(*,'(a)')'SAVED_BLOCK_FACTOR_SPECTRUM_PASS; no kernels or full-space certificate'
contains
  subroutine bytes(path,count)
    character(*),intent(in)::path
    integer(int64),intent(in)::count
    integer(int64)::actual
    actual=-1;inquire(file=path,size=actual)
    if(actual/=8_int64*count)error stop 'Stale block factor file shape'
  end subroutine
  subroutine load2(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:,:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted')
    read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite block matrix'
  end subroutine
  subroutine load1(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted')
    read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite block vector'
  end subroutine
  subroutine save2(path,x)
    character(*),intent(in)::path
    real(dp),intent(in)::x(:,:)
    integer::f
    open(newunit=f,file=path,status='new',access='stream',form='unformatted');write(f)x;close(f)
  end subroutine
  subroutine save1(path,x)
    character(*),intent(in)::path
    real(dp),intent(in)::x(:)
    integer::f
    open(newunit=f,file=path,status='new',access='stream',form='unformatted');write(f)x;close(f)
  end subroutine
end program
