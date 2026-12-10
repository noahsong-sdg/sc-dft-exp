"""Combined H/G saved-tile core versus two frozen calls and Fraction oracle."""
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
use cross_projection_blocked,only:accumulate_h
use cross_projection_combined,only:accumulate_hg
implicit none
integer::left,right,n,r,mode,i,j,k,first,last,nh,ng,nnew,f
character(32)::arg
real(dp),allocatable::cd(:,:),ut(:,:),d(:),w(:),z(:),h(:,:),g(:,:),oh(:,:),og(:,:),block(:,:,:)
real(dp)::raw(2)
call get_command_argument(1,arg);read(arg,*)left
call get_command_argument(2,arg);read(arg,*)right
call get_command_argument(3,arg);read(arg,*)mode
n=left+right;r=3
allocate(cd(r,n),ut(r,n),d(n),w(n),z(n),h(r,n),g(r,n),oh(r,n),og(r,n))
do i=1,n
 d(i)=real(mod(i-1,4),dp)/4;w(i)=real(2*mod(i,2)-1,dp)/8
 z(i)=real(2**mod(i-1,3)-1,dp)
 do k=1,r
  cd(k,i)=real(mod(7*(i-1)+3*(k-1),17)-8,dp)/64*d(i)
  ut(k,i)=real(mod(5*(i-1)+7*(k-1),19)-9,dp)/32
  if(mode==1)then
   cd(k,i)=sin(real(i*7+k*3,dp))*.17_dp
   ut(k,i)=cos(real(i*5+k*7,dp))*.13_dp
  end if
 end do
 if(mode==1)then
  w(i)=sin(real(i,dp))*.3_dp;z(i)=.1_dp*real(mod(i,7),dp)
 end if
end do
h=0;g=0;oh=0;og=0;raw=0;nh=1;ng=1;nnew=1
if(mode==2)g(1,1)=1
if(mode==3)d(1)=-1
if(mode==4)nnew=2
if(mode==5)z(1)=-1
if(mode==6)raw(1)=-1
do first=1,left,32
 last=min(first+31,left);allocate(block(right,last-first+1,2))
 do k=1,2
  do j=first,last
   do i=1,right
    if(k==1)then
     block(i,j-first+1,k)=real(mod(13*(i-1)+7*(j-1),23)-11,dp)/32
    else
     block(i,j-first+1,k)=real(mod(17*(i-1)+5*(j-1),29)-14,dp)/32
    end if
    if(mode==1)block(i,j-first+1,k)=sin(real(13*i+7*j+11*k,dp))*.23_dp
   end do
  end do
 end do
 call accumulate_h(left,first,block,w,z,cd,oh,nh)
 call accumulate_h(left,first,block,w,z,ut,og,ng)
 call accumulate_hg(left,first,block,w,z,cd,ut,d,h,g,raw,nnew)
 deallocate(block)
end do
if(nh/=left+1.or.ng/=nh.or.nnew/=nh.or.any(h/=oh).or.any(g/=og))error stop 'Paired result changed'
open(newunit=f,file='combined.bin',status='new',access='stream',form='unformatted')
write(f)h,g,raw;close(f)
end program
'''


class CombinedProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name)
        driver = cls.base/'fixture.f90'; driver.write_text(DRIVER); cls.exe = cls.base/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', '-J', str(cls.base),
                        str(R/'cross_projection_blocked.f90'), str(R/'cross_projection_combined.f90'),
                        str(driver), '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()

    def run_fixture(self, left, right, mode):
        root = self.base/f'{left}-{right}-{mode}'; root.mkdir()
        result = subprocess.run([str(self.exe), str(left), str(right), str(mode)], cwd=root,
                                capture_output=True, text=True)
        return root, result

    def test_exact_all_coefficients_both_orientations_and_three_tails(self):
        for left, right in ((33,37), (34,38), (35,39)):
            root, result = self.run_fixture(left, right, 0)
            self.assertEqual(result.returncode, 0, result.stderr)
            n, rank = left+right, 3
            d = [F(i%4,4) for i in range(n)]
            w = [F(2*((i+1)%2)-1,8) for i in range(n)]
            z = [F(2**(i%3)-1) for i in range(n)]
            cd = [[F((7*i+3*k)%17-8,64)*d[i] for i in range(n)] for k in range(rank)]
            ut = [[F((5*i+7*k)%19-9,32) for i in range(n)] for k in range(rank)]
            kernel = lambda i,j,p: F(((13*i+7*j)%23-11) if p==0 else ((17*i+5*j)%29-14),32)
            expected = []
            for factor in (cd,ut):
                for j in range(n):
                    for k in range(rank):
                        if j < left:
                            value = sum(factor[k][left+i]*(-kernel(i,j,1)*w[j]/(1+z[left+i])) for i in range(right))
                        else:
                            value = sum(factor[k][i]*(-kernel(j-left,i,0)*w[j]/(1+z[i])) for i in range(left))
                        expected.append(value)
            raw01 = sum((-kernel(i,j,0)*w[left+i]/(1+z[j])*d[left+i])**2 for j in range(left) for i in range(right))
            raw10 = sum((-kernel(i,j,1)*w[j]/(1+z[left+i])*d[j])**2 for j in range(left) for i in range(right))
            expected.extend((raw01,raw10))
            values = array.array('d'); values.frombytes((root/'combined.bin').read_bytes())
            self.assertEqual(values.tolist(), list(map(float,expected)))

    def test_nondyadic_bitwise_against_two_separate_frozen_calls(self):
        _, result = self.run_fixture(35,39,1)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_stale_coverage_negative_D_and_invalid_normalization_rejected(self):
        for mode in range(2,7):
            root, result = self.run_fixture(35,39,mode)
            self.assertNotEqual(result.returncode,0)
            self.assertFalse((root/'combined.bin').exists())


if __name__ == '__main__': unittest.main()
