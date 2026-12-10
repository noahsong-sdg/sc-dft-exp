! Saved-factor block correction feasibility; ordinary binary64, no kernels/certificate.
program block_resolvent
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  integer::left,right,n,r,unit,ios,side,first,last,j,info,worksize
  integer,allocatable::piv(:),iwork(:)
  character(4096)::paths(4),line,extra,name
  real(dp),allocatable::u(:,:),c(:,:),d(:),rhs(:),y(:),m(:,:),lu(:,:),w(:,:),cd(:,:),work(:),a(:),b(:),image(:)
  real(dp)::norm,rcond,query(1)
  logical::all_invertible
  open(newunit=unit,file='block-resolvent-control.in',status='old')
  read(unit,'(a)')line
  if(line/='saved-block-resolvent-v1')error stop 'Stale block resolvent control'
  do j=1,4
    read(unit,'(a)')paths(j)
  end do
  read(unit,'(a)')line
  if(verify(trim(line),'0123456789 +')/=0)error stop 'Invalid block resolvent dimensions syntax'
  read(line,*,iostat=ios)left,right,r
  if(ios/=0)error stop 'Missing block resolvent dimensions'
  read(line,*,iostat=ios)left,right,r,extra
  if(ios>=0)error stop 'Trailing block resolvent dimensions'
  read(unit,'(a)',iostat=ios)line;close(unit)
  if(ios/=iostat_end)error stop 'Trailing block resolvent control'
  if(min(left,right)<1.or.r<1.or.r>64.or.int(left,int64)+int(right,int64)>huge(0))error stop 'Invalid block resolvent dimensions'
  n=left+right;allocate(u(n,r),c(r,n),d(n),rhs(n),y(n),m(r,r),lu(r,r),w(r,r),piv(r),iwork(r),work(4*r),a(r),b(r))
  call load2(trim(paths(1)),u);call load2(trim(paths(2)),c);call load1(trim(paths(3)),d);call load1(trim(paths(4)),rhs)
  if(any(d<0))error stop 'Negative block derivative'
  y=rhs;all_invertible=.true.
  do side=1,2
    first=1;last=left
    if(side==2)then
      first=left+1;last=n
    end if
    allocate(cd(r,last-first+1),image(last-first+1))
    do j=first,last
      cd(:,j-first+1)=c(:,j)*d(j)
    end do
    call dgemm('N','N',r,r,last-first+1,-1._dp,cd,r,u(first,1),n,0._dp,m,r)
    do j=1,r
      m(j,j)=m(j,j)+1
    end do
    if(.not.all(ieee_is_finite(m)))error stop 'Nonfinite block resolvent matrix'
    write(name,'(a,i0)')'block-',side;call save2(trim(name)//'-matrix.bin',m)
    norm=maxval(sum(abs(m),dim=1));lu=m
    call dgetrf(r,r,lu,r,piv,info)
    if(info<0)error stop 'Invalid block LU call'
    open(newunit=unit,file=trim(name)//'-status.txt',status='new')
    if(info>0)then
      all_invertible=.false.;write(unit,'(a)')'singular; no inverse or corrected residual';write(unit,*)info
    else
      call dgecon('1',r,lu,r,norm,rcond,work,iwork,info)
      if(info/=0.or..not.ieee_is_finite(rcond).or.rcond<0.or.rcond>1)error stop 'Block condition estimate failure'
      w=lu
      call dgetri(r,w,r,piv,query,-1,info)
      if(info/=0.or..not.ieee_is_finite(query(1)))error stop 'Block inverse workspace failure'
      worksize=max(4*r,ceiling(query(1)));deallocate(work);allocate(work(worksize))
      call dgetri(r,w,r,piv,work,worksize,info)
      if(info/=0.or..not.all(ieee_is_finite(w)))error stop 'Block inverse failure'
      call save2(trim(name)//'-inverse.bin',w)
      a=matmul(cd,rhs(first:last));b=matmul(w,a)
      y(first:last)=rhs(first:last)+matmul(u(first:last,:),b)
      ! Independent identity to be replayed through the original factors.
      a=matmul(cd,y(first:last));image=y(first:last)-matmul(u(first:last,:),a)
      if(.not.all(ieee_is_finite(y(first:last))).or..not.all(ieee_is_finite(image)))error stop 'Nonfinite corrected block action'
      call save1(trim(name)//'-corrected.bin',y(first:last));call save1(trim(name)//'-identity-image.bin',image)
      write(unit,'(a)')'invertible; numerical controls required; NOT a certificate'
      write(unit,'(2es26.17e3)')norm,rcond
    end if
    close(unit);deallocate(cd,image)
  end do
  if(all_invertible)call save1('corrected-residual.bin',y)
  write(*,'(a)')'SAVED_BLOCK_RESOLVENT_COMPLETE; no kernels or inverse adoption'
contains
  subroutine bytes(path,count)
    character(*),intent(in)::path
    integer(int64),intent(in)::count
    integer(int64)::actual
    actual=-1;inquire(file=path,size=actual)
    if(actual/=8_int64*count)error stop 'Stale block resolvent shape'
  end subroutine
  subroutine load2(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:,:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted');read(f)x;close(f)
    if(.not.all(ieee_is_finite(x)))error stop 'Nonfinite block matrix'
  end subroutine
  subroutine load1(path,x)
    character(*),intent(in)::path
    real(dp),intent(out)::x(:)
    integer::f
    call bytes(path,size(x,kind=int64));open(newunit=f,file=path,status='old',access='stream',form='unformatted');read(f)x;close(f)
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
