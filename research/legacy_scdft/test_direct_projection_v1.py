"""Independent ordered contractions and strict direct-layout boundaries."""
import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R = Path(__file__).resolve().parent
DRIVER = '''program fixture
use direct_projection_v1
use iso_fortran_env,only:dp=>real64
use ieee_arithmetic
implicit none
integer::l,t,r,n,i,j,k,f,b,next,mode,u
character(64)::arg,layout
real(dp),allocatable::points(:,:),g(:,:),w(:),z(:),block(:,:,:)
call get_command_argument(1,arg);read(arg,*)l
call get_command_argument(2,arg);read(arg,*)t
call get_command_argument(3,arg);read(arg,*)r
call get_command_argument(4,arg);read(arg,*)mode
n=l+t;allocate(points(r,n),g(r,n),w(n),z(n));g=0;next=1
layout='direction-fast-points-v1'
do i=1,n
 w(i)=real(mod(i,7)-3,dp)/11
 z(i)=real(mod(i,3),dp)/7
 do k=1,r
  points(k,i)=real(mod(7*i+3*k,17)-8,dp)/13
 end do
end do
if(mode==1)layout='compact-defect-state-v1'
if(mode==2)g(1,1)=1
if(mode==3)next=2
if(mode==4)z(1)=-1
if(mode==5)points(1,1)=ieee_value(0._dp,ieee_quiet_nan)
do f=1,l,32
 b=min(32,l-f+1);allocate(block(t,b,2))
 do j=1,b
  do i=1,t
   block(i,j,1)=real(mod(13*i+7*(f+j-1),23)-11,dp)/19
   block(i,j,2)=real(mod(17*i+5*(f+j-1),29)-14,dp)/31
  end do
 end do
 if(mode==6)call accumulate_direct(layout,l,f,block,w,z,points(:,:n-1),g,next)
 call accumulate_direct(layout,l,f,block,w,z,points,g,next)
 deallocate(block)
end do
if(next/=l+1)error stop 'Incomplete fixture'
open(newunit=u,file='g.bin',access='stream',form='unformatted',status='new')
write(u)g
close(u)
end program
'''


class DirectProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        (cls.root / 'fixture.f90').write_text(DRIVER)
        cls.exe = cls.root / 'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                        '-fcheck=all', '-ffree-line-length-none', '-J', str(cls.root),
                        str(R / 'direct_projection_v1.f90'),
                        str(cls.root / 'fixture.f90'), '-o', str(cls.exe)],
                       capture_output=True, check=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_case(self, left, right, rank, mode):
        root = self.root / f'{left}-{right}-{rank}-{mode}'
        root.mkdir()
        result = subprocess.run([str(self.exe), *map(str, (left, right, rank, mode))],
                                cwd=root, capture_output=True, text=True)
        return root, result

    def test_both_orientations_rank_limits_tiles_and_nondyadic_order(self):
        for left, right, rank in ((1, 3, 1), (33, 37, 58), (35, 39, 64)):
            root, result = self.run_case(left, right, rank, 0)
            self.assertEqual(result.returncode, 0, result.stderr)
            g = [0.] * (rank * (left + right))
            def point(k, i): return ((7*i+3*k) % 17-8)/13
            def w(i): return (i % 7-3)/11
            def z(i): return (i % 3)/7
            for j in range(1, left+1):
                for i in range(1, right+1):
                    a01 = -((13*i+7*j) % 23-11)/19*w(left+i)/(1+z(j))
                    a10 = -((17*i+5*j) % 29-14)/31*w(j)/(1+z(left+i))
                    for k in range(1, rank+1):
                        g[rank*(left+i-1)+k-1] += point(k, j)*a01
                        g[rank*(j-1)+k-1] += point(k, left+i)*a10
            values = array.array('d')
            values.frombytes((root / 'g.bin').read_bytes())
            self.assertEqual(values.tolist(), g)

    def test_stale_layout_state_coverage_normalization_and_shapes_rejected(self):
        for mode in range(1, 7):
            root, result = self.run_case(35, 39, 58, mode)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((root / 'g.bin').exists())


if __name__ == '__main__':
    unittest.main()
