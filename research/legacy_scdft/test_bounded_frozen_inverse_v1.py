"""Chosen noninverse factors checked against an independent exact dense Bnew."""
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
 use ieee_arithmetic,only:ieee_value,ieee_quiet_nan
 use bounded_frozen_inverse_v1
 implicit none
 real(dp),allocatable::u(:,:),q(:,:),c(:,:),d(:),w(:,:),ws(:,:,:),y(:,:)
 integer::n,r,h,mode,i,j,k,f
 character(32)::arg
 call get_command_argument(1,arg);read(arg,*)r
 call get_command_argument(2,arg);read(arg,*)h
 call get_command_argument(3,arg);read(arg,*)mode
 n=7;allocate(u(n,r),q(n,r),c(r,n),d(n),w(r,r),ws(r,r,2),y(h,n))
 do i=1,n
  d(i)=real(i,dp)/16
  do j=1,r
   u(i,j)=real(mod(3*i+5*j,11)-5,dp)/32
   q(i,j)=real(mod(7*i+2*j,13)-6,dp)/16
   c(j,i)=real(mod(2*i+3*j,17)-8,dp)/32
  end do
  do k=1,h
   y(k,i)=real(mod(5*i+3*k,19)-9,dp)/16
  end do
 end do
 do j=1,r
  do i=1,r
   w(i,j)=real(mod(7*i+3*j,11)-5,dp)/32
   ws(i,j,1)=real(mod(5*i+2*j,13)-6,dp)/32
   ws(i,j,2)=real(mod(3*i+7*j,17)-8,dp)/64
  end do
 end do
 if(mode==1)d=-1
 if(mode==2)y(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==3)u(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==4)q(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==5)c(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==6)w(1,1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==7)ws(1,1,2)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==8)d(1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==9)u=huge(1._dp)
 if(mode==10)d=0
 if(mode==11)then
  call apply_frozen_inverse(3,u,q,c,d,w,ws,y(:,1:n-1))
 else if(mode==12)then
  call apply_frozen_inverse(3,u,q(:,1:r-1),c,d,w,ws,y)
 else if(mode==13)then
  call apply_frozen_inverse(0,u,q,c,d,w,ws,y)
 else if(mode==14)then
  call apply_frozen_inverse(n,u,q,c,d,w,ws,y)
 else
  call apply_frozen_inverse(3,u,q,c,d,w,ws,y)
 end if
 open(newunit=f,file='answer.bin',status='new',access='stream',form='unformatted')
 write(f)y;close(f)
end program
'''


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(row, other)] for row, other in zip(a, b)]


def factors(rank, absolute=False):
    def val(n, d):
        return abs(F(n, d)) if absolute else F(n, d)
    u = [[val((3*i+5*j) % 11-5, 32) for j in range(1, rank+1)] for i in range(1, 8)]
    q = [[val((7*i+2*j) % 13-6, 16) for j in range(1, rank+1)] for i in range(1, 8)]
    c = [[val((2*i+3*j) % 17-8, 32) for i in range(1, 8)] for j in range(1, rank+1)]
    w = [[val((7*i+3*j) % 11-5, 32) for j in range(1, rank+1)] for i in range(1, rank+1)]
    ws = [[[val(((5*i+2*j) % 13-6) if s == 0 else ((3*i+7*j) % 17-8),
                32 if s == 0 else 64) for j in range(1, rank+1)] for i in range(1, rank+1)] for s in range(2)]
    identity = [[F(i == j) for j in range(7)] for i in range(7)]
    qd = [[q[i][j]*F(i+1, 16) for i in range(7)] for j in range(rank)]
    b0 = add(identity, mul(mul(u, w), qd))
    t = [row[:] for row in identity]
    for side, (lo, hi) in enumerate(((0, 3), (3, 7))):
        cd = [[row[i]*F(i+1, 16) for i in range(lo, hi)] for row in c]
        block = mul(mul(u[lo:hi], ws[side]), cd)
        for i in range(lo, hi):
            for j in range(lo, hi):
                t[i][j] += block[i-lo][j-lo]
    return mul(t, b0)


@unittest.skipUnless(shutil.which('gfortran'), 'gfortran required')
class FrozenInverseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        driver = cls.root/'fixture.f90'
        driver.write_text(DRIVER)
        cls.exe = cls.root/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', str(ROOT/'bounded_frozen_inverse_v1.f90'),
                        str(driver), '-o', str(cls.exe)], cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_case(self, rank=2, rhs=3, mode=0):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            result = subprocess.run([str(self.exe), *map(str, (rank, rhs, mode))],
                                    cwd=folder, capture_output=True)
            path = Path(folder)/'answer.bin'
            values = array.array('d')
            if path.exists():
                values.frombytes(path.read_bytes())
            return result.returncode, values

    def dense_case(self, rank, rhs):
        code, values = self.run_case(rank, rhs)
        self.assertEqual(code, 0)
        y = [[F((5*i+3*k) % 19-9, 16) for k in range(1, rhs+1)] for i in range(1, 8)]
        exact = mul(factors(rank), y)
        magnitude = mul(factors(rank, True), [[abs(x) for x in row] for row in y])
        # Bound the depth of every product/sum path through both low-rank stages.
        # Positive majorant retains every path; dyadic fixture has no underflow.
        m = 6*7+12*rank+100
        gamma = F(m, 2**53-m)
        for i in range(7):
            for k in range(rhs):
                self.assertLessEqual(abs(F(values[i*rhs+k])-exact[i][k]), gamma*magnitude[i][k])

    def test_dense_noninverse_nonsymmetric_factors_and_block_order(self):
        self.dense_case(2, 3)
        # The exact dense fixture is neither identity nor a block-only action.
        b = factors(2)
        self.assertNotEqual(b[0][4], 0)
        self.assertNotEqual(b[0][4], b[4][0])

    def test_actual_rank64_and_rhs138_boundaries(self):
        self.dense_case(64, 138)
        self.dense_case(1, 1)

    def test_zero_diagonal_is_exact_identity(self):
        code, values = self.run_case(mode=10)
        self.assertEqual(code, 0)
        self.assertEqual(list(values), [((5*i+3*k) % 19-9)/16 for i in range(1, 8) for k in range(1, 4)])

    def test_shapes_and_empty_or_oversize_domains_reject(self):
        for rank, rhs, mode in ((0, 3, 0), (65, 3, 0), (2, 0, 0), (2, 139, 0),
                                (2, 3, 11), (2, 3, 12), (2, 3, 13), (2, 3, 14)):
            with self.subTest(rank=rank, rhs=rhs, mode=mode):
                code, values = self.run_case(rank, rhs, mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(values)

    def test_nonfinite_negative_diagonal_and_overflow_never_publish(self):
        for mode in range(1, 10):
            with self.subTest(mode=mode):
                code, values = self.run_case(mode=mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(values)


if __name__ == '__main__':
    unittest.main()
