"""Two asymmetric tile planes against independent complete padded trees."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
DRIVER = '''program fixture
 use iso_fortran_env,only:dp=>real64
 use ieee_arithmetic
 use balanced_nonlinear_residual_v1
 implicit none
 type(residual_accumulator)::state
 real(dp),allocatable::chi(:),z(:),gap(:),out(:),block(:,:,:)
 integer::l,r,n,mode,first,width,i,j,u
 character(32)::arg
 call get_command_argument(1,arg);read(arg,*)l
 call get_command_argument(2,arg);read(arg,*)r
 call get_command_argument(3,arg);read(arg,*)mode
 n=l+r;allocate(chi(n),z(n),gap(n),out(n))
 do i=1,n
  chi(i)=real(mod(7*i,19)-9,dp)/10
  z(i)=real(mod(i,3),dp)/8;gap(i)=real(mod(5*i,11)-5,dp)/32
 end do
 if(mode==1)call finish_residual(state,z,gap,out)
 if(mode==15.or.mode==16)chi=1
 if(mode==2)chi(1)=ieee_value(0._dp,ieee_quiet_nan)
 call start_residual(state,l,chi)
 ! The caller's later mutation must not change the frozen occupation.
 if(mode==3)chi=huge(1._dp)
 if(mode==4)call start_residual(state,l,chi)
 do first=1,l,32
  width=min(32,l-first+1)
  allocate(block(r,width,2))
  do j=1,width
   do i=1,r
    block(i,j,1)=real(mod(13*i+7*(first+j-1),23)-11,dp)/7
    block(i,j,2)=real(mod(17*i+5*(first+j-1),29)-14,dp)/11
   end do
  end do
  if(mode==15.or.mode==16)block=huge(1._dp)/2
  if(mode==17)block=0
  if(mode==18)call accumulate_residual(state,first,block(:,:,1:1))
  if(mode==5)block(1,1,2)=ieee_value(0._dp,ieee_quiet_nan)
  if(mode==6)call accumulate_residual(state,first+1,block)
  if(mode==7)then
   call accumulate_residual(state,first,block(:,:max(0,width-1),:))
  else
   call accumulate_residual(state,first,block)
  end if
  if(mode==8)call accumulate_residual(state,first,block)
  if(mode==9)exit
  deallocate(block)
 end do
 if(mode==15)gap=huge(1._dp)
 if(mode==16)z=nearest(-1._dp,1._dp)
 if(mode==10)z(1)=-1
 if(mode==11)z(1)=ieee_value(0._dp,ieee_positive_inf)
 if(mode==12)gap(1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==13)then
  call finish_residual(state,z(:n-1),gap,out)
 else if(mode==14)then
  call finish_residual(state,z,gap,out(:n-1))
 else
  call finish_residual(state,z,gap,out)
 end if
 open(newunit=u,file='residual.bin',access='stream',form='unformatted',status='new')
 write(u)out;close(u)
end program
'''


@unittest.skipUnless(shutil.which('gfortran'), 'gfortran required')
class BalancedResidualTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        (cls.root/'fixture.f90').write_text(DRIVER)
        cls.exe = cls.root/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                        '-fcheck=all', '-ffree-line-length-none',
                        str(ROOT/'balanced_product_tree_v1.f90'),
                        str(ROOT/'balanced_nonlinear_residual_v1.f90'),
                        str(cls.root/'fixture.f90'), '-o', str(cls.exe)],
                       cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_fixture(self, left, right, mode=0):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            run = subprocess.run([str(self.exe), str(left), str(right), str(mode)],
                                 cwd=folder, capture_output=True)
            data = array.array('d')
            path = Path(folder)/'residual.bin'
            if path.exists():
                data.frombytes(path.read_bytes())
            return run.returncode, data

    def check_residual(self, left, right, mode=0):
        code, observed = self.run_fixture(left, right, mode)
        self.assertEqual(code, 0)
        self.assertEqual(len(observed), left+right)
        chi = [((7*j) % 19-9)/10 for j in range(1, left+right+1)]
        for index, value in enumerate(observed, 1):
            if index <= left:
                terms = [F(((13*i+7*index) % 23-11)/7)*F(chi[left+i-1])
                         for i in range(1, right+1)]
            else:
                i = index-left
                terms = [F(((17*i+5*j) % 29-14)/11)*F(chi[j-1])
                         for j in range(1, left+1)]
            p = 1 << (len(terms)-1).bit_length()
            tree = [float(t) for t in terms]+[0.]*(p-len(terms))
            while len(tree) > 1:
                tree = [tree[j]+tree[j+1] for j in range(0, len(tree), 2)]
            z, gap = (index % 3)/8, ((5*index) % 11-5)/32
            self.assertEqual(value, gap+tree[0]/(1+z))
            exact = F(gap)+sum(terms, F(0))/(1+F(z))
            u = F(1, 2**53)
            # Includes one product, tree depth, division and addition; q exact here.
            d = p.bit_length()+2
            bound = d*u/(1-d*u)*(sum(map(abs, terms), F(0))/(1+F(z))+abs(F(gap)))
            self.assertLessEqual(abs(F(value)-exact), bound)

    def test_two_asymmetric_planes_two_tiles_and_short_tail(self):
        for left, right in ((35, 37), (32, 33), (1, 3), (3, 1)):
            self.check_residual(left, right)

    def test_frozen_occupation_and_explicit_restart(self):
        for mode in (3, 4):
            self.check_residual(35, 37, mode)

    def test_incomplete_stale_invalid_tiles_and_normalization_rejected(self):
        for mode in (1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14):
            with self.subTest(mode=mode):
                code, data = self.run_fixture(35, 37, mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(data)
        for mode in (15, 16, 18):
            code, data = self.run_fixture(1, 1, mode)
            self.assertNotEqual(code, 0)
            self.assertFalse(data)
        for sides in ((0, 3), (3, 0)):
            code, data = self.run_fixture(*sides)
            self.assertNotEqual(code, 0)
            self.assertFalse(data)

    def test_zero_kernel_returns_gap_with_complete_coverage(self):
        code, data = self.run_fixture(35, 37, 17)
        self.assertEqual(code, 0)
        self.assertEqual(list(data), [((5*i) % 11-5)/32 for i in range(1, 73)])
