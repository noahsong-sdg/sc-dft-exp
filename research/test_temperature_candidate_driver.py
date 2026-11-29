from pathlib import Path
import math
import shutil
import struct
import subprocess
import tempfile
import unittest

from temperature_z_run import expected_beta
from temperature_candidate_readback import readback

R=Path(__file__).resolve().parent


class TemperatureCandidateDriverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name).resolve()
        (cls.root/'kinds.f90').write_text('module kinds\n use iso_fortran_env,only:dp=>real64\nend module\n')
        (cls.root/'constants.f90').write_text('module constants\n use kinds\n real(dp),parameter::RYTOEV=13.605693122994017_dp, &\n K_BOLTZMANN_RY=1.380649e-23_dp/(4.3597447222071e-18_dp/2)\nend module\n')
        cls.exe=cls.root/'candidate.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffree-line-length-none','-fcheck=all',
                        str(cls.root/'kinds.f90'),str(cls.root/'constants.f90'),str(R/'reduced_nonlinear_core.f90'),
                        str(R/'temperature_candidate_driver.f90'),'-llapack','-lblas','-o',str(cls.exe)],
                       cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def setUp(self):
        self.temp_case=tempfile.TemporaryDirectory(dir=self.root);self.addCleanup(self.temp_case.cleanup)
        self.case=Path(self.temp_case.name);self.basis=self.case/'basis';self.geometry=self.case/'geometry'
        self.basis.mkdir();self.geometry.mkdir();self.context='a'*64;self.number=0
        (self.basis/'basis.meta').write_text(f'tc-basis-v1\n2 2\n{expected_beta(2):.17g}\n{self.context}\n1 10 10 2 1 1\n')
        (self.basis/'basis.bin').write_bytes(struct.pack('<8d',1,0,0,1,0,1.1,1.2,0))
        (self.geometry/'native-init.meta').write_text('native-init-v1; arrays are native binary64/int32, Fortran order\n1 1 1 1 1 1 1\n1 1e-7 1e-7 1 1 1 1\nT\n')
        payload=bytearray(112);struct.pack_into('<2d',payload,48,1,1)
        (self.geometry/'native-init.bin').write_bytes(payload)
        self.old=self.case/'old-gap.bin';self.old.write_bytes(struct.pack('<2d',1e-5,1e-5))

    def execute(self,beta=None,trailer='',context=None):
        self.number+=1;root=self.case/f'run{self.number}';root.mkdir()
        control=f'temperature-2K-nonlinear-warm-start-v1\n{self.basis}\n{self.geometry}\n{self.old}\n{context or self.context}\n'
        control+=f'{expected_beta(2) if beta is None else beta:.17g} {expected_beta(8.05):.17g}\n'+trailer
        (root/'temperature-candidate-control.in').write_text(control)
        done=subprocess.run([self.exe],cwd=root,capture_output=True,text=True)
        (root/'native.log').write_text(done.stdout+done.stderr)
        return done,root

    def test_two_warm_starts_match_independent_full_nonsymmetric_equations(self):
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        raw=(root/'temperature-candidate.bin').read_bytes();self.assertEqual(len(raw),64)
        values=struct.unpack('<8d',raw);beta=expected_beta(2)
        for d1,d2 in (values[4:6],values[6:8]):
            self.assertGreater(min(d1,d2),1e-6)
            self.assertAlmostEqual(d1,1.2*2/beta*math.tanh(beta*d2/2),delta=2e-13)
            self.assertAlmostEqual(d2,1.1*2/beta*math.tanh(beta*d1/2),delta=2e-13)
        starts=struct.unpack('<4d',(root/'start-coefficients.bin').read_bytes())
        for j,amplitude in enumerate((1,2)):
            expected=2/beta*math.tanh(beta*amplitude/(1000*13.605693122994017)/2)
            for actual in starts[2*j:2*j+2]:self.assertAlmostEqual(actual,expected,delta=1e-18)
        self.assertIn('TEMPERATURE_2K_NONLINEAR_CANDIDATE_PASS',done.stdout)

    def test_stale_temperature_context_and_control_trailer_reject(self):
        for kwargs in (dict(beta=expected_beta(8.05)),dict(context='b'*64),dict(trailer='unexpected\n')):
            done,_=self.execute(**kwargs);self.assertNotEqual(done.returncode,0)
        meta=self.basis/'basis.meta';meta.write_text(meta.read_text().replace(f'{expected_beta(2):.17g}',f'{expected_beta(8.05):.17g}'))
        done,_=self.execute();self.assertNotEqual(done.returncode,0)

    def test_normal_root_and_corrupt_old_gap_are_not_promoted(self):
        (self.basis/'basis.bin').write_bytes(struct.pack('<8d',1,0,0,1,.7,0,0,.8))
        done,_=self.execute();self.assertNotEqual(done.returncode,0)
        self.assertIn('zero/nonconventional',done.stderr)
        self.old.write_bytes(struct.pack('<2d',float('nan'),1e-5))
        done,_=self.execute();self.assertNotEqual(done.returncode,0)
        self.assertIn('Nonfinite warm-start',done.stderr)

    def test_independent_streamed_readback_qualifies_only_reduced_candidates(self):
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        result=readback(root,self.basis,self.geometry,self.old,self.context)
        self.assertTrue(result['reduced_candidate_verified'])
        self.assertFalse(result['full_native_residual_verified'])
        self.assertFalse(result['full_space_conditioning_verified'])
        self.assertLess(result['cross_start_relative_gap_difference'],1e-8)

    def test_stale_serialized_temperature_and_changed_start_amplitude_reject(self):
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        path=root/'temperature-candidate.meta';original=path.read_text()
        lines=original.splitlines()
        for index,replacement in ((2,' '.join([str(expected_beta(8.05)),*lines[2].split()[1:]])),
                                  (3,'b'*64),(4,' '.join(['1.5',*lines[4].split()[1:]]))):
            bad=lines.copy();bad[index]=replacement;path.write_text('\n'.join(bad)+'\n')
            with self.assertRaises(ValueError):readback(root,self.basis,self.geometry,self.old,self.context)
        path.write_text(original)

    def test_fabricated_final_or_starting_coefficients_cannot_pass_serialized_summary(self):
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        for name in ('temperature-candidate.bin','start-coefficients.bin'):
            path=root/name;original=path.read_bytes();old=struct.unpack_from('<d',original)[0]
            path.write_bytes(struct.pack('<d',old+1e-7)+original[8:])
            try:
                with self.assertRaisesRegex(ValueError,'projection mismatch'):
                    readback(root,self.basis,self.geometry,self.old,self.context)
            finally:path.write_bytes(original)


if __name__=='__main__':unittest.main()
