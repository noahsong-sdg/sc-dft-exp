"""Native record/transform/hash-input tests. Capture backend is NOT SHA validation."""
import array
import hashlib
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest

from selected_band_material import selected_digest

R=Path(__file__).resolve().parent
CAPTURE=r'''
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int sequence=0;
int hash_stream_begin(void **h) {
 char name[64]; snprintf(name,sizeof(name),"hash-input-%d.bin",sequence++);
 *h=fopen(name,"wb");return *h?0:1;
}
int hash_stream_update(void *h,const double *x,const int64_t *n) {
 return fwrite(x,sizeof(double),*n,(FILE*)h)==(size_t)*n?0:1;
}
int hash_stream_finish(void *h,char digest[64]) {
 int result=fclose((FILE*)h);memset(digest,'0',64);return result;
}
'''
DRIVER='''module kinds
 use iso_fortran_env,only:dp=>real64
end module
'''
CALLER='''program fixture
 use kinds
 use selected_band_coulomb
 implicit none
 real(dp),allocatable :: values(:,:,:,:)
 real(dp) :: bg(3,3),q(3,2)
 character(64) :: expected,sha,arg
 integer :: band,u
 logical :: lz
 bg=0;bg(1,1)=1;bg(2,2)=1;bg(3,3)=1
 q(:,1)=.25_dp;q(:,2)=.75_dp
 call get_command_argument(1,arg);read(arg,*) band
 call get_command_argument(2,arg);read(arg,*) lz
 call get_command_argument(3,expected)
 call read_selected_band('./','test',3,8,2,2,[2,2,2],bg,q,band,lz,expected,values,sha)
 open(newunit=u,file='selected.bin',access='stream',form='unformatted',status='new')
 write(u) values
 close(u)
end program
'''


def record(data):
    return struct.pack('<i',len(data))+data+struct.pack('<i',len(data))


def fixture(root,lz=True):
    full=array.array('d');selected=array.array('d')
    for iq in range(2):
        channels=[array.array('d'),array.array('d')]
        for k in range(8):
            for target in range(3):
                for partner in range(3):
                    p=[10000*iq+1000*target+100*partner+10*k+c+.25 for c in range(2)]
                    s=[-100*iq-10*target-partner-k/16-c/32 for c in range(2)]
                    channels[0].extend(p);channels[1].extend(s)
                    transformed=[a+b for a,b in zip(p,s)]+([2*b-(a+b) for a,b in zip(p,s)] if lz else s)
                    full.extend(transformed)
                    if target==1:selected.extend(transformed)
        payload=record(struct.pack('<3i',2,2,2))+record(struct.pack('<i',3))
        payload+=record(struct.pack('<3d',*([.25+.5*iq]*3)))+record(struct.pack('<i',2))
        payload+=b''.join(record(x.tobytes()) for x in channels)
        (root/f'test.vel{iq+1}').write_bytes(payload)
    return full.tobytes(),selected.tobytes()


@unittest.skipUnless(shutil.which('gfortran') and shutil.which('cc'),'Native fixture compilers required')
class SelectedBandCoulombTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'kinds.f90').write_text(DRIVER);(cls.root/'capture.c').write_text(CAPTURE)
        (cls.root/'fixture.f90').write_text(CALLER)
        subprocess.run(['cc','-c',str(cls.root/'capture.c'),'-o',str(cls.root/'capture.o')],check=True,capture_output=True)
        cls.exe=cls.root/'fixture.x'
        subprocess.run(['gfortran','-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
                        str(cls.root/'kinds.f90'),str(R/'portable_gap/streamed_coulomb.f90'),
                        str(R/'portable_gap/selected_band_coulomb.f90'),str(cls.root/'fixture.f90'),
                        str(cls.root/'capture.o'),'-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def run_case(self,root,band=2,lz=True,expected='0'*64):
        return subprocess.run([str(self.exe),str(band),'T' if lz else 'F',expected],cwd=root,capture_output=True)

    def test_both_channels_all_partners_and_exact_whole_hash_input(self):
        for lz in (True,False):
            with tempfile.TemporaryDirectory() as directory:
                root=Path(directory);full,selected=fixture(root,lz)
                done=self.run_case(root,lz=lz);self.assertEqual(done.returncode,0,done.stderr)
                self.assertEqual((root/'selected.bin').read_bytes(),selected)
                self.assertEqual((root/'hash-input-0.bin').read_bytes(),full)
                self.assertEqual((root/'hash-input-1.bin').read_bytes(),selected)
                self.assertEqual(selected_digest([root/'test.vel1',root/'test.vel2'],3,8,2,[2,2,2],2,lz),
                                 hashlib.sha256(selected).hexdigest())

    def test_stale_truncated_extra_nonfinite_and_wrong_identity_reject(self):
        for case in ('grid','band','q','marker','truncated','extra','nonfinite','identity','target'):
            with self.subTest(case=case),tempfile.TemporaryDirectory() as directory:
                root=Path(directory);fixture(root);p=root/'test.vel1';data=bytearray(p.read_bytes())
                if case=='grid':data[4:8]=struct.pack('<i',3)
                if case=='band':data[24:28]=struct.pack('<i',4)
                if case=='q':data[36:44]=struct.pack('<d',.5)
                if case=='marker':data[76:80]=struct.pack('<i',123)
                if case=='truncated':data=data[:-11]
                if case=='extra':data+=b'x'
                if case=='nonfinite':data[80:88]=struct.pack('<d',float('nan'))
                p.write_bytes(data)
                done=self.run_case(root,band=4 if case=='target' else 2,expected='1'*64 if case=='identity' else '0'*64)
                self.assertNotEqual(done.returncode,0)
                self.assertFalse((root/'selected.bin').exists())


if __name__=='__main__':unittest.main()
