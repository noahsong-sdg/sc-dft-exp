"""Independent checks for the new clean nonlocal kernel conventions."""
import importlib.util
import math
import subprocess
import tempfile
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('srf_pilot', Path(__file__).parent/'srf/run_transport_pilot.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


class NonlocalKernelTests(unittest.TestCase):
    def test_spatial_transport_against_linear_kernel(self):
        with tempfile.TemporaryDirectory(prefix='srf-test-') as directory:
            binary = Path(directory)/'transport'
            subprocess.run(['gfortran','-O2','-Wall','-Wextra','-fcheck=all',
                str(Path(__file__).parent/'srf/transport_pilot.f90'),'-o',str(binary)],
                check=True,capture_output=True,text=True)
            completed = subprocess.run([str(binary),'64','8','8','32','0.0001'],
                check=True,capture_output=True,text=True,timeout=15)
            values = dict(line.split('=') for line in completed.stdout.splitlines())
            self.assertLess(float(values['relative_transport_error']),.001)

    def test_zero_temperature_local_normalization(self):
        self.assertAlmostEqual(pilot.zero_temperature_kernel(0), 1, places=12)
        self.assertAlmostEqual(pilot.kernel(.02, 0), 1, places=5)

    def test_angular_reduction_against_direct_quadrature(self):
        t = .2*math.exp(.5772156649015329)/math.pi
        direct = 0
        for n in range(64):
            s = math.hypot((2*n+1)*math.pi*t, 1)
            direct += pilot.simpson(lambda mu: 1.5*(1-mu*mu)/(s*(s*s+(math.pi*mu/2)**2)),256)
        self.assertAlmostEqual(2*math.pi*t*direct, pilot.kernel(.2,1,64), places=9)

    def test_zero_temperature_independent_frequency_integral(self):
        # Leading omitted Matsubara tail scales as N^-2; cancel it explicitly.
        fine = pilot.kernel(.02,1,8192)
        coarse = pilot.kernel(.02,1,4096)
        extrapolated = (4*fine-coarse)/3
        self.assertAlmostEqual(extrapolated,pilot.zero_temperature_kernel(1),places=9)
        self.assertLess(pilot.kernel(.2,1),pilot.kernel(.2,0))
        self.assertAlmostEqual(pilot.kernel(.2,1e-7),pilot.kernel(.2,0),places=12)


if __name__ == '__main__':
    unittest.main()
