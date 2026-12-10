"""Bitwise old/new cache comparison, including changing dimensions/context."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R = Path(__file__).resolve().parent
STUBS = '''
module kinds
 use iso_fortran_env,only:dp=>real64
end module
module constants
 use kinds
 real(dp),parameter::pi=acos(-1._dp)
end module
module sctk_val
 use kinds
 integer::nmf,nci
 real(dp),allocatable::mf(:),wmf(:,:)
end module
'''
MAIN = '''
program compare
 use kinds
 use iso_fortran_env,only:int64
 use sctk_val
 use cached_kel,only:new=>calc_Kel_cached,new_begin=>begin_kel_context,new_reset=>reset_kel_cache, &
   new_bytes=>cache_bytes,new_hits=>hits,slot=>kel_slot
 use cached_kel_original,only:old=>calc_Kel_cached,old_begin=>begin_kel_context,old_reset=>reset_kel_cache, &
   old_bytes=>cache_bytes,old_hits=>hits
 implicit none
 real(dp),allocatable::v(:)
 real(dp)::x,y,a,b
 integer::stage,j,k,i,checks,slots(4096)
 logical::found
 checks=0
 do stage=1,7
   if(allocated(mf))deallocate(mf,wmf,v)
   nmf=3+stage;nci=2+mod(stage,4)
   allocate(mf(nmf),wmf(nmf,1),v(nci))
   mf=[(real(j,dp)/7,j=1,nmf)]
   wmf(:,1)=[((-1._dp)**j*real(j,dp)/13,j=1,nmf)]
   v=[((-1._dp)**j*real(j,dp)/17,j=1,nci)]
   call new_begin();call old_begin()
   if(new_bytes()-old_bytes()/=16_int64*nmf)error stop 'Incorrect workspace accounting'
   do k=1,3
     if(k==2)mf=mf*1.1_dp
     if(k==3)wmf=wmf*1.3_dp
     call new_begin();call old_begin()
     do j=1,40
       x=real(j,dp)/37
       call same(x)
       v=-v
       call same(x)
     end do
     ! Same frequency values/shape: context and cached tables stay reusable.
     call new_begin();call old_begin()
   end do
   if(new_hits/=old_hits.or.new_hits<40)error stop 'Different cache hits'
   ! A real key collision must evict and recompute in both implementations.
   slots=0;found=.false.
   do i=1,65536
     x=real(i,dp)/65537;k=slot(x)
     if(slots(k)/=0)then
       y=real(slots(k),dp)/65537
       call same(y);call same(x);call same(y)
       found=.true.;exit
     end if
     slots(k)=i
   end do
   if(.not.found)error stop 'Collision not exercised'
   call new_reset();call old_reset();call same(y)
 end do
 print *, 'WORKSPACE_BITWISE_PASS checks=',checks
contains
 subroutine same(value)
   real(dp),intent(in)::value
   a=old(value,v);b=new(value,v)
   if(transfer(a,0_int64)/=transfer(b,0_int64))error stop 'Workspace changed bits'
   checks=checks+1
 end subroutine
end program
'''


class KelWorkspaceTest(unittest.TestCase):
    def test_bitwise_context_reuse_resize_weight_change_and_collision(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'stubs.f90').write_text(STUBS)
            original = (R/'portable_gap/cached_kel.f90').read_text()
            (root/'original.f90').write_text(original.replace('module cached_kel', 'module cached_kel_original', 1))
            (root/'main.f90').write_text(MAIN)
            command = [shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                '-ffree-line-length-none', 'stubs.f90', 'original.f90',
                str(R/'portable_gap/cached_kel_workspace_v1.f90'), 'main.f90', '-o', 'compare.x']
            subprocess.run(command, cwd=root, check=True, capture_output=True)
            done = subprocess.run([str(root/'compare.x')], cwd=root, check=True, capture_output=True, text=True)
            self.assertIn('WORKSPACE_BITWISE_PASS checks=', done.stdout)
            self.assertIn('1708', done.stdout)
