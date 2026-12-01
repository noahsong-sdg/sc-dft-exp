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
! Born rate gamma = hbar/(2 tau_imp Delta0) = pi xi0/(2 ell).
! Three Nambu self-energies, each with cosine/sine harmonics. Their
! frequency-local implicit derivative is solved, never frozen in the tangent.
subroutine born_cell(v,d,w,mu,h,k,vy,rot,transfer,source)
complex(dp),intent(in)::v,w
real(dp),intent(in)::d,mu,h,k,vy,rot
complex(dp),intent(out)::transfer(2,2),source(2,6)
complex(dp)::s,r,e,ap,am,bp,bm,den,ip(3),im(3),ic(3),is(3),poly(3,3),c,z
real(dp)::beta
integer::j
s=sqrt(w*w+d*d);r=s/(pi*mu);e=exp(-2*r*h)
ap=(v+(d-w*v)/s)/2;am=(v-(d-w*v)/s)/2
bp=(1+(w+d*v)/s)/2;bm=(1-(w+d*v)/s)/2;den=(bp+bm*e)**2
beta=rot*k*vy/mu;ip=integrals(r,h,beta);im=integrals(r,h,-beta)
ic=(ip+im)/2;is=(ip-im)/cmplx(0,2,dp)
poly(:,1)=-2*[ap*bp,ap*bm+am*bp,am*bm]
poly(:,2)=[bp*bp,2*bp*bm,bm*bm]
poly(:,3)=-[ap*ap,2*ap*am,am*am]
do j=1,3
 c=sum(poly(:,j)*ic)/(pi*mu*den);z=sum(poly(:,j)*is)/(pi*mu*den)
 source(:,j)=[c,z];source(:,j+3)=[-z,c]
enddo
transfer=e/den*reshape([cos(beta*h),sin(beta*h),-sin(beta*h),cos(beta*h)],[2,2])
end subroutine
subroutine born_step(n,ix,v,gap,q,x,omega,sigma,mu,vy,wave,sgn,rot,conjugate,ta,source)
integer,intent(in)::n,ix
complex(dp),intent(in)::v
real(dp),intent(in)::gap(0:n),q(0:n),x(0:n),omega,sigma(2,0:n),mu,vy,wave,sgn,rot
logical,intent(in)::conjugate
complex(dp),intent(out)::ta(2,2),source(2,9*(n+1))
complex(dp)::local(2,6),w
real(dp)::d
integer::j,node,nn,order(6)
nn=n+1;d=(gap(ix)+gap(ix+1)+sigma(2,ix)+sigma(2,ix+1))/2
w=cmplx(omega+(sigma(1,ix)+sigma(1,ix+1))/2,pi*vy*(q(ix)+q(ix+1))/4,dp)
call born_cell(v,d,w,mu,x(ix+1)-x(ix),wave,vy,rot,ta,local)
order=[1,2,3,4,5,6]
if(conjugate)order=[1,3,2,4,6,5]
source=0
do node=ix,ix+1
 do j=1,6
  source(:,(j-1)*nn+node+1)=local(:,order(j))/2
 enddo
 source(:,6*nn+node+1)=(local(:,2)+local(:,3))/2
 source(:,7*nn+node+1)=local(:,4)*cmplx(0,pi*sgn*mu/4,dp)
 source(:,8*nn+node+1)=local(:,1)*cmplx(0,pi*vy/4,dp)
enddo
end subroutine
! Pointwise collision solve; the clean-flow defect retains the exact clean map.
subroutine born_boundary(n,film,a)
integer,intent(in)::n,film
complex(dp),intent(inout)::a(:,:)
integer::h,nn,m,row
nn=n+1;m=2*nn
do h=0,size(a,1)/m-1
 row=h*m+1;a(row,:)=0;a(row,row)=1;a(row,row+nn)=-1
 row=(h+1)*m;a(row,:)=0;a(row,row)=1
 if(film/=0)a(row,h*m+nn)=-1
enddo
end subroutine
subroutine born_collocation(n,film,omega,gap,q,x,sigma,mu,vy,wave,full,v0,ca,cb,v,da,db,status)
integer,intent(in)::n,film
logical,intent(in)::full
real(dp),intent(in)::omega,gap(0:n),q(0:n),x(0:n),sigma(2,0:n),mu,vy,wave
complex(dp),intent(in)::v0(0:n,2),ca(2,9*(n+1),0:n,2),cb(2,9*(n+1),0:n,2)
complex(dp),intent(out)::v(0:n,2),da(2,9*(n+1),0:n,2),db(2,9*(n+1),0:n,2)
integer,intent(out)::status
complex(dp)::stream(2*(n+1),2*(n+1)),a(2*(n+1),2*(n+1)),step(2*(n+1),1), &
 res(2*(n+1)),f0(0:n,2),w(0:n),w0(0:n),local(0:n),trial(0:n,2), &
 op(4*(n+1),4*(n+1)),op0(4*(n+1),4*(n+1)),rhs(4*(n+1),9*(n+1)), &
 rhs0(4*(n+1),9*(n+1)),clean(4*(n+1),9*(n+1)),vv
real(dp)::d(0:n),norm,oldnorm,derivative,sgn,rot
integer::nn,m,i,j,l,b,c,dir,h,row,col,iteration,backtrack,info,species,piv(4*(n+1))
nn=n+1;m=2*nn;status=0;stream=0;backtrack=0
! The same second-order nodal derivative used by the Maxwell assembly.
do i=0,n
 l=max(0,min(i-1,n-2))
 do j=l,l+2
  b=l+mod(j-l+1,3);c=l+mod(j-l+2,3)
  derivative=(2*x(i)-x(b)-x(c))/((x(j)-x(b))*(x(j)-x(c)))
  stream(i+1,j+1)=pi*mu*derivative;stream(nn+i+1,nn+j+1)=-pi*mu*derivative
 enddo
enddo
d=gap+sigma(2,:);w0=cmplx(omega,pi*vy*q/2,dp);w=w0+sigma(1,:)
local=d/(w+sqrt(w*w+d*d))-gap/(w0+sqrt(w0*w0+gap*gap))
do dir=1,2
 v(:,dir)=v0(:,dir)+local;f0(:,dir)=gap*(1-v0(:,dir)**2)-2*w0*v0(:,dir)
enddo
do iteration=1,20
 res=matmul(stream,reshape(v-v0,[m]))-reshape(spread(d,2,2)*(1-v*v)-2*spread(w,2,2)*v-f0,[m])
 res(1)=v(0,1)-v(0,2);res(m)=v(n,2)-v0(n,2)
 if(film/=0)res(m)=v(n,2)-v(n,1)
 norm=maxval(abs(res))
 if(norm<2.e-13_dp*(1+maxval(abs(w))+maxval(abs(d))))exit
 a=stream
 do dir=1,2
  do i=0,n
   row=(dir-1)*nn+i+1;a(row,row)=a(row,row)+2*w(i)+2*d(i)*v(i,dir)
  enddo
 enddo
 call born_boundary(n,film,a);step(:,1)=-res
 call zgesv(m,1,a,m,piv,step,m,info)
 if(info/=0)then
  status=7;return
 endif
 oldnorm=norm
 do backtrack=0,12
  trial=v+reshape(step(:,1),[nn,2])/2**backtrack
  res=matmul(stream,reshape(trial-v0,[m])) &
   -reshape(spread(d,2,2)*(1-trial*trial)-2*spread(w,2,2)*trial-f0,[m])
  res(1)=trial(0,1)-trial(0,2);res(m)=trial(n,2)-v0(n,2)
  if(film/=0)res(m)=trial(n,2)-trial(n,1)
  if(maxval(abs(res))<oldnorm)exit
 enddo
 if(backtrack>12)exit
 v=trial
enddo
if(iteration>20.or.backtrack>12)then
 status=7;return
endif
! Background Newton needs only the real normal/anomalous collision channels.
if(.not.full)then
 op=0;rhs=0;da=0;db=0;op(:m,:m)=stream
 do dir=1,2
  do i=0,n
   row=(dir-1)*nn+i+1;vv=v(i,dir)
   op(row,row)=op(row,row)+2*w(i)+2*d(i)*vv
   rhs(row,i+1)=-2*vv;rhs(row,nn+i+1)=1-vv*vv
  enddo
 enddo
 call born_boundary(n,film,op);rhs(1,:)=0;rhs(m,:)=0
 call zgesv(m,2*nn,op,2*m,piv,rhs,2*m,info)
 if(info/=0)then
  status=7;return
 endif
 do dir=1,2
  do i=0,n
   row=(dir-1)*nn+i+1;da(1,:2*nn,i,dir)=rhs(row,:2*nn)
  enddo
 enddo
 db=da;return
endif
do species=1,2
 rot=real(3-2*species,dp);op=0;op0=0;rhs=0;rhs0=0;clean=0
 do h=0,1
  op(h*m+1:(h+1)*m,h*m+1:(h+1)*m)=stream
  op0(h*m+1:(h+1)*m,h*m+1:(h+1)*m)=stream
  do dir=1,2
   sgn=rot*real(3-2*dir,dp)
   do i=0,n
    row=h*m+(dir-1)*nn+i+1;col=mod(h+1,2)*m+(dir-1)*nn+i+1;vv=v(i,dir)
    op(row,row)=op(row,row)+2*w(i)+2*d(i)*vv
    op0(row,row)=op0(row,row)+2*w0(i)+2*gap(i)*v0(i,dir)
    op(row,col)=real(1-2*h,dp)*pi*rot*wave*vy;op0(row,col)=op(row,col)
    rhs(row,h*3*nn+i+1)=-2*vv
    if(species==1)then
     rhs(row,(h*3+1)*nn+i+1)=1;rhs(row,(h*3+2)*nn+i+1)=-vv*vv
    else
     rhs(row,(h*3+2)*nn+i+1)=1;rhs(row,(h*3+1)*nn+i+1)=-vv*vv
    endif
    if(h==0)then
     rhs(row,6*nn+i+1)=1-vv*vv;rhs0(row,6*nn+i+1)=1-v0(i,dir)**2
     rhs(row,8*nn+i+1)=cmplx(0,-pi*vy,dp)*vv
     rhs0(row,8*nn+i+1)=cmplx(0,-pi*vy,dp)*v0(i,dir)
    else
     rhs(row,7*nn+i+1)=cmplx(0,-pi*sgn*mu,dp)*vv
     rhs0(row,7*nn+i+1)=cmplx(0,-pi*sgn*mu,dp)*v0(i,dir)
    endif
    if(species==1)clean(row,:)=ca(h+1,:,i,dir)
    if(species==2)clean(row,:)=cb(h+1,:,i,dir)
   enddo
  enddo
 enddo
 clean(:,:6*nn)=0;rhs=rhs-rhs0+matmul(op0,clean)
 call born_boundary(n,film,op)
 do h=0,1
  rhs(h*m+1,:)=0;rhs((h+1)*m,:)=0
 enddo
 call zgesv(2*m,9*nn,op,2*m,piv,rhs,2*m,info)
 if(info/=0)then
  status=7;return
 endif
 do h=0,1
  do dir=1,2
   do i=0,n
    row=h*m+(dir-1)*nn+i+1
    if(species==1)da(h+1,:,i,dir)=rhs(row,:)
    if(species==2)db(h+1,:,i,dir)=rhs(row,:)
   enddo
  enddo
 enddo
enddo
end subroutine
subroutine born_frequency(n,nmu,nphi,film,wave,omega,bulk,gap,q,x,sigma,av,current,jac,jnormal,jcurrent,status,full)
integer,intent(in)::n,nmu,nphi,film
logical,intent(in)::full
real(dp),intent(in)::wave,omega,bulk,gap(0:n),q(0:n),x(0:n),sigma(2,0:n)
complex(dp),intent(out)::av(3,0:n),jac(6*(n+1),9*(n+1)), &
 jnormal(0:n,9*(n+1)),jcurrent(0:n,9*(n+1))
real(dp),intent(out)::current(0:n)
integer,intent(out)::status
complex(dp)::v0(0:n,2),vnew(0:n,2),ca(2,9*(n+1),0:n,2),cb(2,9*(n+1),0:n,2), &
 da(2,9*(n+1),0:n,2),dborn(2,9*(n+1),0:n,2)
complex(dp)::incoming(0:n),outgoing(0:n),ia(2,9*(n+1),0:n),ib(2,9*(n+1),0:n)
complex(dp)::oa(2,9*(n+1)),ob(2,9*(n+1)),sa(2,9*(n+1)),sb(2,9*(n+1)), &
 a_seed(2,9*(n+1)),b_seed(2,9*(n+1)),ta(2,2),tb(2,2),pa(2,2),pb(2,2),ident(2,2)
complex(dp)::v,old,ab,g,den,df(2,9*(n+1)),db(2,9*(n+1)),dg(2,9*(n+1)),dx(9*(n+1))
real(dp)::zero(2,0:n),nodes(nmu),weights(nmu),mu,vy,phi,weight,h,d,om
integer::im,ip,ix,j,repeat,nn,harm
status=0;zero=0;nn=n+1;av=0;current=0;jac=0;jnormal=0;jcurrent=0
ident=0;ident(1,1)=1;ident(2,2)=1
call mu_quadrature(nmu,nodes,weights)
do im=1,nmu
 mu=nodes(im)
 do ip=1,nphi
  phi=2*pi*(ip-.5_dp)/nphi;vy=sqrt(1-mu*mu)*cos(phi);weight=weights(im)/nphi
  v=cmplx(bulk/(omega+sqrt(omega*omega+bulk*bulk)),0,dp)
  if(film/=0)then
   do repeat=1,128
    old=v
    do j=0,2*n-1
     ix=j
     if(j>=n)ix=2*n-1-j
     h=x(ix+1)-x(ix);d=(gap(ix)+gap(ix+1))/2
     om=omega
     v=base(v,d,(q(ix)+q(ix+1))/2,om,mu,vy,h)
    enddo
    if(abs(v-old)<1.e-13_dp)exit
   enddo
   if(repeat>128)then
    status=1;return
   endif
   outgoing(0)=v
   do ix=0,n-1
    d=(gap(ix)+gap(ix+1))/2;om=omega
    outgoing(ix+1)=base(outgoing(ix),d,(q(ix)+q(ix+1))/2,om,mu,vy,x(ix+1)-x(ix))
   enddo
   v=outgoing(n)
  endif
  incoming(n)=v
  do ix=n-1,0,-1
   d=(gap(ix)+gap(ix+1))/2;om=omega
   incoming(ix)=base(incoming(ix+1),d,(q(ix)+q(ix+1))/2,om,mu,vy,x(ix+1)-x(ix))
  enddo
  outgoing(0)=incoming(0)
  do ix=0,n-1
   d=(gap(ix)+gap(ix+1))/2;om=omega
   outgoing(ix+1)=base(outgoing(ix),d,(q(ix)+q(ix+1))/2,om,mu,vy,x(ix+1)-x(ix))
  enddo
  ca=0;cb=0
  if(full)then
  a_seed=0;b_seed=0
  if(film/=0)then
   oa=0;ob=0;pa=ident;pb=ident
   do repeat=1,2
    do j=0,n-1
     ix=j;v=outgoing(ix)
     if(repeat==2)then
      ix=n-1-j;v=incoming(ix+1)
     endif
     call born_step(n,ix,v,gap,q,x,omega,zero,mu,vy,wave, &
      real(3-2*repeat,dp),1._dp,.false.,ta,sa)
     call born_step(n,ix,v,gap,q,x,omega,zero,mu,vy,wave, &
      real(2*repeat-3,dp),-1._dp,.true.,tb,sb)
     oa=matmul(ta,oa)+sa;ob=matmul(tb,ob)+sb;pa=matmul(ta,pa);pb=matmul(tb,pb)
    enddo
   enddo
   call solve_two(ident-pa,oa,a_seed);call solve_two(ident-pb,ob,b_seed)
   oa=a_seed;ob=b_seed
   do ix=0,n-1
    call born_step(n,ix,outgoing(ix),gap,q,x,omega,zero,mu,vy,wave,1._dp,1._dp,.false.,ta,sa)
    call born_step(n,ix,outgoing(ix),gap,q,x,omega,zero,mu,vy,wave,-1._dp,-1._dp,.true.,tb,sb)
    oa=matmul(ta,oa)+sa;ob=matmul(tb,ob)+sb
   enddo
   a_seed=oa;b_seed=ob
  endif
  ia(:,:,n)=a_seed;ib(:,:,n)=b_seed
  do ix=n-1,0,-1
   call born_step(n,ix,incoming(ix+1),gap,q,x,omega,zero,mu,vy,wave,-1._dp,1._dp,.false.,ta,sa)
   call born_step(n,ix,incoming(ix+1),gap,q,x,omega,zero,mu,vy,wave,1._dp,-1._dp,.true.,tb,sb)
   ia(:,:,ix)=matmul(ta,ia(:,:,ix+1))+sa;ib(:,:,ix)=matmul(tb,ib(:,:,ix+1))+sb
  enddo
  oa=ia(:,:,0);ob=ib(:,:,0)
  do ix=0,n
   ca(:,:,ix,1)=oa;ca(:,:,ix,2)=ia(:,:,ix);cb(:,:,ix,1)=ob;cb(:,:,ix,2)=ib(:,:,ix)
   if(ix==n)exit
   call born_step(n,ix,outgoing(ix),gap,q,x,omega,zero,mu,vy,wave,1._dp,1._dp,.false.,ta,sa)
   call born_step(n,ix,outgoing(ix),gap,q,x,omega,zero,mu,vy,wave,-1._dp,-1._dp,.true.,tb,sb)
   oa=matmul(ta,oa)+sa;ob=matmul(tb,ob)+sb
  enddo
  endif
  v0(:,1)=outgoing;v0(:,2)=incoming
  call born_collocation(n,film,omega,gap,q,x,sigma,mu,vy,wave,full,v0,ca,cb,vnew,da,dborn,status)
  if(status/=0)return
  outgoing=vnew(:,1);incoming=vnew(:,2);ia=da(:,:,:,2);ib=dborn(:,:,:,2)
  do ix=0,n
   oa=da(:,:,ix,1);ob=dborn(:,:,ix,1)
   ab=outgoing(ix)*incoming(ix);den=(1+ab)**2;g=(1-ab)/(1+ab)
   av(1,ix)=av(1,ix)+weight*g
   av(2:3,ix)=av(2:3,ix)+weight*(outgoing(ix)+incoming(ix))/(1+ab)
   current(ix)=current(ix)-sqrt(6._dp)*weight*vy*aimag(g)
   df=(oa+ia(:,:,ix)-outgoing(ix)**2*ib(:,:,ix)-incoming(ix)**2*ob)/den
   db=(ob+ib(:,:,ix)-incoming(ix)**2*oa-outgoing(ix)**2*ia(:,:,ix))/den
   dg=-(incoming(ix)*oa+outgoing(ix)*ib(:,:,ix)+outgoing(ix)*ia(:,:,ix)+incoming(ix)*ob)/den
   do harm=1,2
    jac((harm-1)*3*nn+ix+1,:)=jac((harm-1)*3*nn+ix+1,:)+weight*dg(harm,:)
    jac(((harm-1)*3+1)*nn+ix+1,:)=jac(((harm-1)*3+1)*nn+ix+1,:)+weight*df(harm,:)
    jac(((harm-1)*3+2)*nn+ix+1,:)=jac(((harm-1)*3+2)*nn+ix+1,:)+weight*db(harm,:)
   enddo
   dx=-mu*(incoming(ix)*oa(2,:)+outgoing(ix)*ib(2,:,ix) &
    -outgoing(ix)*ia(2,:,ix)-incoming(ix)*ob(2,:))/den
   jnormal(ix,:)=jnormal(ix,:)-sqrt(6._dp)*weight*dx
   jcurrent(ix,:)=jcurrent(ix,:)-sqrt(6._dp)*weight*vy*dg(1,:)
  enddo
 enddo
enddo
end subroutine
subroutine response_born(n,nmu,nphi,nw,tr,length,film,wave,bulk,gamma,gap,q,x,rg,jy,jg,jx,jyy,phase,status) bind(C)
integer(c_int),value::n,nmu,nphi,nw,film
real(dp),value::tr,length,wave,bulk,gamma
real(dp),intent(in)::gap(0:n),q(0:n),x(0:n)
real(dp),intent(out)::rg(0:n),jy(0:n),jg(0:n,3*(n+1)),jx(0:n,3*(n+1)), &
 jyy(0:n,3*(n+1)),phase(0:n,3*(n+1))
integer(c_int),intent(out)::status
real(dp)::sigma(2,0:n),trial(2,0:n),res(2*(n+1)),rhs(2*(n+1)),a(2*(n+1),2*(n+1)), &
 cur(0:n),factor,om,norm,oldnorm,seed_scale
complex(dp)::av(3,0:n),jac(6*(n+1),9*(n+1)),jn(0:n,9*(n+1)),jc(0:n,9*(n+1)), &
 z(6*(n+1),6*(n+1)),ds(6*(n+1),3*(n+1)),total(6*(n+1),3*(n+1))
integer::nn,iw,iteration,backtrack,i,j,info,piv(6*(n+1))
if(gamma<0)then
 status=2;return
endif
if(gamma<=0._dp)then
 call response(n,nmu,nphi,nw,tr,length,film,wave,bulk,gap,q,x,rg,jy,jg,jx,jyy,phase,status)
 return
endif
status=0
nn=n+1;factor=2*tr*exp(.5772156649015329_dp)
rg=0;jy=0;jg=0;jx=0;jyy=0;phase=0
! Seed low frequencies from the neighboring converged high-frequency state.
do iw=nw-1,0,-1
 om=(iw+.5_dp)*factor
 if(iw==nw-1)then
  sigma(1,:)=gamma*om/sqrt(om*om+bulk*bulk)
  sigma(2,:)=gamma*gap/sqrt(om*om+bulk*bulk)
 else
  seed_scale=sqrt(((om+factor)**2+bulk*bulk)/(om*om+bulk*bulk))
  sigma(1,:)=sigma(1,:)*seed_scale*om/(om+factor)
  sigma(2,:)=sigma(2,:)*seed_scale
 endif
 do iteration=1,30
  call born_frequency(n,nmu,nphi,film,0._dp,om,bulk,gap,q,x,sigma,av,cur,jac,jn,jc,status,.false.)
  if(status/=0)return
  res=[sigma(1,:)-gamma*real(av(1,:),dp),sigma(2,:)-gamma*real(av(2,:),dp)]
  norm=maxval(abs(res))
  if(norm<2.e-12_dp*(1+gamma))exit
  do i=1,nn
   do j=1,nn
    a(i,j)=-gamma*real(jac(i,j),dp)
    a(i,nn+j)=-gamma*real(jac(i,nn+j)+jac(i,2*nn+j),dp)
    a(nn+i,j)=-gamma*real(jac(nn+i,j),dp)
    a(nn+i,nn+j)=-gamma*real(jac(nn+i,nn+j)+jac(nn+i,2*nn+j),dp)
   enddo
  enddo
  do i=1,2*nn
   a(i,i)=a(i,i)+1
  enddo
  rhs=-res;call dgesv(2*nn,1,a,2*nn,piv,rhs,2*nn,info)
  if(info/=0)then
   status=3;return
  endif
  oldnorm=norm
  do backtrack=0,12
   trial(1,:)=sigma(1,:)+rhs(:nn)/2**backtrack
   trial(2,:)=sigma(2,:)+rhs(nn+1:)/2**backtrack
   if(minval(om+trial(1,:))<=0)cycle
   call born_frequency(n,nmu,nphi,film,0._dp,om,bulk,gap,q,x,trial,av,cur,jac,jn,jc,status,.false.)
   if(status/=0)return
   res=[trial(1,:)-gamma*real(av(1,:),dp),trial(2,:)-gamma*real(av(2,:),dp)]
   if(maxval(abs(res))<oldnorm)exit
  enddo
  if(backtrack>12)then
   status=4;return
  endif
  sigma=trial
 enddo
 if(iteration>30)then
  status=5;return
 endif
 call born_frequency(n,nmu,nphi,film,wave,om,bulk,gap,q,x,sigma,av,cur,jac,jn,jc,status,.true.)
 if(status/=0)return
 z=-gamma*jac(:,:6*nn)
 do i=1,6*nn
  z(i,i)=z(i,i)+1
 enddo
 ds=gamma*jac(:,6*nn+1:)
 call zgesv(6*nn,3*nn,z,6*nn,piv,ds,6*nn,info)
 if(info/=0)then
  status=6;return
 endif
 total=jac(:,6*nn+1:)+matmul(jac(:,:6*nn),ds)
 rg=rg+factor*(gap/sqrt(om*om+bulk*bulk)-real(av(2,:),dp));jy=jy+factor*cur
 jg=jg-factor*real(total(nn+1:2*nn,:),dp)
 phase=phase-factor*aimag(total(4*nn+1:5*nn,:))
 jx=jx+factor*aimag(jn(:,6*nn+1:)+matmul(jn(:,:6*nn),ds))
 jyy=jyy+factor*aimag(jc(:,6*nn+1:)+matmul(jc(:,:6*nn),ds))
 do i=1,nn
  jg(i-1,i)=jg(i-1,i)+factor/sqrt(om*om+bulk*bulk)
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
