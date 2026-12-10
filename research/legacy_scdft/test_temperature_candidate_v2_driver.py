"""Replay the real Fortran writer/reader boundary, retaining frozen-v1 controls."""
import shutil
import subprocess
import unittest

import test_temperature_candidate_driver as fixtures


class CandidateSerializationV2Tests(fixtures.TemperatureCandidateDriverTests):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.old_exe=cls.exe;cls.exe=cls.root/'candidate-v2.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffree-line-length-none','-fcheck=all',
                        str(cls.root/'kinds.f90'),str(cls.root/'constants.f90'),
                        str(fixtures.R/'reduced_nonlinear_core.f90'),str(fixtures.R/'temperature_candidate_driver_v2.f90'),
                        '-llapack','-lblas','-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)
        (cls.root/'writer.f90').write_text('program writer\n write(*,*) .true.\nend program\n')
        cls.writer=cls.root/'writer.x'
        subprocess.run([shutil.which('gfortran'),str(cls.root/'writer.f90'),'-o',str(cls.writer)],
                       cwd=cls.root,check=True,capture_output=True)

    def test_actual_list_directed_writer_passes_v2_and_reproduces_v1_failure(self):
        flag=subprocess.check_output([self.writer],text=True).splitlines()[0]
        self.assertEqual(flag.strip(),'T');self.assertNotEqual(flag,'T')
        path=self.geometry/'native-init.meta';lines=path.read_text().splitlines();lines[3]=flag
        path.write_text('\n'.join(lines)+'\n')
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        result=fixtures.readback(root,self.basis,self.geometry,self.old,self.context)
        self.assertTrue(result['reduced_candidate_verified'])
        corrected=self.exe;self.exe=self.old_exe
        try:
            old,_=self.execute();self.assertNotEqual(old.returncode,0)
            self.assertIn('Candidate initialization convention',old.stderr)
        finally:self.exe=corrected
        for bad in (' F','not-true'):
            lines[3]=bad;path.write_text('\n'.join(lines)+'\n')
            done,_=self.execute();self.assertNotEqual(done.returncode,0)
            self.assertIn('Candidate initialization convention',done.stderr)


if __name__=='__main__':unittest.main()
