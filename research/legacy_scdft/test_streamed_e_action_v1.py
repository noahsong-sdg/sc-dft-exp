"""The real streamed E path against independent nonsymmetric dense products."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_bounded_frozen_inverse_v1 import factors, mul

ROOT = Path(__file__).resolve().parent
DRIVER = '''program fixture
 use iso_fortran_env,only:dp=>real64
 use ieee_arithmetic
 use streamed_e_action_v1
 implicit none
 integer,parameter::n=7,r=2
 real(dp)::w(n),z(n),d(n),u(n,r),q(n,r),c(r,n),w0(r,r),ws(r,r,2),cpu(3)
 real(dp),allocatable::v(:,:),weighted(:,:),out(:,:)
 integer::h,mode,stopat,i,j,k,f,calls
 character(32)::arg
 call get_command_argument(1,arg);read(arg,*)h
 call get_command_argument(2,arg);read(arg,*)mode
 allocate(v(h,n),weighted(h,n),out(h,n));calls=0;cpu=0
 do i=1,n
  w(i)=real(i+1,dp)/16;z(i)=real(mod(i,3),dp)/8;d(i)=real(i,dp)/16
  do j=1,r
   u(i,j)=real(mod(3*i+5*j,11)-5,dp)/32
   q(i,j)=real(mod(7*i+2*j,13)-6,dp)/16
   c(j,i)=real(mod(2*i+3*j,17)-8,dp)/32
  end do
  do k=1,h
   v(k,i)=real(mod(5*i+3*k,19)-9,dp)/16
  end do
 end do
 do j=1,r
  do i=1,r
   w0(i,j)=real(mod(7*i+3*j,11)-5,dp)/32
   ws(i,j,1)=real(mod(5*i+2*j,13)-6,dp)/32
   ws(i,j,2)=real(mod(3*i+7*j,17)-8,dp)/64
  end do
 end do
 if(mode==2)call ieee_set_rounding_mode(ieee_up)
 if(mode==3)d(1)=-1
 if(mode==4)d(1)=ieee_value(0._dp,ieee_quiet_nan)
 if(mode==5)d=huge(1._dp)
 if(mode==6)w=0
 if(mode==7)d=0
 if(mode==1)then
  call forward_pass(3,2,w,z,d,v,weighted,out,provider,cpu(:2))
 else
  call apply_e(3,w,z,d,u,q,c,w0,ws,v,weighted,out,provider,cpu)
 end if
 if(calls/=1)error stop 'Wrong small provider coverage'
 if(any(cpu<0).or..not.all(ieee_is_finite(cpu)))error stop 'Invalid E timings'
 open(newunit=f,file='answer.bin',status='new',access='stream',form='unformatted')
 write(f)out;close(f)
contains
 subroutine provider(first,last,block)
  integer,intent(in)::first,last
  real(dp),intent(inout)::block(:,:,:)
  integer::a,b
  calls=calls+1
  if(any(shape(block)/=[4,last-first+1,2]))error stop 'Wrong kernel tile shape'
  do b=1,last-first+1
   do a=1,4
    block(a,b,1)=real(mod(13*a+7*(first+b-1),23)-11,dp)/32
    if(mode/=8)block(a,b,2)=real(mod(17*a+5*(first+b-1),29)-14,dp)/64
   end do
  end do
 end subroutine
end program
'''


@unittest.skipUnless(shutil.which('gfortran'), 'gfortran required')
class StreamedEActionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        (cls.root/'fixture.f90').write_text(DRIVER)
        cls.exe = cls.root/'fixture.x'
        sources = ('bounded_forward_action_v1.f90', 'bounded_frozen_inverse_v1.f90',
                   'streamed_e_action_v1.f90')
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', *(str(ROOT/p) for p in sources),
                        str(cls.root/'fixture.f90'), '-o', str(cls.exe)],
                       cwd=cls.root, capture_output=True, check=True)
        large = DRIVER.replace('n=7,r=2', 'n=72,r=2').replace(
            'forward_pass(3,2,', 'forward_pass(35,32,').replace('apply_e(3,', 'apply_e(35,')
        large = large.replace('if(calls/=1)',
                              'if((mode/=1.and.calls/=2).or.(mode==1.and.calls/=1))')
        large = large.replace('[4,last-first+1,2]', '[37,last-first+1,2]').replace('do a=1,4', 'do a=1,37')
        (cls.root/'large.f90').write_text(large)
        cls.large = cls.root/'large.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', *(str(ROOT/p) for p in sources),
                        str(cls.root/'large.f90'), '-o', str(cls.large)],
                       cwd=cls.root, capture_output=True, check=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_case(self, h=3, mode=0, large=False):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            run = subprocess.run([str(self.large if large else self.exe), str(h), str(mode)],
                                 cwd=folder, capture_output=True)
            values = array.array('d')
            path = Path(folder)/'answer.bin'
            if path.exists():
                values.frombytes(path.read_bytes())
            return run.returncode, values

    def dense_case(self, h, zero_A=False, zero_D=False):
        code, values = self.run_case(h, 6 if zero_A else 7 if zero_D else 0)
        self.assertEqual(code, 0)
        v = [[F((5*i+3*k) % 19-9, 16) for k in range(1, h+1)] for i in range(1, 8)]
        A = [[F(0)]*7 for _ in range(7)]
        for j in range(1, 4):
            for i in range(1, 5):
                A[j-1][3+i-1] = -F((13*i+7*j) % 23-11, 32)*F(3+i+1, 16)/(1+F(j % 3, 8))
                A[3+i-1][j-1] = -F((17*i+5*j) % 29-14, 64)*F(j+1, 16)/(1+F((3+i) % 3, 8))
        if zero_A:
            A = [[F(0)]*7 for _ in range(7)]
        D = [F(0) if zero_D else F(i, 16) for i in range(1, 8)]
        ADv = mul(A, [[D[i]*x for x in row] for i, row in enumerate(v)])
        Jv = [[x-y for x, y in zip(row, other)] for row, other in zip(v, ADv)]
        B = [[F(i == j) for j in range(7)] for i in range(7)] if zero_D else factors(2)
        BJv = mul(B, Jv)
        expected = [[x-y for x, y in zip(row, other)] for row, other in zip(v, BJv)]
        # Positive path-majorant bounds all signed arithmetic paths, including
        # native normalization and both subtractions. No underflow in this fixture.
        av = [[abs(x) for x in row] for row in v]
        absADv = mul([[abs(x)*D[j] for j, x in enumerate(row)] for row in A], av)
        jmag = [[x+y for x, y in zip(row, other)] for row, other in zip(av, absADv)]
        bmag = [[F(i == j) for j in range(7)] for i in range(7)] if zero_D else factors(2, True)
        outer = mul(bmag, jmag)
        gamma = F(1000, 2**53-1000)
        for i in range(7):
            for k in range(h):
                self.assertLessEqual(abs(F(values[i*h+k])-expected[i][k]), gamma*(av[i][k]+outer[i][k]))

    def test_complete_native_E_against_independent_dense(self):
        self.dense_case(3)

    def test_actual_138_rhs_and_single_rhs(self):
        self.dense_case(138)
        self.dense_case(1)

    def test_zero_kernel_and_zero_diagonal_limits(self):
        self.dense_case(3, zero_A=True)
        self.dense_case(3, zero_D=True)

    def test_partial_is_forward_only_and_complete_tail_calls_provider_twice(self):
        code, values = self.run_case(h=1, mode=1, large=True)
        self.assertEqual(code, 0)
        # Partial32/35 LEFT inputs: LEFT outputs0..31 complete,32..34 zero;
        # RIGHT outputs contain exactly those32 LEFT inputs. No B/E applied.
        v = [F((5*i+3) % 19-9, 16) for i in range(1, 73)]
        expected = [F(0)]*72
        magnitude = [F(0)]*72
        for j in range(1, 33):
            for i in range(1, 38):
                a01 = -F((13*i+7*j) % 23-11, 32)*F(35+i+1, 16)/(1+F(j % 3, 8))
                a10 = -F((17*i+5*j) % 29-14, 64)*F(j+1, 16)/(1+F((35+i) % 3, 8))
                top = a01*F(35+i, 16)*v[35+i-1]
                bottom = a10*F(j, 16)*v[j-1]
                expected[j-1] += top
                expected[35+i-1] += bottom
                magnitude[j-1] += abs(top)
                magnitude[35+i-1] += abs(bottom)
        gamma = F(1000, 2**53-1000)
        for got, want, mag in zip(values, expected, magnitude):
            self.assertLessEqual(abs(F(got)-want), gamma*mag)
        self.assertEqual(list(values[32:35]), [0., 0., 0.])
        code, values = self.run_case(h=3, mode=7, large=True)
        self.assertEqual(code, 0)
        self.assertEqual(list(values), [0.]*(72*3))

    def test_invalid_partial_rounding_data_provider_and_overflow_reject(self):
        for mode in (1, 2, 3, 4, 5, 8):
            with self.subTest(mode=mode):
                code, values = self.run_case(mode=mode)
                self.assertNotEqual(code, 0)
                self.assertFalse(values)
        for h in (0, 139):
            with self.subTest(h=h):
                code, values = self.run_case(h)
                self.assertNotEqual(code, 0)
                self.assertFalse(values)


if __name__ == '__main__':
    unittest.main()
