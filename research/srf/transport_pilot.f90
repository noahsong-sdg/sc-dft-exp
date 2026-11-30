! Clean, spherical-Fermi-surface periodic transport control, not a stability solver.
program transport_pilot
use iso_fortran_env, only: dp=>real64
implicit none
integer :: nx,nmu,nphi,nw,ix,n,k,m,pass,arg
real(dp) :: pi,t,omega,mu,vy,phi,h,x,qamp,wgt,kernel,jcos,s,ref
complex(dp) :: a,b,w,z,root,g
complex(dp),allocatable :: forward(:)
character(64) :: value
pi=acos(-1._dp)
nx=128; nmu=16; nphi=16; nw=128; qamp=1.e-4_dp
! Arguments are bounded by the runner; manual invalid values fail explicitly.
do arg=1,5
 call get_command_argument(arg,value)
 if(len_trim(value)==0)cycle
 select case(arg)
 case(1);read(value,*)nx
 case(2);read(value,*)nmu
 case(3);read(value,*)nphi
 case(4);read(value,*)nw
 case(5);read(value,*)qamp
 end select
enddo
if(min(nx,nmu,nphi,nw)<1.or.qamp<=0)stop 1
allocate(forward(0:nx-1))
t=.2_dp*exp(.5772156649015329_dp)/pi
h=2*pi/nx
jcos=0; kernel=0
! Fixed Delta=1; periodic Q(x)=qamp*cos(x), wave number q*xi0=1.
! Hemisphere midpoint quadrature; paired +/- vx give the same g.
do n=0,nw-1
 omega=(2*n+1)*pi*t
 s=sqrt(omega*omega+1)
 do k=1,nmu
  mu=(k-.5_dp)/nmu
  do m=1,nphi
   phi=2*pi*(m-.5_dp)/nphi
   vy=sqrt(1-mu*mu)*cos(phi)
   wgt=1._dp/(nmu*nphi)
   kernel=kernel+2*pi*t*3*vy*vy*wgt/(s*(s*s+(pi*mu/2)**2))
   a=cmplx(1/(omega+s),0,dp)
   do pass=1,8
    do ix=0,nx-1
     x=(ix+.5_dp)*h
     call advance(a,x)
    enddo
   enddo
   do ix=0,nx-1
    forward(ix)=a
    call advance(a,(ix+.5_dp)*h)
   enddo
   b=cmplx(1/(omega+s),0,dp)
   do pass=1,8
    do ix=nx-1,0,-1
     call advance(b,(ix+.5_dp)*h)
    enddo
   enddo
   do ix=nx-1,0,-1
    ! b is at the right edge before the backward cell propagation.
    call advance(b,(ix+.5_dp)*h)
    g=(1-forward(ix)*b)/(1+forward(ix)*b)
    jcos=jcos-2*pi*sqrt(6._dp)*t*wgt*vy*aimag(g)*cos(ix*h)*2/nx
   enddo
  enddo
 enddo
enddo
ref=-pi/sqrt(6._dp)*qamp*kernel
write(*,'(a,es24.16)') 'kernel_linear=',kernel
write(*,'(a,es24.16)') 'kernel_transport=',jcos/(-pi/sqrt(6._dp)*qamp)
write(*,'(a,es24.16)') 'relative_transport_error=',abs(jcos/ref-1)
contains
subroutine advance(v,xx)
 complex(dp),intent(inout)::v
 real(dp),intent(in)::xx
 w=cmplx(omega,pi*vy*qamp*cos(xx)/2,dp)
 root=sqrt(w*w+1)
 z=tanh(root*h/(pi*mu))
 v=(v*(root-w*z)+z)/(root+w*z+v*z)
end subroutine
end program
