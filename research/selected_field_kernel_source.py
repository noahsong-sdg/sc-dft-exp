"""Compile the unchanged qualified native kernel math with minimal storage."""
import hashlib

KERNEL_SHA='be65635480e03d9e62c4ebffa7b943e040e5e64476ae3e3e4456e33fe58897be'
GAUSS_SHA='cc39a7cdde47cfb633eb518f0464c2bc11e4ddd3df7ecb2bd433198cca2c9f37'
STORAGE='''module kinds
 use iso_fortran_env,only:dp=>real64
end module
module constants
 use kinds
 real(dp),parameter :: pi=3.14159265358979323846_dp
end module
module sctk_val
 use kinds
 integer :: scdft_kernel=2,nmf=10,nci=10
 logical :: zero_kelvin=.false.
 real(dp) :: emin=1.e-7_dp
 real(dp),allocatable :: mf(:),wmf(:,:)
end module
'''
INITIALIZE='''subroutine initialize_native_field_weights()
 use kinds
 use constants,only:pi
 use sctk_val
 use sctk_gauss_legendre,only:weightspoints_gl
 implicit none
 if(allocated(mf).or.allocated(wmf)) error stop 'Fresh native weight storage required'
 allocate(mf(nmf),wmf(nmf,2))
 call weightspoints_gl(nmf,mf,wmf(:,2))
 wmf(:,1)=2/(pi*(mf**2+1))*wmf(:,2)
 wmf(:,2)=-2*mf/(pi*(mf**2+1)**2)*wmf(:,2)
 mf=(1+mf)/(1-mf)
end subroutine
subroutine errore(routine,message,code)
 implicit none
 character(*),intent(in) :: routine,message
 integer,intent(in) :: code
 write(*,*) trim(routine),trim(message),code
 error stop 'Native field quadrature failed'
end subroutine
'''


def sources(kernel,gauss):
    for data,sha in ((kernel,KERNEL_SHA),(gauss,GAUSS_SHA)):
        if hashlib.sha256(data).hexdigest()!=sha:
            raise ValueError('Qualified native field math source differs')
    return {'storage.f90':STORAGE,'sctk_kernel_weight.f90':kernel.decode(),
            'sctk_gauss_legendre.f90':gauss.decode(),'initialize.f90':INITIALIZE}
