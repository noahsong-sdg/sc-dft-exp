! Independent native map using the previously qualified QE mesh lookup.
program nested_band_mesh_bridge
  use iso_fortran_env, only: real64,int64
  use mesh_equivalence, only: uniform_equivalence_map
  implicit none
  integer::n,nks,nsym,u,ios,i,a,b,c,ng,ni,s(3,3,48),rev(48)
  integer,allocatable::indices(:)
  integer(int64)::bytes
  real(real64),allocatable::xk(:,:),xkg(:,:)
  character(len=128)::header,extra
  open(newunit=u,file='mesh-control.in',status='old')
  read(u,'(a)',iostat=ios)header
  if(ios/=0.or.trim(header)/='nested-band-mesh-v1')error stop 'Changed mesh control schema'
  read(u,*,iostat=ios)n,nks,nsym
  if(ios/=0)error stop 'Incomplete mesh control'
  if(n<2.or.n>64.or.nks<1.or.nsym<1.or.nsym>48)error stop 'Bounded mesh control required'
  if(nks>n**3)error stop 'Irreducible count exceeds mesh'
  read(u,'(a)',iostat=ios)extra
  if(ios>=0)error stop 'Trailing mesh control'
  close(u)
  if(storage_size(n)/=32.or.storage_size(1._real64)/=64)error stop 'Binary32/64 storage required'
  inquire(file='mesh-coordinates.bin',size=bytes)
  if(bytes/=24_int64*nks)error stop 'Changed coordinate payload size'
  inquire(file='mesh-rotations.bin',size=bytes)
  if(bytes/=36_int64*nsym)error stop 'Changed rotation payload size'
  allocate(xk(3,nks),xkg(3,n**3),indices(n**3))
  open(newunit=u,file='mesh-coordinates.bin',status='old',access='stream',form='unformatted')
  read(u)xk;close(u)
  s=0;rev=0
  open(newunit=u,file='mesh-rotations.bin',status='old',access='stream',form='unformatted')
  read(u)s(:,:,1:nsym);close(u)
  i=0
  do a=0,n-1
  do b=0,n-1
  do c=0,n-1
    i=i+1;xkg(:,i)=real([a,b,c],real64)/real(n,real64)
  end do
  end do
  end do
  call uniform_equivalence_map(nks,nsym,[n,n,n],[0,0,0],1,s,rev,.false.,0,xk,xkg, &
       1.e-8_real64/real(n,real64),indices,ng,ni)
  if(ng/=0.or.ni/=0)error stop 'Incomplete native mesh coverage'
  open(newunit=u,file='native-mesh-map.bin',status='new',access='stream',form='unformatted')
  write(u)indices;close(u)
  print *,'NESTED_MESH_MAP_COMPLETE; no derivatives or gap transfer'
end program
