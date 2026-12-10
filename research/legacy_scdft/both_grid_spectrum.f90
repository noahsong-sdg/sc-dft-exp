! Side-balanced saved-row diagnosis; no material inverse or physical certificate.
program both_grid_spectrum
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  integer::left,right,r,m,n,f,ios,i,j,k,info,kept,nleft,nright
  integer,allocatable::indices(:)
  character(4096)::compact,cfile,kfile,indexfile,line,extra
  real(dp)::beta,b,scale
  real(dp),allocatable::q(:,:),u(:,:),c(:,:),state(:,:),e(:,:),selected(:,:),kernel(:),weights(:)
  real(dp),allocatable::gram(:,:),eig(:),vectors(:,:),work(:),v(:,:),qv(:,:),qg(:,:),vg(:,:),norms(:),baseline(:)
  open(newunit=f,file='both-grid-control.in',status='old')
  read(f,'(a)')line
  if(line/='both-grid-spectrum-v1')error stop 'Stale both-grid control'
  read(f,'(a)')compact;read(f,'(a)')cfile;read(f,'(a)')kfile;read(f,'(a)')indexfile
  read(f,'(a)')line
  if(verify(trim(line),'0123456789 +-')/=0)error stop 'Invalid both-grid dimensions'
  read(line,*,iostat=ios)left,right,r,m
  if(ios/=0)error stop 'Missing both-grid dimensions'
  read(line,*,iostat=ios)left,right,r,m,extra
  if(ios>=0)error stop 'Trailing both-grid dimensions'
  read(f,'(a)',iostat=ios)line;close(f)
  if(ios/=iostat_end)error stop 'Trailing both-grid control'
  if(min(left,right)<1.or.r<1.or.r>66.or.m<2.or.m>88.or.int(left,int64)+right>huge(n))error stop 'Invalid both-grid shape'
  n=left+right;allocate(indices(m))
  open(newunit=f,file=trim(indexfile),status='old')
  do i=1,m
    read(f,'(a)',iostat=ios)line
    if(ios/=0.or.verify(trim(line),'0123456789 +')/=0)error stop 'Invalid both-grid index'
    read(line,*,iostat=ios)indices(i)
    if(ios/=0)error stop 'Missing both-grid index'
    read(line,*,iostat=ios)j,extra
    if(ios>=0)error stop 'Trailing both-grid index'
  end do
  read(f,'(a)',iostat=ios)line;close(f)
  if(ios/=iostat_end.or.any(indices<1).or.any(indices>n))error stop 'Invalid index coverage'
  do i=2,m
    if(indices(i)<=indices(i-1))error stop 'Unordered or repeated indices'
  end do
  nleft=count(indices<=left);nright=m-nleft
  if(min(nleft,nright)<1)error stop 'Both grids required'
  allocate(weights(m));weights=1/sqrt(real(nright,dp));weights(:nleft)=1/sqrt(real(nleft,dp))
  open(newunit=f,file=trim(compact)//'/compact-state.meta',status='old');read(f,*);read(f,*);read(f,*)beta;close(f)
  if(.not.ieee_is_finite(beta).or.beta<=0)error stop 'Invalid both-grid beta'
  allocate(q(n,r),u(n,r),c(r,n),state(n,5),e(m,n),selected(m,r),kernel(n),norms(m),baseline(m))
  call load(trim(compact)//'/compact-q.bin',q);call load(trim(compact)//'/compact-u.bin',u)
  call load(trim(compact)//'/compact-state.bin',state);call load(trim(cfile),c)
  if(any(1+state(:,4)<=0))error stop 'Invalid both-grid Z'
  do i=1,m
    selected(i,:)=u(indices(i),:)
  end do
  call dgemm('N','N',m,n,r,1._dp,selected,m,c,r,0._dp,e,m);deallocate(u,c,selected)
  block
    integer(int64)::bytes
    inquire(file=trim(kfile),size=bytes)
    if(bytes/=8_int64*n*m)error stop 'Stale packed kernels'
  end block
  open(newunit=f,file=trim(kfile),status='old',access='stream',form='unformatted')
  baseline=0
  do i=1,m
    read(f)kernel
    if(.not.all(ieee_is_finite(kernel)))error stop 'Nonfinite packed kernel'
    if(indices(i)<=left)then
      if(any(kernel(:left)/=0))error stop 'Nonzero same-side kernel'
    else
      if(any(kernel(left+1:)/=0))error stop 'Nonzero same-side kernel'
    end if
    do j=1,n
      b=beta/2
      if(state(j,2)/=0)b=tanh(beta*abs(state(j,2))/2)/abs(state(j,2))
      scale=-kernel(j)*state(j,3)*b/2/(1+state(indices(i),4))
      e(i,j)=(e(i,j)+scale)*state(j,5)
      baseline(i)=baseline(i)+abs(scale*state(j,5))
    end do
    norms(i)=sum(abs(e(i,:)))
  end do
  close(f);deallocate(state,kernel)
  if(.not.all(ieee_is_finite(e)))error stop 'Nonfinite both-grid error'
  call save('row-errors.bin',e)
  do i=1,m
    e(i,:)=weights(i)*e(i,:)
  end do
  allocate(gram(m,m),eig(m),vectors(m,m),work(3*m),qg(r,r))
  call dgemm('N','T',m,m,n,1._dp,e,m,e,m,0._dp,gram,m)
  vectors=gram;call dsyev('V','U',m,vectors,m,eig,work,size(work),info)
  if(info/=0.or..not.all(ieee_is_finite(eig)).or.eig(m)<=0)error stop 'Both-grid spectrum failure'
  kept=min(6,count(eig>1.e-10_dp*eig(m)))
  allocate(v(n,kept),qv(r,kept),vg(kept,kept))
  call dgemm('T','N',n,kept,m,1._dp,e,m,vectors(1,m-kept+1),m,0._dp,v,n)
  do k=1,kept
    v(:,k)=v(:,k)/sqrt(eig(m-kept+k))
  end do
  call dgemm('T','N',r,kept,n,1._dp,q,n,v,n,0._dp,qv,r)
  call dgemm('T','N',r,r,n,1._dp,q,n,q,n,0._dp,qg,r)
  call dgemm('T','N',kept,kept,n,1._dp,v,n,v,n,0._dp,vg,kept)
  call save('row-gram.bin',gram);call save('row-eigenvectors.bin',vectors)
  call save('sensitivity-directions.bin',v);call save('basis-overlap.bin',qv)
  call save('basis-gram.bin',qg);call save('direction-gram.bin',vg)
  open(newunit=f,file='row-summary.bin',status='new',access='stream',form='unformatted');write(f)norms,baseline,weights;close(f)
  open(newunit=f,file='row-spectrum.txt',status='new')
  write(f,'(a)')'both-grid-spectrum-v1; diagnosis only, no adopted inverse'
  write(f,*)left,right,r,m,kept;write(f,'(es26.17e3)')eig;close(f)
  write(*,'(a)')'BOTH_GRID_SPECTRUM_COMPLETE; no kernels or adopted inverse'
contains
  subroutine load(path,a)
    character(*),intent(in)::path
    real(dp),intent(out)::a(:,:)
    integer::unit
    integer(int64)::bytes
    inquire(file=path,size=bytes)
    if(bytes/=8_int64*size(a,kind=int64))error stop 'Stale both-grid input'
    open(newunit=unit,file=path,status='old',access='stream',form='unformatted');read(unit)a;close(unit)
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite both-grid input'
  end subroutine
  subroutine save(path,a)
    character(*),intent(in)::path
    real(dp),intent(in)::a(:,:)
    integer::unit
    if(.not.all(ieee_is_finite(a)))error stop 'Nonfinite both-grid output'
    open(newunit=unit,file=path,status='new',access='stream',form='unformatted');write(unit)a;close(unit)
  end subroutine
end program
