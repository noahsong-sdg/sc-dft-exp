"""Versioned streaming maxima: frozen-output equality and independent extrema."""
import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_cross_projection_combined import DRIVER as BASE

R = Path(__file__).resolve().parent
BASE = BASE.replace('dp=>real64', 'dp=>real64,int64')
DRIVER = BASE.replace('use cross_projection_blocked,only:accumulate_h',
    'use cross_projection_blocked,only:accumulate_h\nuse cross_projection_summary,only:accumulate_summary\nuse ieee_arithmetic,only:ieee_value,ieee_quiet_nan')
DRIVER = DRIVER.replace('nh,ng,nnew,f', 'nh,ng,nnew,f,nold')
DRIVER = DRIVER.replace('real(dp)::raw(2)',
    'real(dp)::raw(2),vmax(2),base_raw(2)\nreal(dp),allocatable::amax(:),bh(:,:),bg(:,:)')
DRIVER = DRIVER.replace('h=0;g=0;oh=0;og=0;raw=0;nh=1;ng=1;nnew=1',
    'allocate(amax(n),bh(r,n),bg(r,n));amax=0;vmax=0;bh=0;bg=0;base_raw=0;nold=1\nh=0;g=0;oh=0;og=0;raw=0;nh=1;ng=1;nnew=1')
DRIVER = DRIVER.replace('if(mode==6)raw(1)=-1',
    'if(mode==6)raw(1)=-1\nif(mode==7)amax(1)=1\nif(mode==8)vmax(1)=-1\nif(mode==9)amax(1)=ieee_value(0._dp,ieee_quiet_nan)')
DRIVER = DRIVER.replace(' call accumulate_hg(left,first,block,w,z,cd,ut,d,h,g,raw,nnew)',
    ''' call accumulate_hg(left,first,block,w,z,cd,ut,d,bh,bg,base_raw,nold)
 if(mode==10)call accumulate_summary(left,first,block,w,z,cd,ut,d,h,g,raw,amax(:n-1),vmax,nnew)
 call accumulate_summary(left,first,block,w,z,cd,ut,d,h,g,raw,amax,vmax,nnew)''')
DRIVER = DRIVER.replace("open(newunit=f,file='combined.bin'", """do i=1,n
 do k=1,r
  if(transfer(h(k,i),0_int64)/=transfer(bh(k,i),0_int64).or. &
     transfer(g(k,i),0_int64)/=transfer(bg(k,i),0_int64))error stop 'Frozen output bits changed'
 end do
end do
do k=1,2
 if(transfer(raw(k),0_int64)/=transfer(base_raw(k),0_int64))error stop 'Frozen raw bits changed'
end do
if(nnew/=nold)error stop 'Frozen coverage changed'
open(newunit=f,file='combined.bin'""")
DRIVER = DRIVER.replace('write(f)h,g,raw;', 'write(f)h,g,raw,amax,vmax;')


class ProjectionSummaryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name)
        driver = cls.base/'fixture.f90'; driver.write_text(DRIVER); cls.exe = cls.base/'fixture.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', '-J', str(cls.base),
                        *(str(R/name) for name in ('cross_projection_blocked.f90', 'cross_projection_combined.f90', 'cross_projection_summary.f90')),
                        str(driver), '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()

    def run_fixture(self, left, right, mode):
        root = self.base/f'{left}-{right}-{mode}'; root.mkdir()
        result = subprocess.run([str(self.exe), str(left), str(right), str(mode)], cwd=root,
                                capture_output=True, text=True)
        return root, result

    def test_exact_maxima_both_orientations_and_tile_tails(self):
        for left, right in ((1, 3), (33, 37), (34, 38), (35, 39)):
            root, result = self.run_fixture(left, right, 0)
            self.assertEqual(result.returncode, 0, result.stderr)
            n = left+right; maxima = [0.]*n; weighted = [0., 0.]
            for j in range(left):
                for i in range(right):
                    w = lambda k: (2*((k+1)%2)-1)/8
                    z = lambda k: 2**(k%3)-1
                    d = lambda k: (k%4)/4
                    a01 = -((13*i+7*j)%23-11)/32*w(left+i)/(1+z(j))
                    a10 = -((17*i+5*j)%29-14)/32*w(j)/(1+z(left+i))
                    maxima[left+i] = max(maxima[left+i], abs(a01))
                    maxima[j] = max(maxima[j], abs(a10))
                    weighted[0] = max(weighted[0], abs(a01*d(left+i)))
                    weighted[1] = max(weighted[1], abs(a10*d(j)))
            values = array.array('d'); values.frombytes((root/'combined.bin').read_bytes())
            self.assertEqual(values[6*n+2:].tolist(), maxima+weighted)

    def test_nondyadic_frozen_output_bits_preserved(self):
        _, result = self.run_fixture(35, 39, 1)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_stale_negative_nonfinite_and_shape_summaries_rejected(self):
        for mode in range(2, 11):
            root, result = self.run_fixture(35, 39, mode)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((root/'combined.bin').exists())


if __name__ == '__main__': unittest.main()
