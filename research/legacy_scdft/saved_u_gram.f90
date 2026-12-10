! Direct ORIGINAL saved-U Gram products; no kernel evaluation or Gram inverse.
program saved_u_gram
  use iso_fortran_env,only:dp=>real64,int64,iostat_end
  use ieee_arithmetic
  implicit none
  integer::left,right,r,n,f,ios,side,first,last,i,j,k
  integer(int64)::actual
  character(4096)::path,line,extra,name
  real(dp),allocatable::u(:,:),gram(:,:),maxima(:)
  real(dp)::value
  real(dp),volatile::probe
  type(ieee_round_type)::mode
  if(radix(0._dp)/=2.or.digits(0._dp)/=53.or.minexponent(0._dp)/=-1021.or. &
     maxexponent(0._dp)/=1024.or.storage_size(0._dp)/=64)error stop 'Unsupported real format'
  if(.not.ieee_support_denormal(0._dp).or..not.ieee_support_rounding(ieee_nearest,0._dp)) &
     error stop 'Unsupported arithmetic environment'
  call ieee_get_rounding_mode(mode)
  if(mode/=ieee_nearest)error stop 'Round-to-nearest required'
  probe=tiny(0._dp);probe=probe/2
  if(probe==0.or.probe*2/=tiny(0._dp))error stop 'Gradual underflow required'
  open(newunit=f,file='saved-u-gram-control.in',status='old')
  read(f,'(a)')line
  if(line/='original-u-gram-v1')error stop 'Stale Gram control'
  read(f,'(a)')path;read(f,'(a)')line
  if(verify(trim(line),'0123456789 +')/=0)error stop 'Invalid Gram dimension syntax'
  read(line,*,iostat=ios)left,right,r
  if(ios/=0)error stop 'Missing Gram dimensions'
  read(line,*,iostat=ios)left,right,r,extra
  if(ios>=0)error stop 'Trailing Gram dimensions'
  read(f,'(a)',iostat=ios)line;close(f)
  if(ios/=iostat_end)error stop 'Trailing Gram control'
  if(min(left,right)<1.or.r<1.or.r>64.or.int(left,int64)+int(right,int64)>huge(0)) &
     error stop 'Invalid Gram dimensions'
  n=left+right;actual=-1;inquire(file=trim(path),size=actual)
  if(actual/=8_int64*int(n,int64)*r)error stop 'Stale U payload shape'
  allocate(u(n,r),gram(r,r),maxima(r))
  open(newunit=f,file=trim(path),status='old',access='stream',form='unformatted');read(f)u;close(f)
  if(.not.all(ieee_is_finite(u)))error stop 'Nonfinite saved U'
  do side=1,2
    first=1;last=left
    if(side==2)then
      first=left+1;last=n
    end if
    do j=1,r
      maxima(j)=maxval(abs(u(first:last,j)))
      do i=1,r
        value=0
        do k=first,last
          value=value+u(k,i)*u(k,j)
        end do
        gram(i,j)=value
      end do
    end do
    if(.not.all(ieee_is_finite(gram)))error stop 'Nonfinite Gram accumulation'
    write(name,'(a,i0)')'block-',side
    open(newunit=f,file=trim(name)//'-gram.bin',status='new',access='stream',form='unformatted');write(f)gram;close(f)
    open(newunit=f,file=trim(name)//'-maxima.bin',status='new',access='stream',form='unformatted');write(f)maxima;close(f)
  end do
  open(newunit=f,file='gram-arithmetic.txt',status='new')
  write(f,'(a)')'original-u-gram-v1; binary64 nearest gradual; no kernel or inverse'
  write(f,*)left,right,r
  close(f)
  write(*,'(a)')'SAVED_ORIGINAL_U_GRAM_COMPLETE; no kernels or inverse adoption'
end program
