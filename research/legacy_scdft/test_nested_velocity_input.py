import array
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from nested_velocity_geometry import generate


class NestedVelocityInputTests(unittest.TestCase):
    def test_insertion_only_changes_velocity_after_native_calculation(self):
        fixture='''module geometry
contains
SUBROUTINE calc_d_xi_q()
  USE kinds, ONLY : dp
  et=et0
  d2_et=7
  DEALLOCATE(et0)
END SUBROUTINE calc_d_xi_q
end module
'''
        with patch('nested_velocity_geometry.extract',return_value=fixture) as extract:
            result=generate(b'pinned source')
            extract.assert_called_once_with(b'pinned source',unshifted=True,fourth_order=True)
            self.assertIn('  et=et0\n  d2_et=7\n',result)
            self.assertIn('CALL apply_nested_velocity(nk1,nbnd,q_fflo,d_et)',result)
            restored=result.replace('  USE nested_velocity_input, ONLY : apply_nested_velocity\n','').replace('  CALL apply_nested_velocity(nk1,nbnd,q_fflo,d_et)\n','').replace('  IF(nk1/=nk2.or.nk1/=nk3.or.nks/=nk1**3) ERROR STOP \"Nested velocity needs cubic grid\"\n','')
            self.assertEqual(restored,fixture)
        with patch('nested_velocity_geometry.extract',return_value=fixture.replace('  DEALLOCATE(et0)','')):
            with self.assertRaises(ValueError):generate(b'changed')
        with self.assertRaises(ValueError):generate(b'wrong hash')

    def test_native_payload_load_and_stale_context_rejection(self):
        compiler=shutil.which('gfortran');self.assertIsNotNone(compiler)
        source=Path(__file__).resolve().parent/'nested_velocity_input.f90'
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);driver=root/'driver.f90'
            driver.write_text('''program test
 use nested_velocity_input
 implicit none
 integer :: i
 real(real64) :: velocity(2,8)
 velocity=-999
 call apply_nested_velocity(2,2,[1._real64,0._real64,0._real64],velocity)
 if(any(velocity/=reshape([(real(i,real64),i=1,16)],[2,8]))) stop 1
end program
''')
            exe=root/'test.x'
            subprocess.run([compiler,'-O2','-fcheck=all',str(source),str(driver),'-o',str(exe)],cwd=root,check=True,capture_output=True)
            control='nested-velocity-v1\n2 2 4 4\n1 0 0\n'
            payload=array.array('d',range(1,17)).tobytes()
            def execute(text=control,data=payload):
                (root/'nested-velocity.in').write_text(text);(root/'nested-velocity.bin').write_bytes(data)
                return subprocess.run([str(exe)],cwd=root,capture_output=True,text=True)
            self.assertEqual(execute().returncode,0)
            self.assertEqual(execute(control.replace('2 2 4 4','2 2 2 4')).returncode,0)
            for bad in (control.replace('v1','v0'),control.replace('2 2 4 4','4 2 4 4'),control.replace('2 2 4 4','2 2 3 4'),control.replace('2 2 4 4','2 2 4 2'),control.replace('1 0 0','0 1 0'),control+'stale\n'):
                self.assertNotEqual(execute(bad).returncode,0)
            self.assertNotEqual(execute(data=payload+b'12345678').returncode,0)
            self.assertNotEqual(execute(data=payload[:-8]).returncode,0)
            values=array.array('d',range(1,17));values[5]=float('nan')
            self.assertNotEqual(execute(data=values.tobytes()).returncode,0)
