import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from temperature_trial_source import copy_q

R=Path(__file__).resolve().parent
CALLER='''module kinds
 use iso_fortran_env,only:dp=>real64
end module
program test
 use temperature_trial_q
 implicit none
 real(dp)::q(30,2,51),orth
 character(1024)::g,z,t
 character(64)::context
 call read_pilot_control('control.in',g,z,t,context)
 call read_trial_Q('.',[29,30,30],1._dp,q,orth)
 print *,orth,q(1,1,1)
end program
'''


class QCopyTests(unittest.TestCase):
    def test_q_only_copy_does_not_read_old_images_and_rejects_stale_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'basis.bin';source.write_bytes(b'Q'*32+b'A'*32)
            copy_q(source,root/'Q.bin',2,2)
            self.assertEqual((root/'Q.bin').read_bytes(),b'Q'*32)
            source.write_bytes(b'Q'*32)
            with self.assertRaises(ValueError):copy_q(source,root/'bad.bin',2,2)


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class NativeTrialQTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'kinds.f90').write_text(CALLER.split('program test')[0])
        (cls.root/'caller.f90').write_text('program test'+CALLER.split('program test')[1]);cls.exe=cls.root/'q.x'
        subprocess.run(['gfortran','-O2','-fcheck=all',str(cls.root/'kinds.f90'),str(R/'temperature_trial_q.f90'),
                        str(cls.root/'caller.f90'),'-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def setUp(self):
        self.meta='cross-temperature-trial-Q-v1\n29 30 30 51\n1\n'+('a'*64+'\n')*3
        self.control='temperature-2K-trial-image-pilot-v1\n/g\n/z\n/q\n'+'b'*64+'\n'
        q=array.array('d',[0.])*(60*51)
        for j in range(51):q[60*j+(j if j<29 else j+1)]=1.
        self.payload=q.tobytes()

    def execute(self,meta=None,control=None,payload=None):
        (self.root/'trial-Q.meta').write_text(self.meta if meta is None else meta)
        (self.root/'control.in').write_text(self.control if control is None else control)
        (self.root/'trial-Q.bin').write_bytes(self.payload if payload is None else payload)
        return subprocess.run([self.exe],cwd=self.root,capture_output=True,text=True)

    def test_valid_q_source_and_target_control(self):self.assertEqual(self.execute().returncode,0)

    def test_stale_schema_temperature_shape_identity_or_trailer_rejected(self):
        for meta in (self.meta.replace('cross-temperature-trial-Q-v1','tc-basis-v1'),
                     self.meta.replace('\n1\n','\n2\n'),self.meta.replace('30 51','30 50'),
                     self.meta.replace('a'*64,'a'*65),self.meta+'trailing\n'):
            with self.subTest(meta=meta):self.assertNotEqual(self.execute(meta=meta).returncode,0)
        for control in (self.control.replace('2K','8.05K'),self.control.replace('b'*64,'b'*65),
                        self.control.replace('/q',''),self.control+'trailing\n'):
            with self.subTest(control=control):self.assertNotEqual(self.execute(control=control).returncode,0)

    def test_old_images_nonfinite_padding_and_lost_orthogonality_rejected(self):
        candidates=[self.payload*2,self.payload[:-8]]
        for index,value in ((0,float('nan')),(29,1.),(0,2.)):
            q=array.array('d');q.frombytes(self.payload);q[index]=value;candidates.append(q.tobytes())
        for payload in candidates:
            with self.subTest(length=len(payload)):self.assertNotEqual(self.execute(payload=payload).returncode,0)


if __name__=='__main__':unittest.main()
