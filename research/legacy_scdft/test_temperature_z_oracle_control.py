from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent
CALLER='''program test
 use temperature_z_oracle_control
 implicit none
 character(1024)::geometry,completed
 character(64)::context
 call read_oracle_control('control.in',geometry,completed,context)
 print *,trim(geometry),trim(completed),context
end program
'''


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class OracleControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'caller.f90').write_text(CALLER);cls.exe=cls.root/'control.x'
        subprocess.run(['gfortran','-O2','-fcheck=all',str(R/'temperature_z_oracle_control.f90'),
                        str(cls.root/'caller.f90'),'-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def execute(self,text):
        (self.root/'control.in').write_text(text)
        return subprocess.run([self.exe],cwd=self.root,capture_output=True,text=True)

    def test_exact_2k_schema_and_digest_round_trip(self):
        context='ab0123456789cdef'*4
        p=self.execute(f'temperature-2K-Z-oracle-v1\n/geometry\n/completed\n{context}\n')
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn(context,p.stdout)
        self.assertIn('/geometry/completed',p.stdout.replace(' ',''))

    def test_old_schema_trailing_data_missing_roots_and_truncated_digest_reject(self):
        valid='temperature-2K-Z-oracle-v1\n/geometry\n/completed\n'+64*'a'+'\n'
        for text in ('/geometry\n/completed\n',valid.replace('2K','8.05K'),valid+'trailing\n',
                     valid.replace('/geometry',''),valid.replace('/completed',''),
                     valid.replace(64*'a',63*'a'),valid.replace(64*'a',65*'a'),
                     valid.replace(64*'a','g'+63*'a')):
            with self.subTest(text=text):self.assertNotEqual(self.execute(text).returncode,0)


if __name__=='__main__':unittest.main()
