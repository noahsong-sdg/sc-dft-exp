"""Joint column summaries: frozen outputs and independent ordered contractions."""
import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_cross_projection_summary import DRIVER as BASE

R=Path(__file__).resolve().parent
DRIVER=BASE.replace('use cross_projection_summary,only:accumulate_summary',
                    'use cross_projection_joint,only:accumulate_joint')
DRIVER=DRIVER.replace('bh(:,:),bg(:,:)', 'bh(:,:),bg(:,:),qd(:,:),p(:,:),cs(:)')
DRIVER=DRIVER.replace('allocate(amax(n),bh(r,n),bg(r,n));',
                      'allocate(qd(r,n),p(r,n),cs(n));qd=cd+ut/8;p=0;cs=0\nallocate(amax(n),bh(r,n),bg(r,n));')
DRIVER=DRIVER.replace('if(mode==9)amax(1)=ieee_value(0._dp,ieee_quiet_nan)',
'''if(mode==9)amax(1)=ieee_value(0._dp,ieee_quiet_nan)
if(mode==11)p(1,1)=1
if(mode==12)cs(1)=-1
if(mode==13)qd(1,1)=ieee_value(0._dp,ieee_quiet_nan)
if(mode==14)cs(1)=ieee_value(0._dp,ieee_quiet_nan)
if(mode==15)cs(1)=1''')
DRIVER=DRIVER.replace('call accumulate_summary','call accumulate_joint')
DRIVER=DRIVER.replace('cd,ut,d,h,g,raw,amax', 'cd,ut,qd,d,h,g,p,raw,amax')
DRIVER=DRIVER.replace('vmax,nnew)', 'vmax,cs,nnew)')
DRIVER=DRIVER.replace(' call accumulate_joint(left,first,block,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,cs,nnew)',
''' if(mode==16)call accumulate_joint(left,first,block,w,z,cd,ut,qd(:,:n-1),d,h,g,p,raw,amax,vmax,cs,nnew)
 if(mode==17)call accumulate_joint(left,first,block,w,z,cd,ut,qd,d,h,g,p(:,:n-1),raw,amax,vmax,cs,nnew)
 if(mode==18)call accumulate_joint(left,first,block,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,cs(:n-1),nnew)
 call accumulate_joint(left,first,block,w,z,cd,ut,qd,d,h,g,p,raw,amax,vmax,cs,nnew)''')
DRIVER=DRIVER.replace('write(f)h,g,raw,amax,vmax;', 'write(f)h,g,raw,amax,vmax,p,cs;')


class JointProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.base=Path(cls.temp.name)
        driver=cls.base/'fixture.f90';driver.write_text(DRIVER);cls.exe=cls.base/'fixture.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all',
                        '-ffree-line-length-none','-J',str(cls.base),
                        *(str(R/name) for name in ('cross_projection_blocked.f90',
                          'cross_projection_combined.f90','cross_projection_joint.f90')),
                        str(driver),'-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def fixture(self,left,right,mode):
        root=self.base/f'{left}-{right}-{mode}';root.mkdir()
        result=subprocess.run([str(self.exe),str(left),str(right),str(mode)],cwd=root,capture_output=True,text=True)
        return root,result

    def test_ordered_new_contractions_squares_and_frozen_outputs(self):
        for left,right in ((1,3),(33,37),(34,38),(35,39)):
            root,result=self.fixture(left,right,0)
            self.assertEqual(result.returncode,0,result.stderr)
            n=left+right;p=[0.]*(3*n);cs=[0.]*n
            def qd(k,i):return ((7*i+3*k)%17-8)/64*(i%4)/4+((5*i+7*k)%19-9)/256
            def w(i):return (2*((i+1)%2)-1)/8
            def z(i):return 2**(i%3)-1
            # Each column reduction follows increasing output index, independently of tiles.
            for j in range(left):
                for i in range(right):
                    a01=-((13*i+7*j)%23-11)/32*w(left+i)/(1+z(j))
                    a10=-((17*i+5*j)%29-14)/32*w(j)/(1+z(left+i))
                    cs[left+i]+=a01*a01;cs[j]+=a10*a10
                    for k in range(3):
                        p[3*(left+i)+k]+=qd(k,j)*a01
                        p[3*j+k]+=qd(k,left+i)*a10
            values=array.array('d');values.frombytes((root/'combined.bin').read_bytes())
            self.assertEqual(values[7*n+4:].tolist(),p+cs)

    def test_nondyadic_frozen_order_preserved(self):
        _,result=self.fixture(35,39,1)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_stale_missing_invalid_inputs_rejected(self):
        for mode in range(2,19):
            root,result=self.fixture(35,39,mode)
            self.assertNotEqual(result.returncode,0)
            self.assertFalse((root/'combined.bin').exists())


if __name__=='__main__':unittest.main()
