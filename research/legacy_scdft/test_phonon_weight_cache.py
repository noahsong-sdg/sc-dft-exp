"""Cache mechanics with counted functions; real native qualification is separate."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent
MOCK='''module kinds
 use iso_fortran_env,only:dp=>real64
end module
module sctk_val
 integer :: scdft_kernel=2,calls=0
 logical :: zero_kelvin=.false.
end module
module sctk_kernel_weight
 use kinds
 use sctk_val
contains
 function Zweight(beta,x,y,w) result(v)
 real(dp) :: beta,x,y,w,v
 calls=calls+1
 v=(beta+x+2*y+w)*scdft_kernel
 if(zero_kelvin) v=-v
 end function
 function Kweight(beta,x,y,w) result(v)
 real(dp) :: beta,x,y,w,v
 calls=calls+1
 v=beta+3*x+y+2*w+scdft_kernel
 if(zero_kelvin) v=-v
 end function
end module
'''
CALLER='''program test
 use phonon_weight_cache
 use sctk_val
 use kinds
 use iso_fortran_env,only:int64
 implicit none
 type(weight_cache) :: c
 real(dp) :: z,k,a,b,x
 integer(int64) :: hits,misses
 integer :: i
 character(20) :: arg
 call get_command_argument(1,arg)
 if(arg=='invalid') call weight_pair(c,2._dp,0._dp,0._dp,0._dp,z,k)
 call weight_pair(c,2._dp,0._dp,.1_dp,.2_dp,z,k)
 a=z;b=k
 call weight_pair(c,2._dp,0._dp,.1_dp,.2_dp,z,k)
 if(z/=a.or.k/=b.or.calls/=2) stop 1
 call weight_pair(c,3._dp,0._dp,.1_dp,.2_dp,z,k)
 if(calls/=4.or.z==a) stop 2
 scdft_kernel=1
 call weight_pair(c,3._dp,0._dp,.1_dp,.2_dp,z,k)
 if(calls/=6) stop 3
 zero_kelvin=.true.
 call weight_pair(c,3._dp,0._dp,.1_dp,.2_dp,z,k)
 if(calls/=8.or.z>=0) stop 4
 call clear_weights(c)
 call c%counts(hits,misses)
 if(hits/=0.or.misses/=0) stop 5
 ! More distinct keys than slots forces replacement. Every returned value must
 ! still match an independent formula, in both insertion and reverse traversal.
 do i=1,140000
 x=real(i,dp)/1000000
 call weight_pair(c,3._dp,x,.1_dp,.2_dp,z,k)
 if(z/=-((3._dp+x+2*.1_dp+.2_dp)*scdft_kernel)) stop 6
 end do
 do i=140000,1,-1
 x=real(i,dp)/1000000
 call weight_pair(c,3._dp,x,.1_dp,.2_dp,z,k)
 if(k/=-(3._dp+3*x+.1_dp+2*.2_dp+scdft_kernel)) stop 7
 end do
 if(cache_storage_bytes()>3_int64*1024*1024) stop 8
 print *, 'CACHE_FIXTURES_PASS',cache_storage_bytes()
end program
'''


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class CacheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'mock.f90').write_text(MOCK);(cls.root/'caller.f90').write_text(CALLER)
        cls.exe=cls.root/'cache.x'
        subprocess.run(['gfortran','-O2','-ffp-contract=off','-fcheck=all',
                        str(cls.root/'mock.f90'),str(R/'phonon_weight_cache.f90'),str(cls.root/'caller.f90'),
                        '-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def test_hits_context_invalidation_eviction_and_memory_bound(self):
        run=subprocess.run([self.exe],cwd=self.root,check=True,capture_output=True,text=True)
        self.assertIn('CACHE_FIXTURES_PASS',run.stdout)
        self.assertIn('2883584',run.stdout)

    def test_nonpositive_frequency_rejected(self):
        run=subprocess.run([self.exe,'invalid'],cwd=self.root,capture_output=True)
        self.assertNotEqual(run.returncode,0)


if __name__=='__main__':unittest.main()
