"""Native carry bins against a separately constructed padded binary tree."""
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
 use balanced_product_tree_v1
 implicit none
 type(product_tree)::tree
 integer::m,n,mode,i,j,index,u
 character(32)::arg
 real(dp),allocatable::a(:),out(:)
 real(dp)::x
 call get_command_argument(1,arg);read(arg,*)m
 call get_command_argument(2,arg);read(arg,*)n
 call get_command_argument(3,arg);read(arg,*)mode
 allocate(a(max(0,n)),out(max(0,n)))
 if(mode==1)call finish_tree(tree,out)
 call start_tree(tree,m,n)
 do j=1,m
  x=real(mod(7*j,19)-9,dp)/10
  do i=1,n
   a(i)=real(mod(13*j+3*i,23)-11,dp)/7
  end do
  if(mode==2.and.j==m)exit
  if(mode==3.and.j==1)a(1)=ieee_value(0._dp,ieee_quiet_nan)
  if(mode==4.and.j==1)x=ieee_value(0._dp,ieee_positive_inf)
  if(mode==5)then
   a=huge(1._dp);x=2
  end if
  if(mode==6)then
   a=huge(1._dp);x=1
  end if
  if(mode==7)call ieee_set_rounding_mode(ieee_up)
  if(mode==8)call ieee_set_underflow_mode(.false.)
  if(mode==9)then
   a=nearest(0._dp,1._dp);x=.5_dp
  end if
  if(mode==17)then
   a=nearest(0._dp,1._dp);x=1.5_dp
  end if
  if(mode==10)then
   a=0;x=0
  end if
  index=j
  if(mode==11.and.j==1)index=2
  if(mode==12.and.j==2)index=1
  if(mode==13)then
   call push_product(tree,index,a(:max(0,n-1)),x)
  else
   call push_product(tree,index,a,x)
  end if
 end do
 if(mode==14)call push_product(tree,m+1,a,x)
 if(mode==15)then
  ! Explicit restart discards prior bins and requires new complete coverage.
  call start_tree(tree,m,n)
  a=1;x=1
  do j=1,m
   call push_product(tree,j,a,x)
  end do
 end if
 if(mode==16)then
  call finish_tree(tree,out(:max(0,n-1)))
 else
  call finish_tree(tree,out)
 end if
 open(newunit=u,file='tree.bin',access='stream',form='unformatted',status='new')
 write(u)out;close(u)
end program
'''


@unittest.skipUnless(shutil.which('gfortran'), 'gfortran required')
class BalancedProductTreeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        (cls.root/'fixture.f90').write_text(DRIVER)
        cls.exe = cls.root/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                        '-fcheck=all', '-ffree-line-length-none',
                        str(ROOT/'balanced_product_tree_v1.f90'),
                        str(cls.root/'fixture.f90'), '-o', str(cls.exe)],
                       cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_fixture(self, m, n, mode=0):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            result = subprocess.run([str(self.exe), str(m), str(n), str(mode)],
                                    cwd=folder, capture_output=True)
            data = array.array('d')
            path = Path(folder)/'tree.bin'
            if path.exists():
                data.frombytes(path.read_bytes())
            return result.returncode, data

    def check_tree(self, m, n):
        code, data = self.run_fixture(m, n)
        self.assertEqual(code, 0)
        self.assertEqual(len(data), n)
        p = 1 << (m-1).bit_length()
        d = (p.bit_length()-1)+1
        u, eta = F(1, 2**53), F(1, 2**1075)
        for i, observed in enumerate(data, 1):
            terms = [F(((13*j+3*i) % 23-11)/7)*F(((7*j) % 19-9)/10)
                     for j in range(1, m+1)]
            # Explicit full tree; no carry bins or finish algorithm from Fortran.
            level = [float(t) for t in terms]+[0.]*(p-m)
            while len(level) > 1:
                level = [level[j]+level[j+1] for j in range(0, len(level), 2)]
            self.assertEqual(observed, level[0])
            bound = d*u/(1-d*u)*sum(map(abs, terms), F(0))
            bound += (2*p-1)*eta*(1+u)**d
            self.assertLessEqual(abs(F(observed)-sum(terms, F(0))), bound)

    def test_every_small_tail_and_power_boundary_matches_exact_tree(self):
        for m in range(1, 66):
            with self.subTest(leaves=m):
                self.check_tree(m, 3)

    def test_actual_side_lengths_with_small_output_count(self):
        for m in (66867, 67940):
            self.check_tree(m, 1)

    def test_subnormal_zero_and_explicit_restart(self):
        for mode in (9, 10):
            code, data = self.run_fixture(35, 3, mode)
            self.assertEqual(code, 0)
            self.assertEqual(list(data), [0.]*3)
        code, data = self.run_fixture(35, 3, 17)
        self.assertEqual(code, 0)
        self.assertEqual(list(data), [70*float.fromhex("0x0.0000000000001p-1022")]*3)
        code, data = self.run_fixture(35, 3, 15)
        self.assertEqual(code, 0)
        self.assertEqual(list(data), [35.]*3)

    def test_invalid_coverage_dimensions_and_arithmetic_never_publish(self):
        for mode in (1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 16):
            with self.subTest(mode=mode):
                code, data = self.run_fixture(35, 3, mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(data)
        for m, n in ((0, 3), (3, 0), (-1, 2)):
            code, data = self.run_fixture(m, n)
            self.assertNotEqual(code, 0)
            self.assertFalse(data)
