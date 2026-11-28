"""Generate a standalone caller of the pinned SCTK derivative routine.

Generated third-party source stays in the caller's ignored build directory.
Only module storage is substituted; native stencil arithmetic is preserved.
"""
import hashlib
import re

from current_moment_geometry import SHA256, fourth_order_velocity

STORAGE = '''module kinds
 use iso_fortran_env, only: dp=>real64
end module
module wvfct
 use kinds
 integer :: nbnd
 real(dp),allocatable :: et(:,:)
end module
module klist
 integer :: nks
end module
module start_k
 integer :: nk1,nk2,nk3
end module
module sctk_val
 use kinds
 real(dp) :: q_fflo(3)
 real(dp),allocatable :: d_et(:,:),d2_et(:,:)
end module
'''
DRIVER = '''program derivative_bridge
 use kinds
 use wvfct
 use klist
 use start_k
 use sctk_val
 use native_derivative
 implicit none
 integer :: u,ios,i
 character(80) :: tag,extra
 logical :: exists
 open(newunit=u,file='derivative-control.in',status='old',action='read')
 read(u,'(a)') tag
 if(trim(tag)/='native-derivative-v1') error stop 'control schema'
 read(u,*) nk1,nbnd
 if(nk1<2.or.nk1>64.or.nbnd<1.or.nbnd>26) error stop 'dimensions'
 nk2=nk1;nk3=nk1;nks=nk1**3
 read(u,*) q_fflo
 read(u,*,iostat=ios) extra
 if(ios>=0) error stop 'trailing control'
 close(u)
 inquire(file='derivative-energy.bin',size=i)
 if(i/=8*nbnd*nks) error stop 'energy shape'
 allocate(et(nbnd,nks))
 open(newunit=u,file='derivative-energy.bin',access='stream',form='unformatted',status='old')
 read(u) et
 close(u)
 call calc_d_xi_q()
 open(newunit=u,file='derivative-native.bin',access='stream',form='unformatted',status='new')
 write(u) d_et,d2_et,et
 close(u)
 print '(a)', 'NATIVE_DERIVATIVE_COMPLETE; no gap or response'
end program
'''


def source(data, order):
    if order not in (2, 4):
        raise ValueError('Order2/4 required')
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError('Pinned SCTK derivative source differs')
    text = data.decode()
    routines = re.findall(r'(?ims)^SUBROUTINE calc_d_xi_q\(.*?^END SUBROUTINE calc_d_xi_q\s*$', text)
    if len(routines) != 1:
        raise ValueError('Unique native derivative required')
    routine = routines[0]
    if order == 4:
        routine = fourth_order_velocity(routine)
    notice = text.split('MODULE sctk_ini_delta')[0]
    return notice+STORAGE+'module native_derivative\ncontains\n'+routine+'\nend module\n'+DRIVER
