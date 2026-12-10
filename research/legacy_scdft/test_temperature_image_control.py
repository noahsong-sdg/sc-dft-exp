from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class OrderedImageControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'kinds.f90').write_text('module kinds\n use iso_fortran_env,only:dp=>real64\nend module\n')
        (cls.root/'caller.f90').write_text('''program test
 use temperature_image_control
 implicit none
 character(1024)::g,z,q,p
 character(64)::c
 integer::first,last
 call read_control('control.in',g,z,q,c,first,last,p)
 print *,first,last
end program
''')
        cls.exe=cls.root/'control.x'
        subprocess.run(['gfortran','-O2','-fcheck=all',str(cls.root/'kinds.f90'),str(R/'temperature_trial_q.f90'),
                        str(R/'temperature_image_control.f90'),str(cls.root/'caller.f90'),'-o',str(cls.exe)],
                       cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def execute(self,rows='1 8192',previous='-',header='temperature-2K-ordered-images-v1',context=None,trailer=''):
        text=f'{header}\n/g\n/z\n/q\n'+('a'*64 if context is None else context)+f'\n{rows}\n{previous}\n'+trailer
        (self.root/'control.in').write_text(text)
        return subprocess.run([self.exe],cwd=self.root,capture_output=True).returncode

    def test_first_continuation_and_short_final_ranges(self):
        for rows,previous in (('1 8192','-'),('8193 16384','/prior'),('65537 66867','/prior')):
            self.assertEqual(self.execute(rows,previous),0)

    def test_stale_pilot_old_temperature_bad_digest_trailer_rejected(self):
        for kwargs in (dict(header='temperature-2K-trial-image-pilot-v1'),dict(header='temperature-8K-ordered-images-v1'),
                       dict(context='a'*65),dict(context='z'*64),dict(trailer='extra\n')):
            self.assertNotEqual(self.execute(**kwargs),0)

    def test_range_alignment_size_and_predecessor_boundary_rejected(self):
        for rows,previous in (('0 64','-'),('1 8256','-'),('1 63','-'),('64 128','/prior'),
                              ('1 64','/prior'),('65 128','-'),('65537 66868','/prior')):
            self.assertNotEqual(self.execute(rows,previous),0)


if __name__=='__main__':unittest.main()
