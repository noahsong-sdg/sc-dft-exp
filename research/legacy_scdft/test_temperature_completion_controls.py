"""Native complete-prefix checks against independent nonsymmetric dense sums."""
import math
from pathlib import Path
import shutil
import struct
import subprocess
import unittest
from test_temperature_residual_apply import ResidualApplyTests, R


class CompletionControlsTests(ResidualApplyTests):
    @classmethod
    def setUpClass(cls):
        ResidualApplyTests.setUpClass.__func__(cls)
        p=cls.root/'caller.f90';s=p.read_text().replace(' use temperature_residual_apply',
            ' use temperature_residual_apply\n use temperature_completion_controls')
        s=s.replace(" call apply_rows('out',repeat('a',64),first,last,trim(previous),chi)",
            " call apply_rows('out',repeat('a',64),first,last,trim(previous),chi)\n"+
            " if(first>1.and.last==ngap(1))call qualify_completion('out',repeat('a',64),first-1,chi)")
        p.write_text(s)
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-ffree-line-length-none','-fcheck=all',
            str(cls.root/'stubs.f90'),str(R/'portable_gap/linear_image_checkpoint.f90'),
            str(R/'temperature_residual_apply.f90'),str(R/'temperature_completion_controls.f90'),str(p),
            '-lblas','-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    def test_complete_right_sums_include_imported_prefix(self):
        first,seed=self.execute((130,133),1,64);self.assertEqual(first.returncode,0,first.stderr)
        done,out=self.execute((130,133),65,130,str(seed/'checkpoint-000064'))
        self.assertEqual(done.returncode,0,done.stderr)
        values=struct.unpack('=18d',(out.parent/'completion-controls.bin').read_bytes())
        expected=[]
        for i in (1,32,64,65,97,130):
            expected.append(math.fsum((.1*i+.03*j)*(-.002*j) for j in range(1,134)))
        for j in (1,66,133):
            expected.append(math.fsum((-.02*i+.05*j)*(.001*i) for i in range(1,131)))
        for want,uncached,tiled in zip(expected,values[:9],values[9:]):
            self.assertAlmostEqual(want,uncached,places=11)
            self.assertAlmostEqual(want,tiled,places=11)
        self.assertNotAlmostEqual(values[6],math.fsum((-.02*i+.05)*(.001*i) for i in range(65,131)),places=8)

    def test_corrupt_imported_complete_left_or_partial_right_fails(self):
        for index in (0,133):
            with self.subTest(index=index):
                first,seed=self.execute((130,133),1,64);self.assertEqual(first.returncode,0)
                path=seed/'checkpoint-000064/linear-image-checkpoint.bin'
                values=list(struct.unpack('=266d',path.read_bytes()));values[index]+=.01
                path.write_bytes(struct.pack('=266d',*values))
                done,out=self.execute((130,133),65,130,str(seed/'checkpoint-000064'))
                self.assertNotEqual(done.returncode,0)
                self.assertIn('Complete imported/new controls failed',done.stderr)
                self.assertFalse((out.parent/'completion-controls.bin').exists())


if __name__=='__main__':unittest.main()
