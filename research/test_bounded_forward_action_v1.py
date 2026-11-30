"""Native forward actions against independent exact dense column products."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R = Path(__file__).resolve().parent
DRIVER = '''program fixture
 use iso_fortran_env,only:dp=>real64
 use ieee_arithmetic,only:ieee_value,ieee_quiet_nan
 use bounded_forward_action_v1
 implicit none
 real(dp),allocatable::block(:,:,:),w(:),z(:),v(:,:),out(:,:)
 integer::left,right,r,mode,n,i,j,k,first,width,next,u
 character(32)::arg
 call get_command_argument(1,arg);read(arg,*)left
 call get_command_argument(2,arg);read(arg,*)right
 call get_command_argument(3,arg);read(arg,*)r
 call get_command_argument(4,arg);read(arg,*)mode
 n=left+right;allocate(w(n),z(n),v(r,n),out(r,n))
 do j=1,n
  w(j)=.5_dp+real(mod(j,7),dp)/16;z(j)=real(mod(j,3),dp)/8
  do k=1,r
   v(k,j)=real(mod(7*j+3*k,17)-8,dp)/16
  end do
 end do
 out=0;next=1
 if(mode==1)out=1
 if(mode==2)w(1)=-1
 if(mode==3)z(1)=-1
 if(mode==4)v(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==5)next=2
 if(mode==6)w(1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==7)z(1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==8)out(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==9)w=huge(1._dp)
 if(mode==15)w=0
 do first=1,left,32
  width=min(32,left-first+1)
  if(mode==10)width=33
  allocate(block(right,width,2))
  do j=1,width
   do i=1,right
    block(i,j,1)=real(mod(13*i+7*(first+j-1),23)-11,dp)/32
    block(i,j,2)=real(mod(17*i+5*(first+j-1),29)-14,dp)/64
   end do
  end do
  if(mode==9)block=huge(1._dp)
  if(mode==11)block(1,1,1)=ieee_value(0._dp,ieee_quiet_nan)
  if(mode==12)then
   call accumulate_forward(left,first,block,w,z,v(:,1:n-1),out,next)
  else
   call accumulate_forward(left,first,block,w,z,v,out,next)
  end if
  if(mode==13)call accumulate_forward(left,first,block,w,z,v,out,next)
  deallocate(block)
  if(mode==14)exit
 end do
 call require_complete(left,next)
 open(newunit=u,file='actions.bin',access='stream',form='unformatted',status='new')
 write(u)out;close(u)
end program
'''


@unittest.skipUnless(shutil.which('gfortran'), 'gfortran required')
class ForwardActionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        (cls.root/'fixture.f90').write_text(DRIVER)
        cls.exe = cls.root/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                        '-fcheck=all', '-ffree-line-length-none',
                        str(R/'bounded_forward_action_v1.f90'),
                        str(cls.root/'fixture.f90'), '-o', str(cls.exe)],
                       cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_fixture(self, left, right, rank, mode=0):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            result = subprocess.run([str(self.exe), *map(str, (left, right, rank, mode))],
                                    cwd=folder, capture_output=True)
            path = Path(folder)/'actions.bin'
            data = array.array('d')
            if path.exists():
                data.frombytes(path.read_bytes())
            return result.returncode, data

    def check_dense(self, left, right, rank):
        code, observed = self.run_fixture(left, right, rank)
        self.assertEqual(code, 0)
        n = left+right
        self.assertEqual(len(observed), rank*n)
        # Build the independent nonsymmetric dense A, including zero diagonal blocks.
        a = [[0.]*n for _ in range(n)]
        w = [.5+(j % 7)/16 for j in range(1, n+1)]
        z = [(j % 3)/8 for j in range(1, n+1)]
        for j in range(1, left+1):
            for i in range(1, right+1):
                a[j-1][left+i-1] = -((13*i+7*j) % 23-11)/32*w[left+i-1]/(1+z[j-1])
                a[left+i-1][j-1] = -((17*i+5*j) % 29-14)/64*w[j-1]/(1+z[left+i-1])
        for output, row in enumerate(a):
            count = right if output < left else left
            unit = F(1, 2**53)
            gamma = 2*count*unit/(1-2*count*unit)
            for k in range(1, rank+1):
                terms = [F(value)*F(((7*j+3*k) % 17-8)/16)
                         for j, value in enumerate(row, 1)]
                exact = sum(terms, F(0))
                bound = gamma*sum(map(abs, terms), F(0))+F(2*count, 2**1075)/(1-2*count*unit)
                self.assertLessEqual(abs(F(observed[output*rank+k-1])-exact), bound)

    def test_unequal_nonsymmetric_dense_two_tiles_and_tail(self):
        self.check_dense(35, 37, 5)
        self.check_dense(1, 3, 1)

    def test_actual_138_rhs_boundary(self):
        self.check_dense(3, 5, 138)
        for rank in (0, 139):
            code, data = self.run_fixture(3, 5, rank)
            self.assertNotEqual(code, 0)
            self.assertFalse(data)

    def test_stale_coverage_partial_and_invalid_normalization(self):
        for mode in (1, 2, 3, 5, 10, 12, 13, 14):
            with self.subTest(mode=mode):
                code, data = self.run_fixture(35, 37, 5, mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(data)

        for left, right in ((0, 5), (3, 0)):
            code, data = self.run_fixture(left, right, 5)
            self.assertNotEqual(code, 0)
            self.assertFalse(data)

    def test_zero_coupling_preserves_complete_coverage(self):
        code, data = self.run_fixture(35, 37, 5, 15)
        self.assertEqual(code, 0)
        self.assertEqual(len(data), 5*72)
        self.assertTrue(all(value == 0 for value in data))

    def test_nonfinite_and_overflow_never_publish_success(self):
        for mode in (4, 6, 7, 8, 9, 11):
            with self.subTest(mode=mode):
                code, data = self.run_fixture(35, 37, 5, mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(data)
