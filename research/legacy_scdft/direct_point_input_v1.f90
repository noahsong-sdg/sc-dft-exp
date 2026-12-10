! Strict native direct inputs. File authentication belongs to the pinned owner.
module direct_point_input_v1
  use iso_fortran_env,only:dp=>real64,int64,int8,iostat_end,iostat_eor
  use ieee_arithmetic,only:ieee_is_finite
  implicit none
  private
  public::read_direct_input
contains
  subroutine read_direct_input(expected,beta,operator,points,state,bounds,ids,stopat)
    integer,intent(in)::expected(3)
    real(dp),intent(in)::beta
    character(*),intent(in)::operator
    real(dp),allocatable,intent(out)::points(:,:),state(:,:),bounds(:,:,:)
    character(64),intent(out)::ids(4)
    integer,intent(out)::stopat
    integer::unit,ios,counts(3),rank,n,k,side,lo,hi,file
    integer(int64)::bytes
    integer(int8)::endian(8)
    real(dp)::stored_beta
    character(4096)::line,extra,paths(3)
    if(minval(expected)<1.or.expected(3)/=maxval(expected(:2)))error stop 'Invalid direct geometry'
    if(.not.ieee_is_finite(beta).or.beta<=0)error stop 'Invalid direct beta'
    if(len_trim(operator)/=64.or.verify(trim(operator),'0123456789abcdef')/=0)error stop 'Invalid expected direct identity'
    endian=transfer(1_int64,endian)
    if(endian(1)/=1.or.storage_size(0._dp)/=64)error stop 'Unsupported direct binary platform'
    bytes=-1;inquire(file='direct-point-input.in',size=bytes)
    if(bytes<1.or.bytes>32768)error stop 'Invalid direct metadata size'
    open(newunit=unit,file='direct-point-input.in',status='old',action='read')
    call record()
    if(line/='direct-point-input-v1; little-endian binary64 direction-fast')error stop 'Stale direct input protocol'
    call record();counts=0;rank=0
    read(line,*,iostat=ios)counts,rank
    if(ios/=0)error stop 'Invalid direct dimensions'
    read(line,*,iostat=ios)counts,rank,extra
    if(ios>=0.or.any(counts/=expected).or.rank<1.or.rank>64)error stop 'Different direct dimensions'
    call record();stored_beta=0
    read(line,*,iostat=ios)stored_beta
    if(ios/=0)error stop 'Invalid direct temperature'
    read(line,*,iostat=ios)stored_beta,extra
    if(ios>=0.or..not.ieee_is_finite(stored_beta).or.stored_beta/=beta)error stop 'Different direct temperature'
    do k=1,4
      call record()
      if(len_trim(line)/=64.or.verify(trim(line),'0123456789abcdef')/=0)error stop 'Invalid direct identity'
      ids(k)=line
    end do
    if(ids(1)/=operator)error stop 'Different direct seed operator'
    do k=1,3
      call record()
      if(len_trim(line)==0)error stop 'Missing direct binary path'
      paths(k)=line
    end do
    call record();stopat=0
    read(line,*,iostat=ios)stopat
    if(ios/=0)error stop 'Invalid direct stop'
    read(line,*,iostat=ios)stopat,extra
    if(ios>=0.or.stopat<1.or.stopat>expected(1))error stop 'Invalid direct coverage'
    if(stopat/=expected(1).and.mod(stopat,32)/=0)error stop 'Invalid direct tile boundary'
    read(unit,'(a)',advance='no',iostat=ios)line;close(unit)
    if(ios/=iostat_end)error stop 'Trailing direct metadata'
    n=sum(counts(:2))
    call shape_bytes(paths(1),8_int64*n*5)
    call shape_bytes(paths(2),8_int64*n*rank)
    call shape_bytes(paths(3),8_int64*rank*4)
    allocate(state(n,5),points(rank,n),bounds(rank,2,2))
    call matrix(paths(1),state);call matrix(paths(2),points)
    open(newunit=file,file=trim(paths(3)),status='old',action='read',access='stream',form='unformatted')
    read(file,iostat=ios)bounds;close(file)
    if(ios/=0.or..not.all(ieee_is_finite(bounds)).or.any(bounds<0))error stop 'Invalid direct basis bounds'
    if(any(1._dp+state(:,4)<=0).or.any(state(:,5)<0))error stop 'Invalid direct state normalization'
    do side=1,2
      lo=1;hi=counts(1)
      if(side==2)then
        lo=counts(1)+1;hi=n
      end if
      do k=1,rank
        if(maxval(abs(points(k,lo:hi)))/=bounds(k,side,1))error stop 'Stale direct point maxima'
      end do
    end do
    ! Formation errors are supplied premises, authenticated/qualified externally.
  contains
    subroutine record()
      read(unit,'(a)',advance='no',iostat=ios)line
      if(ios/=iostat_eor)error stop 'Missing or overlong direct record'
    end subroutine
    subroutine shape_bytes(path,wanted)
      character(*),intent(in)::path
      integer(int64),intent(in)::wanted
      integer(int64)::actual
      actual=-1;inquire(file=trim(path),size=actual)
      if(actual/=wanted)error stop 'Stale direct binary shape'
    end subroutine
    subroutine matrix(path,values)
      character(*),intent(in)::path
      real(dp),intent(out)::values(:,:)
      open(newunit=file,file=trim(path),status='old',action='read',access='stream',form='unformatted')
      read(file,iostat=ios)values;close(file)
      if(ios/=0.or..not.all(ieee_is_finite(values)))error stop 'Invalid direct binary values'
    end subroutine
  end subroutine
end module
