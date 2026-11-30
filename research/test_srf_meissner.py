"""Uniform bulk, time reversal and Maxwell checks for the half-space pilot."""
import math
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


spec = importlib.util.spec_from_file_location('bcs_reference',Path(__file__).parent/'srf/bcs_reference.py')
bcs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bcs)


class MeissnerPilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory(prefix='srf-meissner-test-')
        cls.binary = Path(cls.directory.name)/'meissner'
        libraries = ['-framework','Accelerate'] if sys.platform == 'darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O2','-Wall','-Wextra','-Werror','-fcheck=all',
            str(Path(__file__).parent/'srf/meissner_pilot.f90'),'-o',str(cls.binary),*libraries],
            check=True,capture_output=True,text=True)

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def run_case(self, momentum):
        completed = subprocess.run([str(self.binary),'12','4','4','16',str(momentum),'8'],
            check=True,capture_output=True,text=True,timeout=10)
        head,body = completed.stdout.split('profile: x gap Q current field_signed\n')
        values = {key:float(value) for key,value in (line.split('=') for line in head.splitlines()
            if '=' in line and not line.startswith('iteration='))}
        self.assertLess(values['final_residual'],1e-8)
        return values,[list(map(float,line.split())) for line in body.splitlines()]

    def test_thermodynamic_field_independent_formulations(self):
        values,_ = self.run_case(0)
        frequency = bcs.matsubara_field_ratio(.2,values['bulk_gap'])
        energy = bcs.free_energy_field_ratio(.2,values['bulk_gap'])
        self.assertAlmostEqual(frequency,energy,places=7)
        self.assertGreater(energy,.9567)
        self.assertLess(energy,.9569)
        # Low-T BCS normal-state entropy gives this analytic leading correction.
        t=.1*math.exp(.5772156649015329)/math.pi
        self.assertAlmostEqual(bcs.free_energy_field_ratio(.1,1)**2,
                               1-2*math.pi**2*t*t/3,places=7)

    def test_existing_stale_receipt_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            receipt = Path(directory)/'existing.json'
            receipt.write_text('prior-format or incomplete receipt')
            completed = subprocess.run([sys.executable,
                str(Path(__file__).parent/'srf/run_meissner_pilot.py'),
                '--output',str(receipt)],capture_output=True,text=True,timeout=5)
            self.assertNotEqual(completed.returncode,0)
            self.assertIn('Existing receipts retained',completed.stderr)
            self.assertEqual(receipt.read_text(),'prior-format or incomplete receipt')

    def test_zero_field_uniform_bulk(self):
        values,profile = self.run_case(0)
        self.assertGreater(values['bulk_gap'],.9998)
        self.assertLess(values['bulk_gap'],1)
        for x,gap,q,current,field in profile:
            self.assertAlmostEqual(gap,values['bulk_gap'],places=12)
            self.assertEqual((q,current,field),(0,0,0))

    def test_finite_field_time_reversal_and_maxwell(self):
        positive,plus = self.run_case(.8)
        negative,minus = self.run_case(-.8)
        self.assertAlmostEqual(positive['surface_gap'],negative['surface_gap'],places=10)
        self.assertLess(positive['surface_gap'],positive['bulk_gap'])
        kappa=positive['kappa0'];h=plus[1][0]-plus[0][0]
        for first,second in zip(plus,minus):
            self.assertAlmostEqual(first[1],second[1],places=10)
            for j in [2,3,4]:
                self.assertAlmostEqual(first[j],-second[j],places=10)
        for i in range(1,len(plus)-1):
            residual=(plus[i-1][2]-2*plus[i][2]+plus[i+1][2])/h**2
            residual+=math.sqrt(6)/(math.pi*kappa*kappa)*plus[i][3]
            self.assertLess(abs(residual),1e-8)
        self.assertAlmostEqual(plus[0][2],.8,places=12)
        self.assertEqual(plus[-1][2],0)
        self.assertAlmostEqual(plus[-1][1],positive['bulk_gap'],places=12)


if __name__ == '__main__':
    unittest.main()
