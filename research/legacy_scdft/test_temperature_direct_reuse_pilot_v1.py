"""Owner fixture: real native outputs, synthetic parent/guard observations."""
import array
import copy
import json
import shutil
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

import temperature_direct_reuse_pilot_v1 as owner
import test_direct_projection_native_v1 as native
from inverse_material_run import identity


class DirectPilotOwnerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        native.NativeDirectProjectionTest.setUpClass()
        source, done = native.NativeDirectProjectionTest().case('owner-source', stop=64, owned=True)
        if done.returncode:
            raise AssertionError(done.stderr)
        (source/'native.in').write_text('fixture native input\n')
        weights = array.array('d')
        weights.frombytes((source/'direct-weights.bin').read_bytes())
        intervals = source/'weight-intervals.bin'
        intervals.write_bytes(array.array('d', [x for w in weights for x in (w, w)]).tobytes())
        paths = [source/name for name in ('state.bin', 'points.bin', 'point-result.json', 'native.in',
                 'direct-kernel-1.bin', 'direct-kernel-2.bin', 'direct-weights.bin', 'weight-intervals.bin', 'direct-g.bin')]
        # Baseline above used the frozen core; execute the locality candidate now.
        base = native.NativeDirectProjectionTest.base
        exe = base/'reuse.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
            '-ffree-line-length-none', 'stubs.f90', *(str(owner.R/name) for name in
            ('reduced_nonlinear_core.f90', 'direct_point_input_v1.f90',
             'direct_projection_reuse_v1.f90', 'direct_projection_native_pass_v1.f90')),
            'main.f90', '-llapack', '-lblas', '-o', str(exe)],
            cwd=base, check=True, capture_output=True)
        paths.append(exe)
        cls.data = dict(executable=str(paths[-1]), native=str(source/'native.in'), startup='fixture\n',
             meta=['fixture', '65 67 67 3', '1.25', *[c*64 for c in 'abc']],
             counts=[65, 67], rank=3, beta=1.25, statepath=str(source/'state.bin'),
             point_result=str(source/'point-result.json'), points=identity(source/'points.bin'),
             weight_reference=str(intervals), baseline_g=str(source/'direct-g.bin'), reference=[str(source/name) for name in
             ('direct-kernel-1.bin', 'direct-kernel-2.bin', 'direct-weights.bin')],
             pins={str(p): identity(p) for p in paths})

    @classmethod
    def tearDownClass(cls):
        native.NativeDirectProjectionTest.tearDownClass()

    def case(self, name):
        root = native.NativeDirectProjectionTest.base/name
        m = owner.stage(*(['unused']*5+[self.data['point_result'], 'unused']), root, native_total_before_s=1., native_cap_s=61.)
        done = subprocess.run(m['command'], cwd=root, text=True, capture_output=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        results = root/'results/material'; results.mkdir(parents=True)
        receipt = dict(status='PASS', exit=0, error=None, command=m['command'], cwd=m['cwd'],
            guard_source_sha256=m['guard_source_sha256'], continuous_deadline_s=60, wall_s=1.,
            max_individual_descendant_rss_bytes=1024, sampled_peak_group_rss_bytes=2048)
        (results/'receipt.json').write_text(json.dumps(receipt))
        (results/'console.log').write_text(done.stdout+'\nTEMPERATURE_2K_COMPACT_START_PASS\n')
        (root/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
        return root, m

    def test_stage_analyze_and_stale_inputs(self):
        with patch.object(owner, 'parents', return_value=self.data):
            root, m = self.case('owner-good')
            report = owner.analyze(root/'run-manifest.json')
            self.assertFalse(report['terminal_guard_pass'])
            self.assertFalse(report['full_space_norm_certified'])
            self.assertEqual(report['measured']['selected_g_controls'], 18)
            self.assertEqual(report['measured']['all_paired_projection_entries_bitwise_equal'], 396)
            self.assertEqual(report['measured']['native_weight_error_bound']['all_native_weights_compared'], 132)
            with self.assertRaises(ValueError):
                owner.stage(*(['unused']*5+[self.data['point_result'], 'unused']), root, native_total_before_s=1., native_cap_s=61.)
            (root/'direct-point-input.in').write_text('old layout\n')
            with self.assertRaises(ValueError):
                owner.analyze(root/'run-manifest.json')

    def test_terminal_metadata_progress_and_reference_rejections(self):
        mutations = [
            ('direct-checkpoint.meta', lambda text: text.replace('64\n', '65\n', 1)),
            ('direct-checkpoint.meta', lambda text: text.replace('a'*64, 'f'*64)),
            ('direct-progress.txt', lambda text: text.splitlines()[0]+'\n'),
            ('results/material/console.log', lambda text: text.replace('PARTIAL DIRECT', 'complete')),
            ('results/material/receipt.json', lambda text: text.replace('"PASS"', '"FAIL"')),
            ('campaign_launch_watch.json', lambda text: text.replace('completed', 'running'))]
        with patch.object(owner, 'parents', return_value=self.data):
            for i, (name, change) in enumerate(mutations):
                with self.subTest(name=name):
                    root, _ = self.case(f'owner-bad-{i}')
                    path = root/name
                    path.write_text(change(path.read_text()))
                    with self.assertRaises(ValueError):
                        owner.analyze(root/'run-manifest.json')
            root, _ = self.case('owner-kernel-change')
            path = root/'direct-kernel-1.bin'
            with path.open('r+b') as stream:
                stream.write(array.array('d', [123.]).tobytes())
            with self.assertRaises(ValueError):
                owner.analyze(root/'run-manifest.json')
            root, _ = self.case('owner-unselected-g-change')
            with (root/'direct-g.bin').open('r+b') as stream:
                stream.seek(8*3)
                stream.write(array.array('d', [123.]).tobytes())
            with self.assertRaisesRegex(ValueError, 'Paired projection'):
                owner.analyze(root/'run-manifest.json')
            root, m = self.case('owner-limit-change')
            m['guard_seconds'] = 600
            (root/'run-manifest.json').write_text(json.dumps(m))
            with self.assertRaises(ValueError):
                owner.analyze(root/'run-manifest.json')

    def test_budget_and_unqualified_build(self):
        with self.assertRaises(ValueError):
            owner.stage(*(['unused']*7), '/unused', native_total_before_s=2., native_cap_s=61.)
        bm = dict(phase='direct-reuse-v1', source_ci=dict(conclusion='success'))
        br = dict(phase='direct-reuse-v1', fresh_compile_count=19, cache_checks=902,
                  build_plan_matches_console=True, historical_custom_objects_used=False,
                  independent_persisted_recheck=True, source_ci=bm['source_ci'],
                  cache_all_bitwise_equal=True, material_runtime_qualified=False)
        for key, value in [('phase', 'cross-v4'), ('fresh_compile_count', 18),
                           ('independent_persisted_recheck', False), ('source_ci', {})]:
            changed = copy.deepcopy(br); changed[key] = value
            with self.subTest(key=key), patch.object(owner, 'accepted', return_value=(bm, changed, {})):
                with self.assertRaises(ValueError):
                    owner.parents(*(['unused']*7))
