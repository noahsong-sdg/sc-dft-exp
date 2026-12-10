"""Native startup lifecycle and explicit two-pass source selection."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import test_temperature_residual_driver_v2 as lifecycle

R = Path(__file__).resolve().parent


class TemperatureCompactDriverTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Reuse the proven allocation-order fixture; keep frozen tests intact.
        lifecycle.ResidualDriverLifecycleTests.setUpClass()
        cls.root = lifecycle.ResidualDriverLifecycleTests.root
        stubs = (cls.root/'stubs.f90').read_text()
        start = stubs.index('module temperature_residual_apply\n')
        end = stubs.index('subroutine read_file_new(need)', start)
        stubs = stubs[:start]+'''module full_nonlinear_probe
contains
 subroutine run_full_map(weights)
 use sctk_val
 use constants,only:K_BOLTZMANN_RY
 real(dp),intent(in)::weights(:,:)
 if(beta/=1._dp/(2._dp*K_BOLTZMANN_RY).or.zero_kelvin)error stop 'Wrong compact temperature'
 if(any(Z/=2).or.any(delta/=1.e-4_dp))error stop 'Wrong compact handoff'
 if(any(weights/=delta))error stop 'Wrong compact input shape/state'
 print *,'MATCHED_COMPACT_STATE'
 end subroutine
end module
'''+stubs[end:]
        stubs = stubs.replace(' full=2\n', " if(root/='/z')error stop 'Wrong Z root'\n full=2\n")
        stubs = stubs.replace(' gap=1.e-4_dp\n',
                              " if(root/='/c'.or.context/=repeat('a',64))error stop 'Wrong candidate handoff'\n gap=1.e-4_dp\n")
        (cls.root/'compact-stubs.f90').write_text(stubs)
        cls.exe = cls.root/'compact-start.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-ffree-line-length-none',
                        '-fcheck=all', str(cls.root/'compact-stubs.f90'), str(R/'temperature_compact_driver.f90'),
                        '-o', str(cls.exe)], cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        lifecycle.ResidualDriverLifecycleTests.tearDownClass()

    def execute(self, mode=0, control=None):
        with tempfile.TemporaryDirectory(dir=self.root) as directory:
            root = Path(directory); (root/'mode.in').write_text(str(mode)+'\n')
            default = 'temperature-2K-compact-start-v1\n/g\n/z\n/c\n'+'a'*64+'\n'
            (root/'temperature-compact-start.in').write_text(default if control is None else control)
            return subprocess.run([self.exe], cwd=root, capture_output=True, text=True)

    def test_initializes_geometry_before_setting_2K_and_consuming_candidate(self):
        done = self.execute()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertLess(done.stdout.index('INIT_STATE_READY'), done.stdout.index('MATCHED_COMPACT_STATE'))
        self.assertEqual(done.stdout.count('MATCHED_COMPACT_STATE'), 1)
        self.assertIn('TEMPERATURE_2K_COMPACT_START_PASS', done.stdout)
        self.assertIn('LIFECYCLE_COMPLETE', done.stdout)

    def test_nonzero_Q_stale_control_context_and_Z_root_reject_before_compact_call(self):
        good = 'temperature-2K-compact-start-v1\n/g\n/z\n/c\n'+'a'*64+'\n'
        for mode, control in ((1, good), (0, good+'extra\n'),
                              (0, good.replace('compact-start-v1', 'compact-start-v0')),
                              (0, good.replace('a'*64, 'b'*64)),
                              (0, good.replace('/z', '/wrong'))):
            done = self.execute(mode, control)
            self.assertNotEqual(done.returncode, 0)
            self.assertNotIn('MATCHED_COMPACT_STATE', done.stdout)

    def test_make_selects_only_2K_startup_and_requested_stable_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); qe = root/'qe'; qe.mkdir()
            (qe/'make.inc').write_text('MPIF90=gfortran\nLD=gfortran\nF90FLAGS=-O2\nMOD_FLAG=-I\n')
            base = ['make', '-n', '-f', str(R/'temperature_compact.mk'), f'RESEARCH={R}', f'QE_ROOT={qe}']
            for phase, selected, excluded in (('P', 'compact_p_native_pass_v2.f90', 'compact_defect_native_pass_v2.f90'),
                                               ('defect', 'compact_defect_native_pass_v2.f90', 'compact_p_native_pass_v2.f90')):
                plan = subprocess.check_output([*base, f'COMPACT_PASS={phase}', 'temperature-compact.x'], cwd=root, text=True)
                self.assertIn(str(R/'temperature_compact_driver.f90'), plan)
                self.assertIn(str(R/selected), plan)
                self.assertNotIn(str(R/excluded), plan)
                self.assertNotIn('nonlinear_map_probe.f90', plan)
                self.assertNotIn('gap_seed_io.f90', plan)
                self.assertNotIn('Accelerate', plan)
                self.assertIn('reduced_nonlinear_core.o', plan)
                changed = subprocess.check_output([*base, f'COMPACT_PASS={phase}',
                    'COMPACT_SOURCE=compact_p_native_pass.f90', 'temperature-compact.x'], cwd=root, text=True)
                self.assertEqual(changed, plan)
            done = subprocess.run([*base, 'COMPACT_PASS=unknown', 'temperature-compact.x'], cwd=root, capture_output=True)
            self.assertNotEqual(done.returncode, 0)
