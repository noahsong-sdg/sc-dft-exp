module srf_response
use iso_c_binding, only: c_double,c_int
implicit none
integer,parameter:: dp=c_double
real(dp),parameter:: pi=3.1415926535897932384626433832795_dp
contains
! Gauss-Legendre nodes and normalized weights on the incoming hemisphere.
subroutine mu_quadrature(n,nodes,weights) bind(C)
integer(c_int),value::n
real(dp),intent(out)::nodes(n),weights(n)
real(dp)::z,previous,p0,p1,p2,derivative
integer::i,j,iteration
do i=1,(n+1)/2
 z=cos(pi*(i-.25_dp)/(n+.5_dp))
 do iteration=1,100
  p0=1;p1=z
  do j=2,n
   p2=((2*j-1)*z*p1-(j-1)*p0)/j
   p0=p1;p1=p2
  enddo
  derivative=n*(z*p1-p0)/(z*z-1)
  previous=z;z=z-p1/derivative
  if(abs(z-previous)<4*epsilon(z))exit
 enddo
 ! Recompute the derivative at the final root for its weight.
 p0=1;p1=z
 do j=2,n
  p2=((2*j-1)*z*p1-(j-1)*p0)/j
  p0=p1;p1=p2
 enddo
 derivative=n*(z*p1-p0)/(z*z-1)
 nodes(i)=(1-z)/2;nodes(n+1-i)=(1+z)/2
 weights(i)=1/((1-z*z)*derivative*derivative)
 weights(n+1-i)=weights(i)
enddo
end subroutine
function base(v,d,q,omega,mu,vy,h) result(out)
complex(dp),intent(in)::v
real(dp),intent(in)::d,q,omega,mu,vy,h
complex(dp)::out,w,s,e,z
w=cmplx(omega,pi*vy*q/2,dp);s=sqrt(w*w+d*d)
e=exp(-2*s*h/(pi*mu));z=(1-e)/(1+e)
out=(v*(s-w*z)+d*z)/(s+w*z+d*v*z)
end function
! Exact variational flow of the constant-cell Riccati map, including ky rotation.
subroutine cell(v,d,q,omega,mu,vy,h,k,sgn,rot,out,transfer,source)
complex(dp),intent(in)::v
real(dp),intent(in)::d,q,omega,mu,vy,h,k,sgn,rot
complex(dp),intent(out)::out,transfer(2,2),source(2,3)
complex(dp)::w,s,z,e,den,ap,am,bp,bm,ep(3),pq(3),ip(3),im(3),ic(3),is(3),r,cv,sv,cd,sd
real(dp)::beta
w=cmplx(omega,pi*vy*q/2,dp);s=sqrt(w*w+d*d);r=s/(pi*mu)
e=exp(-2*r*h);z=(1-e)/(1+e);out=(v*(s-w*z)+d*z)/(s+w*z+d*v*z)
e=exp(-2*r*h)
ap=(v+(d-w*v)/s)/2;am=(v-(d-w*v)/s)/2
bp=(1+(w+d*v)/s)/2;bm=(1-(w+d*v)/s)/2
den=(bp+bm*e)**2
beta=rot*k*vy/mu
ip=integrals(r,h,beta);im=integrals(r,h,-beta)
ic=(ip+im)/2;is=(ip-im)/cmplx(0,2,dp)
ep=[bp*bp-ap*ap,2*(bp*bm-ap*am),bm*bm-am*am]
pq=[ap*bp,ap*bm+am*bp,am*bm]
cd=sum(ep*ic)/(pi*mu*den);sd=sum(ep*is)/(pi*mu*den)
cv=sum(pq*ic)/den;sv=sum(pq*is)/den
source(:,1)=[cd,sd]
source(:,2)=cmplx(0,-vy/mu,dp)*[cv,sv]
source(:,3)=cmplx(0,-sgn,dp)*[-sv,cv]
transfer=e/den*reshape([cos(beta*h),sin(beta*h),-sin(beta*h),cos(beta*h)],[2,2])
end subroutine
function integrals(r,h,beta) result(v)
complex(dp),intent(in)::r
real(dp),intent(in)::h,beta
complex(dp)::v(3),ib,e
ib=cmplx(0,beta,dp);e=exp(-2*r*h)
v(1)=(1-exp((-2*r+ib)*h))/(2*r-ib)
if(abs(beta*h)<1.e-5_dp)then
 v(2)=e*h*(1+ib*h/2+(ib*h)**2/6+(ib*h)**3/24)
else
 v(2)=e*(exp(ib*h)-1)/ib
endif
v(3)=e*exp(ib*h)*(1-exp((-2*r-ib)*h))/(2*r+ib)
end function
subroutine add_source(v,s,ix,n)
integer,intent(in)::ix,n
complex(dp),intent(in)::s(2,3)
complex(dp),intent(inout)::v(:,:)
integer::j
! Columns ordered gap, normal momentum, tangential momentum; both cell endpoints.
do j=ix,ix+1
 v(:,j+1)=v(:,j+1)+s(:,1)/2
 v(:,2*(n+1)+j+1)=v(:,2*(n+1)+j+1)+s(:,2)/2
 v(:,n+1+j+1)=v(:,n+1+j+1)+s(:,3)/2
enddo
end subroutine
! Stable trajectory averages and full tangent matrices; no finite-difference columns.
subroutine response(n,nmu,nphi,nw,tr,length,film,wave,bulk,gap,q,x,rg,jy,jg,jx,jyy,phase,status) bind(C)
integer(c_int),value::n,nmu,nphi,nw,film
real(dp),value::tr,length,wave,bulk
real(dp),intent(in)::gap(0:n),q(0:n),x(0:n)
real(dp),intent(out)::rg(0:n),jy(0:n),jg(0:n,3*(n+1)),jx(0:n,3*(n+1)), &
 jyy(0:n,3*(n+1)),phase(0:n,3*(n+1))
integer(c_int),intent(out)::status
complex(dp)::incoming(0:n),outgoing(0:n),ia(2,3*(n+1),0:n),ib(2,3*(n+1),0:n)
complex(dp)::oa(2,3*(n+1)),ob(2,3*(n+1)),ta(2,2),tb(2,2),sa(2,3),sb(2,3)
complex(dp)::pa(2,2),pb(2,2),ident(2,2),a_seed(2,3*(n+1)),b_seed(2,3*(n+1))
complex(dp)::dummy,v,old,ab,g,fc,df(2,3*(n+1)),dg(2,3*(n+1)),dx(3*(n+1))
real(dp)::t,h,om,mu,vy,phi,weight,dc,qc,factor,mu_nodes(nmu),mu_weights(nmu)
integer::iw,im,ip,ix,repeat,j,nn
status=0;nn=n+1;h=length/n;t=tr*exp(.5772156649015329_dp)/pi
rg=0;jy=0;jg=0;jx=0;jyy=0;phase=0
call mu_quadrature(nmu,mu_nodes,mu_weights)
ident=0;ident(1,1)=1;ident(2,2)=1
do iw=0,nw-1
 om=(2*iw+1)*pi*t;factor=2*pi*t
 rg=rg+factor*gap/sqrt(om*om+bulk*bulk)
 do ix=0,n
  jg(ix,ix+1)=jg(ix,ix+1)+factor/sqrt(om*om+bulk*bulk)
 enddo
 do im=1,nmu
  mu=mu_nodes(im)
  do ip=1,nphi
   phi=2*pi*(ip-.5_dp)/nphi;vy=sqrt(1-mu*mu)*cos(phi);weight=mu_weights(im)/nphi
   v=cmplx(bulk/(om+sqrt(om*om+bulk*bulk)),0,dp)
   if(film/=0)then
    ! Positive Matsubara frequencies make the reflected round trip contractive.
    do repeat=1,128
     old=v
     do ix=0,n-1
     h=x(ix+1)-x(ix)
      v=base(v,(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2,om,mu,vy,h)
     enddo
     do ix=n-1,0,-1
     h=x(ix+1)-x(ix)
      v=base(v,(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2,om,mu,vy,h)
     enddo
     if(abs(v-old)<1.e-13_dp)exit
    enddo
    if(repeat>128)then
     status=1;return
    endif
    outgoing(0)=v
    do ix=0,n-1
     h=x(ix+1)-x(ix)
     outgoing(ix+1)=base(outgoing(ix),(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2,om,mu,vy,h)
    enddo
    v=outgoing(n)
   endif
   incoming(n)=v
   do ix=n-1,0,-1
     h=x(ix+1)-x(ix)
    incoming(ix)=base(incoming(ix+1),(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2,om,mu,vy,h)
   enddo
   outgoing(0)=incoming(0)
   do ix=0,n-1
     h=x(ix+1)-x(ix)
    outgoing(ix+1)=base(outgoing(ix),(gap(ix)+gap(ix+1))/2,(q(ix)+q(ix+1))/2,om,mu,vy,h)
   enddo
   a_seed=0;b_seed=0
   if(film/=0)then
    ! Solve reflected tangent round trip exactly (two harmonics, many RHS).
    oa=0;ob=0;pa=ident;pb=ident
    do repeat=1,2
     do j=0,n-1
      ix=j
      if(repeat==2)ix=n-1-j
      h=x(ix+1)-x(ix)
      v=outgoing(ix)
      if(repeat==2)v=incoming(ix+1)
      dc=(gap(ix)+gap(ix+1))/2;qc=(q(ix)+q(ix+1))/2
      call cell(v,dc,qc,om,mu,vy,h,wave,real(3-2*repeat,dp),1._dp,dummy,ta,sa)
      call cell(v,dc,qc,om,mu,vy,h,wave,real(2*repeat-3,dp),-1._dp,dummy,tb,sb)
      oa=matmul(ta,oa);ob=matmul(tb,ob)
      call add_source(oa,sa,ix,n);call add_source(ob,sb,ix,n)
      pa=matmul(ta,pa);pb=matmul(tb,pb)
     enddo
    enddo
    call solve_two(ident-pa,oa,a_seed);call solve_two(ident-pb,ob,b_seed)
    oa=a_seed;ob=b_seed
    do ix=0,n-1
     h=x(ix+1)-x(ix)
     dc=(gap(ix)+gap(ix+1))/2;qc=(q(ix)+q(ix+1))/2
     call cell(outgoing(ix),dc,qc,om,mu,vy,h,wave,1._dp,1._dp,dummy,ta,sa)
     call cell(outgoing(ix),dc,qc,om,mu,vy,h,wave,-1._dp,-1._dp,dummy,tb,sb)
     oa=matmul(ta,oa);ob=matmul(tb,ob)
     call add_source(oa,sa,ix,n);call add_source(ob,sb,ix,n)
    enddo
    a_seed=oa;b_seed=ob
   endif
   ia(:,:,n)=a_seed;ib(:,:,n)=b_seed
   do ix=n-1,0,-1
     h=x(ix+1)-x(ix)
    dc=(gap(ix)+gap(ix+1))/2;qc=(q(ix)+q(ix+1))/2
    call cell(incoming(ix+1),dc,qc,om,mu,vy,h,wave,-1._dp,1._dp,dummy,ta,sa)
    call cell(incoming(ix+1),dc,qc,om,mu,vy,h,wave,1._dp,-1._dp,dummy,tb,sb)
    ia(:,:,ix)=matmul(ta,ia(:,:,ix+1));ib(:,:,ix)=matmul(tb,ib(:,:,ix+1))
    call add_source(ia(:,:,ix),sa,ix,n);call add_source(ib(:,:,ix),sb,ix,n)
   enddo
   oa=ia(:,:,0);ob=ib(:,:,0)
   do ix=0,n
    ab=outgoing(ix)*incoming(ix);g=(1-ab)/(1+ab)
    fc=(outgoing(ix)+incoming(ix))/(1+ab)
    rg(ix)=rg(ix)-factor*weight*real(fc,dp)
    jy(ix)=jy(ix)-factor*sqrt(6._dp)*weight*vy*aimag(g)
    df=(oa+ia(:,:,ix)-outgoing(ix)**2*ib(:,:,ix)-incoming(ix)**2*ob)/(1+ab)**2
    dg=-(incoming(ix)*oa+outgoing(ix)*ib(:,:,ix)+outgoing(ix)*ia(:,:,ix)+incoming(ix)*ob)/(1+ab)**2
    dx=-mu*(incoming(ix)*oa(2,:)+outgoing(ix)*ib(2,:,ix) &
      -outgoing(ix)*ia(2,:,ix)-incoming(ix)*ob(2,:))/(1+ab)**2
    jg(ix,:)=jg(ix,:)-factor*weight*real(df(1,:),dp)
    phase(ix,:)=phase(ix,:)-factor*weight*aimag(df(2,:))
    jyy(ix,:)=jyy(ix,:)-factor*sqrt(6._dp)*weight*vy*aimag(dg(1,:))
    jx(ix,:)=jx(ix,:)-factor*sqrt(6._dp)*weight*aimag(dx)
    if(ix==n)exit
    h=x(ix+1)-x(ix)
    dc=(gap(ix)+gap(ix+1))/2;qc=(q(ix)+q(ix+1))/2
    call cell(outgoing(ix),dc,qc,om,mu,vy,h,wave,1._dp,1._dp,dummy,ta,sa)
    call cell(outgoing(ix),dc,qc,om,mu,vy,h,wave,-1._dp,-1._dp,dummy,tb,sb)
    oa=matmul(ta,oa);ob=matmul(tb,ob)
    call add_source(oa,sa,ix,n);call add_source(ob,sb,ix,n)
   enddo
  enddo
 enddo
enddo
end subroutine
subroutine solve_two(a,b,x)
complex(dp),intent(in)::a(2,2),b(:,:)
complex(dp),intent(out)::x(:,:)
complex(dp)::det
det=a(1,1)*a(2,2)-a(1,2)*a(2,1)
x(1,:)=(a(2,2)*b(1,:)-a(1,2)*b(2,:))/det
x(2,:)=(-a(2,1)*b(1,:)+a(1,1)*b(2,:))/det
end subroutine
subroutine probe(values,output) bind(C)
real(dp),intent(in)::values(11)
real(dp),intent(out)::output(22)
complex(dp)::v,out,t(2,2),s(2,3),packed(11)
v=cmplx(values(1),values(2),dp)
call cell(v,values(3),values(4),values(5),values(6),values(7),values(8), &
 values(9),values(10),values(11),out,t,s)
packed=[out,reshape(t,[4]),reshape(s,[6])]
output=transfer(packed,output)
end subroutine
subroutine signature(n,a,sign,logabs,status) bind(C)
integer(c_int),value::n
real(dp),intent(inout)::a(n,n)
integer(c_int),intent(out)::sign,status
real(dp),intent(out)::logabs
integer::piv(n),i,info
call dgetrf(n,n,a,n,piv,info)
status=info;sign=1;logabs=0
if(info/=0)then
 sign=0;logabs=-huge(1._dp);return
endif
do i=1,n
 if(piv(i)/=i)sign=-sign
 if(a(i,i)<0)sign=-sign
 logabs=logabs+log(abs(a(i,i)))
enddo
end subroutine
end module
