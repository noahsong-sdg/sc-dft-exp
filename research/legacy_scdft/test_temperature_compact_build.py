"""Exact build-plan boundaries and fresh owner; compiler execution is isolated."""
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_compact_build as owner


class TemperatureCompactBuildTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name); self.qe = self.base/'build/qe'; self.qe.mkdir(parents=True)
        (self.qe/'make.inc').write_text(''.join(f'{name} = {sys.executable}\n' for name in ('MPIF90', 'CC', 'LD')))
        self.mp = self.base/'inverse.json'; self.mp.write_text('{}\n')
        self.rp = self.base/'inverse-result.json'; self.rp.write_text('{}\n')
        self.full = self.base/'full.json'; self.full.write_text(json.dumps(dict(qe_root=str(self.qe))))
        reference = self.qe.parent/'lapack-build/lib'; reference.mkdir(parents=True)
        self.archives = [reference/name for name in ('liblapack.a', 'libblas.a')]
        for path in self.archives:path.write_bytes(b'reference fixture')
        self.closure = {str(path):identity(path) for path in (self.full, *self.archives)}
        self.m = dict(source_manifest=str(self.full))
        self.r = dict(temperature_kelvin=2, rank=58, independent_action_max_errors=[1e-26],
                      independent_action_bounds=[1e-21], compact_state=dict(active_states=134807,
                      small_inverse_two_sided_max_errors=[1e-15, 1e-15]))
        self.root = self.base/'new'

    def stage(self, phase='P'):
        with patch.object(owner, 'accepted', return_value=(self.m, self.r, self.closure)):
            return owner.stage(self.mp, self.rp, self.root, phase)

    def plan(self, phase='P'):
        lines = [f'{sys.executable} -c {source} -o {obj}' for obj, source in owner.sources(phase).items()]
        objects = set(owner.sources(phase))-{'cache_qualification.o'}
        for target, selected in (('temperature-compact.x', sorted(objects)),
                                 ('cache-qualification.x', ['cached_kel.o', 'cached_phonon.o', 'cache_qualification.o'])):
            lines.append(f'{sys.executable} -o {target} '+ ' '.join(selected)+ ' '+ ' '.join(map(str, self.archives)))
        return '\n'.join(lines)+'\n'

    def invoke(self, plan, fault='none'):
        def built(*args, **kwargs):
            for name in (*owner.sources('P'), 'temperature-compact.x', 'cache-qualification.x'):
                (self.root/name).write_bytes(b'fresh fixture')
            if fault == 'pin':self.archives[0].write_bytes(b'changed reference')
            if fault == 'object':(self.root/'legacy.o').write_bytes(b'stale')
            return SimpleNamespace(stdout=plan+('extra\n' if fault == 'console' else ''), stderr='')
        def output(command, **kwargs):
            if '-n' in command:return plan
            return f'CACHE_QUALIFICATION_PASS checks={901 if fault == "cache" else 902}\n'
        with patch.object(owner.Path, 'cwd', return_value=self.root), \
             patch.object(owner, 'accepted', return_value=(self.m, self.r, self.closure)), \
             patch.object(owner.subprocess, 'run', side_effect=built), \
             patch.object(owner.subprocess, 'check_output', side_effect=output), patch('builtins.print'):
            return owner.run(self.root)

    def test_stage_parent_boundaries_and_freshness(self):
        m = self.stage()
        self.assertEqual(m['guard_seconds'], 60)
        self.assertEqual(m['qe_root'], str(self.qe))
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.stage()
        with self.assertRaisesRegex(ValueError, 'Unknown'):owner.sources('old')
        self.r['temperature_kelvin'] = 8.05
        with patch.object(owner, 'accepted', return_value=(self.m, self.r, self.closure)):
            with self.assertRaisesRegex(ValueError, 'Unqualified'):owner.parent(self.mp, self.rp)

    def test_exact_both_pass_plans_and_legacy_duplicate_library_object_rejections(self):
        m = self.stage(); pins = {item['path']:item for item in m['files']}
        for phase in ('P', 'defect'):
            if phase == 'defect':
                path = owner.R/'compact_defect_native_pass_v2.f90'; pins[str(path)] = identity(path)
            self.assertEqual(owner.plan_check(self.plan(phase), pins, phase, self.qe), 20)
        plan = self.plan()
        for changed in (plan+plan.splitlines()[0]+'\n',
                        plan.replace('compact_p_native_pass_v2.f90', 'compact_p_native_pass.f90'),
                        plan.replace(str(self.archives[0]), ''),
                        plan.replace(' -o temperature-compact.x ', ' -o temperature-compact.x legacy.o '),
                        plan+'echo unexpected\n', plan.replace(' -o temperature-compact.x ', ' -framework Accelerate -o temperature-compact.x ')):
            with self.assertRaises(ValueError):owner.plan_check(changed, pins, 'P', self.qe)

    def test_fresh_owner_qualifies_plan_console_objects_and_cache(self):
        self.stage(); result = self.invoke(self.plan())
        self.assertEqual(result['fresh_compile_count'], 20)
        self.assertEqual(result['cache_checks'], 902)
        self.assertFalse(result['material_runtime_qualified'])
        self.assertFalse(result['full_space_conditioning_verified'])
        self.assertFalse(result['terminal_guard_pass'])
        for name, item in result['outputs'].items():self.assertEqual(item, identity(self.root/name))
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.invoke(self.plan())

    def test_owner_rejects_stale_persisted_objects_and_widened_guard(self):
        m = self.stage(); path = self.root/'run-manifest.json'
        changed = dict(m, guard_seconds=61); path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError, 'owner/limits'):self.invoke(self.plan())
        path.write_text(json.dumps(m)); (self.root/'old.o').write_bytes(b'old')
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.invoke(self.plan())

    def test_failed_console_cache_pin_or_object_check_never_publishes_result(self):
        for fault in ('console', 'cache', 'pin', 'object'):
            with self.subTest(fault=fault):
                self.root = self.base/fault; self.stage()
                with self.assertRaises(ValueError):self.invoke(self.plan(), fault)
                self.assertFalse((self.root/'temperature-compact-build-result.json').exists())
                if fault == 'pin':
                    self.archives[0].write_bytes(b'reference fixture')
