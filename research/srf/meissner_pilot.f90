! Bare clean spherical BCS half-space. Sources and limitations: MEISSNER_002.md.
program meissner_pilot
use iso_fortran_env, only: dp=>real64
implicit none
integer :: nx,nmu,nphi,nw,nd,i,j,it,ls,info,evals,arg
integer,allocatable :: piv(:)
real(dp) :: pi,t,kappa,length,h,qs,bulk,lo,hi,omega,total,eps,alpha,norm0,step,started,finished
real(dp),allocatable :: y(:),r(:),rp(:),trial(:),jac(:,:),rhs(:),gap(:),q(:),current(:)
character(64) :: value
pi=acos(-1._dp);t=.2_dp*exp(.5772156649015329_dp)/pi
! Exact clean-limit mapping kappa_GL=kappa0/sqrt(2*Kc), zeta(3) explicit.
kappa=.7_dp*sqrt(14*1.2020569031595942854_dp*pi*pi/(48*exp(2*.5772156649015329_dp)))
nx=32;nmu=8;nphi=8;nw=32;qs=.5_dp;length=8
! nx counts cells; all fields live at nx+1 nodes, including the surface.
do arg=1,6
 call get_command_argument(arg,value)
 if(len_trim(value)==0)cycle
 select case(arg)
 case(1);read(value,*)nx
 case(2);read(value,*)nmu
 case(3);read(value,*)nphi
 case(4);read(value,*)nw
 case(5);read(value,*)qs
 case(6);read(value,*)length
 end select
enddo
if(nx<4.or.min(nmu,nphi,nw)<1.or.length<=0)stop 1
h=length/nx;nd=2*nx-1;evals=0
allocate(y(nd),r(nd),rp(nd),trial(nd),jac(nd,nd),rhs(nd),piv(nd),gap(0:nx),q(0:nx),current(0:nx))
! Independently calibrated uniform gap, 8192 positive frequencies.
lo=.5_dp;hi=1.1_dp
do i=1,60
 bulk=(lo+hi)/2;total=log(.2_dp)
 do j=0,8191
  omega=(2*j+1)*pi*t
  total=total+2*pi*t*(1/omega-1/sqrt(omega*omega+bulk*bulk))
 enddo
 if(total>0)then
  hi=bulk
 else
  lo=bulk
 endif
enddo
y(:nx)=bulk
do i=1,nx-1
 y(nx+i)=qs*(exp(-i*h/kappa)-exp(-length/kappa))/(1-exp(-length/kappa))
enddo
call cpu_time(started)
do it=0,16
 call residual(y,r)
 norm0=maxval(abs(r))
 write(*,'(a,i0,a,es13.5)') 'iteration=',it,' residual=',norm0
 if(norm0<1.e-8_dp)exit
 if(it==16)stop 2
 do j=1,nd
  trial=y;eps=1.e-5_dp*max(1._dp,abs(y(j)))
  trial(j)=trial(j)+eps
  call residual(trial,rp)
  jac(:,j)=(rp-r)/eps
 enddo
 rhs=-r
 call dgesv(nd,1,jac,nd,piv,rhs,nd,info)
 if(info/=0)stop 3
 alpha=1
 do ls=1,12
  trial=y+alpha*rhs
  call residual(trial,rp)
  if(maxval(abs(rp))<norm0)exit
  alpha=alpha/2
 enddo
 if(ls>12)stop 4
 y=trial
enddo
call residual(y,r)
call cpu_time(finished)
write(*,'(a,es24.16)') 'bulk_gap=',bulk
write(*,'(a,es24.16)') 'kappa0=',kappa
write(*,'(a,es24.16)') 'surface_gap=',gap(0)
write(*,'(a,es24.16)') 'surface_field_abs_Bc0=',abs(pi*kappa/sqrt(6._dp)*(-3*q(0)+4*q(1)-q(2))/(2*h))
write(*,'(a,es24.16)') 'final_residual=',maxval(abs(r))
write(*,'(a,es24.16)') 'cpu_seconds=',finished-started
write(*,'(a,i0)') 'residual_evaluations=',evals
write(*,'(a)') 'profile: x gap Q current field_signed'
do i=0,nx
 if(i==0)then
  step=(-3*q(0)+4*q(1)-q(2))/(2*h)
 else if(i==nx)then
  step=(3*q(nx)-4*q(nx-1)+q(nx-2))/(2*h)
 else
  step=(q(i+1)-q(i-1))/(2*h)
 endif
 write(*,'(5(es24.16,1x))') i*h,gap(i),q(i),current(i),pi*kappa/sqrt(6._dp)*step
enddo
contains
subroutine residual(state,result)
 real(dp),intent(in)::state(:)
 real(dp),intent(out)::result(:)
 complex(dp)::incoming(0:nx),outgoing,g,f,ab
 real(dp)::gap_res(0:nx),mu,vy,weight,phi,db,qb,ob
 integer::n,k,m,ix
 evals=evals+1
 gap(:nx-1)=state(:nx);gap(nx)=bulk
 q(0)=qs;q(nx)=0;q(1:nx-1)=state(nx+1:)
 gap_res=0;current=0
 do n=0,nw-1
  ob=(2*n+1)*pi*t
  gap_res=gap_res+2*pi*t*gap/sqrt(ob*ob+bulk*bulk)
  do k=1,nmu
   mu=(k-.5_dp)/nmu
   do m=1,nphi
    phi=2*pi*(m-.5_dp)/nphi
    vy=sqrt(1-mu*mu)*cos(phi);weight=1._dp/(nmu*nphi)
    incoming(nx)=cmplx(bulk/(ob+sqrt(ob*ob+bulk*bulk)),0,dp)
    do ix=nx-1,0,-1
     incoming(ix)=advance(incoming(ix+1),ob,mu,vy,(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2)
    enddo
    ! Specular reflection supplies outgoing amplitude, not a surface gap BC.
    outgoing=incoming(0)
    do ix=0,nx
     ab=outgoing*incoming(ix)
     g=(1-ab)/(1+ab)
     ! Average f over the paired +/- normal velocity directions.
     f=(outgoing+incoming(ix))/(1+ab)
     gap_res(ix)=gap_res(ix)-2*pi*t*weight*real(f,dp)
     current(ix)=current(ix)-2*pi*sqrt(6._dp)*t*weight*vy*aimag(g)
     if(ix<nx)then
      db=(gap(ix)+gap(ix+1))/2;qb=(q(ix)+q(ix+1))/2
      outgoing=advance(outgoing,ob,mu,vy,db,qb)
     endif
    enddo
   enddo
  enddo
 enddo
 ! Bulk-subtracted finite sum equals the renormalized equation as nw -> infinity.
 result(:nx)=gap_res(:nx-1)
 do ix=1,nx-1
  result(nx+ix)=(q(ix-1)-2*q(ix)+q(ix+1))/(h*h)+sqrt(6._dp)/(pi*kappa*kappa)*current(ix)
 enddo
end subroutine
complex(dp) function advance(v,ob,mu,vy,db,qb) result(out)
 complex(dp),intent(in)::v
 real(dp),intent(in)::ob,mu,vy,db,qb
 complex(dp)::w,root,z
 w=cmplx(ob,pi*vy*qb/2,dp);root=sqrt(w*w+db*db)
 z=tanh(root*h/(pi*mu))
 out=(v*(root-w*z)+db*z)/(root+w*z+db*v*z)
end function
end program
