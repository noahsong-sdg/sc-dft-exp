"""Compact material storage for unchanged ordered Z arithmetic; not a QE run."""
import hashlib
from selected_field_kernel_source import STORAGE

PREFIX_SHA='f53f9e7bb9a18a4d158ec0cbd8314e72b8b24cbb6f9e7ab5f4ae37e6448fa129'
STORAGE_Z=STORAGE.replace(
 ' real(dp),allocatable :: mf(:),wmf(:,:)',''' real(dp),allocatable :: mf(:),wmf(:,:)
 integer :: ngap(2)=[4,67940],lsf=2
 integer,allocatable :: kindx(:,:),bindx(:,:)
 real(dp) :: beta=19613.355577892344_dp,freq_min=0._dp
 logical :: lz_coulomb=.false.
 real(dp),allocatable :: dk(:,:),xi(:,:),Z(:,:),gg(:,:,:,:,:),Vc(:,:,:,:,:),omg(:,:,:)''')+'''
module modes
 integer :: nmodes=3
end module
module el_phon
 integer :: elph_nbnd_min=6,elph_nbnd_max=7
end module
module slab_operator
contains
 subroutine ensure_slab(ik,width)
 integer,intent(in) :: ik,width
 if(ik<1.or.ik>2.or.width/=1) error stop 'Compact saved slab boundary'
 end subroutine
end module
'''
WRAPPER='''module z_path_weight_wrapper
 use kinds,only:dp
 use phonon_weight_cache
 implicit none
 type(weight_cache),save :: cache
contains
 function cached_z(beta,x,y,w) result(z)
 real(dp),intent(in) :: beta,x,y,w
 real(dp) :: z,k
 call weight_pair(cache,beta,x,y,w,z,k)
 end function
end module
'''


def cached_prefix(data):
    if hashlib.sha256(data).hexdigest()!=PREFIX_SHA:
        raise ValueError('Different accepted ordered Z source')
    text=data.decode().replace('MODULE prefix_operator','MODULE cached_prefix_operator')
    old='  USE sctk_kernel_weight, ONLY : Zweight, calc_Zsf'
    if text.count(old)!=1:raise ValueError('Different Z kernel imports')
    return text.replace(old,'  USE sctk_kernel_weight, ONLY : calc_Zsf\n'
                        '  USE z_path_weight_wrapper, ONLY : Zweight => cached_z')
