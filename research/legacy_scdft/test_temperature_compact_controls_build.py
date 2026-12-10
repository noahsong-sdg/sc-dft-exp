"""Apply the established build-owner controls to the versioned control producer."""
import shlex
import subprocess
from unittest.mock import patch

from inverse_material_run import identity
import temperature_compact_controls_build as controls
import test_temperature_compact_build as baseline


class ControlsBuildTest(baseline.TemperatureCompactBuildTest):
    def setUp(self):
        replacement = patch.object(baseline, 'owner', controls)
        replacement.start(); self.addCleanup(replacement.stop)
        super().setUp()

    def test_exact_both_pass_plans_and_legacy_duplicate_library_object_rejections(self):
        m = self.stage(); pins = {item['path']:item for item in m['files']}
        self.assertEqual(controls.sources('P')['full_nonlinear_probe.o'], controls.R/'compact_p_native_pass_v3.f90')
        self.assertIn('temperature_compact_controls.mk', controls.MAKEFILES)
        self.assertEqual(controls.plan_check(self.plan(), pins, 'P', self.qe), 20)
        old = controls.R/'compact_p_native_pass_v2.f90'; pins[str(old)] = identity(old)
        for changed in (self.plan()+self.plan().splitlines()[0]+'\n',
                        self.plan().replace('compact_p_native_pass_v3.f90', 'compact_p_native_pass_v2.f90'),
                        self.plan().replace(str(self.archives[0]), ''),
                        self.plan().replace(' -o temperature-compact.x ', ' -o temperature-compact.x legacy.o ')):
            with self.assertRaises(ValueError):controls.plan_check(changed, pins, 'P', self.qe)
        selected = controls.R/'compact_defect_native_pass_v2.f90'; pins[str(selected)] = identity(selected)
        self.assertEqual(controls.plan_check(self.plan('defect'), pins, 'defect', self.qe), 20)

    def test_actual_make_plans_match_selected_source_mapping(self):
        for phase in ('P', 'defect'):
            command = ['make', '-n', '-f', str(controls.R/'temperature_compact_controls.mk'),
                       'RESEARCH='+str(controls.R), 'QE_ROOT='+str(self.qe), 'COMPACT_PASS='+phase,
                       'COMPACT_SOURCE=compact_p_native_pass.f90', 'temperature-compact.x', 'cache-qualification.x']
            plan = subprocess.check_output(command, cwd=self.base, text=True)
            compiled = {}
            for line in plan.splitlines():
                tokens = shlex.split(line)
                if '-c' in tokens:
                    compiled[tokens[tokens.index('-o')+1]] = controls.Path(tokens[tokens.index('-c')+1])
            self.assertEqual(compiled, controls.sources(phase))
            self.assertNotIn('nonlinear_map_probe.f90', plan)
            self.assertNotIn('Accelerate', plan)
