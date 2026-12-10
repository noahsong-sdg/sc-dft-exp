from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent
SUPPORT='''module kinds
 use iso_fortran_env,only:dp=>real64
end module
program test
 use temperature_z_control
 implicit none
 character(1024) :: geometry,previous
 character(64) :: context
 character(32) :: mode
 integer :: first,last
 real(dp) :: temperature
 call read_temperature_control('control.in',geometry,context,temperature,first,last,previous,mode)
 print *,temperature,first,last,trim(mode)
end program
'''


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class TemperatureControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'kinds.f90').write_text(SUPPORT.split('program test')[0])
        (cls.root/'caller.f90').write_text('program test'+SUPPORT.split('program test')[1])
        cls.exe=cls.root/'control.x'
        subprocess.run(['gfortran','-O2','-fcheck=all',str(cls.root/'kinds.f90'),
                        str(R/'temperature_z_control.f90'),str(cls.root/'caller.f90'),'-o',str(cls.exe)],
                       cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def control(self,temperature='2',first=1,last=256,previous='-',mode='qualify',header='temperature-Z-control-v1'):
        return f'{header}\n/frozen/geometry\n'+64*'a'+f'\n{temperature}\n{first} {last}\n{previous}\n{mode}\n'

    def execute(self,text):
        (self.root/'control.in').write_text(text)
        return subprocess.run([self.exe],cwd=self.root,capture_output=True,text=True)

    def test_registered_temperatures_and_contiguous_sweep_boundary(self):
        for t in ('2','4','8.05'):
            self.assertEqual(self.execute(self.control(t)).returncode,0)
        self.assertEqual(self.execute(self.control('2',257,8448,'/same-beta-parent','sweep')).returncode,0)

    def test_stale_schema_unknown_beta_domain_and_unbounded_work_reject(self):
        for text in (self.control().replace(64*'a',65*'a'),self.control().replace(64*'a','g'+63*'a'),
                     self.control(header='fresh-Z-sweep-control-v1'),self.control('nan'),self.control('3'),
                     self.control(last=16),self.control(first=257,last=512),self.control(mode='other'),
                     self.control('2',1,8193,'-','sweep'),self.control('2',257,512,'-','sweep'),
                     self.control('2',1,256,'/wrong-parent','sweep'),self.control()+'trailing\n'):
            with self.subTest(text=text):self.assertNotEqual(self.execute(text).returncode,0)


if __name__=='__main__':unittest.main()
