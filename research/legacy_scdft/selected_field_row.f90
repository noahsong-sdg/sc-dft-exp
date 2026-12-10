! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
! Native left-row expressions with one target band; all partners remain present.
module selected_field_row
  use kinds, only: dp
  use sctk_kernel_weight, only: Kweight,Zweight,calc_Kel,calc_Zsf
  use sctk_val, only: nci
  use,intrinsic :: ieee_arithmetic, only: ieee_is_finite
  implicit none
contains
  subroutine evaluate_row(beta,x,partner_x,partner_d,partner_gap,cells,bands,vc,gg,omega,cutoff,z,image,mapped)
    real(dp),intent(in) :: beta,x,partner_x(:),partner_d(:),partner_gap(:)
    integer,intent(in) :: cells(:),bands(:)
    real(dp),intent(in) :: vc(:,:,:),gg(:,6:,:),omega(:,:),cutoff
    real(dp),intent(out) :: z,image,mapped
    integer :: j,k,b,mode,n,nk
    real(dp) :: xp,energy,chi,kernel,frequency
    n=size(partner_x);nk=size(vc,3)
    if(n<1.or.nci<1.or.nk<1.or.size(vc,1)/=2*nci.or.size(vc,2)/=26) error stop 'Field channel domain'
    if(size(partner_d)/=n.or.size(partner_gap)/=n.or.size(cells)/=n.or.size(bands)/=n) &
      error stop 'Field partner alignment'
    if(any(shape(gg)/=[3,2,nk]).or.any(shape(omega)/=[3,nk])) error stop 'Field phonon shape'
    if(any(cells<1).or.any(cells>nk).or.any(bands<1).or.any(bands>26)) error stop 'Field partner indices'
    if(.not.ieee_is_finite(beta).or.beta<=0.or..not.ieee_is_finite(x).or..not.ieee_is_finite(cutoff) &
       .or.cutoff<0) error stop 'Field energy domain'
    if(.not.all(ieee_is_finite(partner_x)).or..not.all(ieee_is_finite(partner_d)) &
       .or..not.all(ieee_is_finite(partner_gap)).or..not.all(ieee_is_finite(vc)) &
       .or..not.all(ieee_is_finite(gg)).or..not.all(ieee_is_finite(omega))) error stop 'Nonfinite field input'
    z=0;image=0
    do j=1,n
      k=cells(j);b=bands(j);xp=abs(partner_x(j))
      z=z+partner_d(j)*calc_Zsf(abs(x)+xp,vc(nci+1:2*nci,b,k))
      kernel=0
      if(b>=6.and.b<=7) then
        do mode=1,3
          frequency=omega(mode,k)
          if(frequency<cutoff) cycle
          z=z-partner_d(j)*gg(mode,b,k)*Zweight(beta,abs(x),xp,frequency)
          kernel=kernel+gg(mode,b,k)*Kweight(beta,abs(x),xp,frequency)
        end do
      end if
      kernel=kernel+calc_Kel(abs(x)+xp,vc(1:nci,b,k))
      energy=sqrt(partner_x(j)**2+partner_gap(j)**2)
      if(energy==0._dp) then
        chi=beta*partner_d(j)*partner_gap(j)/4._dp
      else
        chi=0.5_dp*partner_d(j)*partner_gap(j)*tanh(0.5_dp*beta*energy)/energy
      end if
      image=image+kernel*chi
    end do
    if(.not.ieee_is_finite(z).or..not.ieee_is_finite(image).or.1._dp+z<=0) error stop 'Field normalization'
    mapped=-image/(1._dp+z)
  end subroutine
end module
