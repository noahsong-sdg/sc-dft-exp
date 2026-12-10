"""Matched parent contracts and real small native defect controls."""
import array
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_compact_defect as owner
import test_compact_derivative_tail_v2 as native
import test_compact_p_native_pass as first


class TemperatureDefectTest(unittest.TestCase):
    def test_unreplayed_actions_and_legacy_build_rejected_before_staging(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); mp = root/'manifest'; rp = root/'result'; ap = root/'actions'
            m = dict(files=[], counts=[66867, 67940, 67940, 58], temperature_kelvin=2)
            mp.write_text(json.dumps(m)); rp.write_text('{}')
            action = dict(independent_full_P_action_controls_passed=True,
                checked_input_fields=1, held_out_direction_claimed=False)
            ap.write_text('{}'); args = (mp, rp, ap, root/'bm', root/'br')
            bm = dict(phase='defect'); br = dict(phase='defect', fresh_compile_count=19)
            with patch.object(owner, 'action_readback', return_value=action), \
                 patch.object(owner, 'accepted', return_value=(bm, br, {})):
                with self.assertRaisesRegex(ValueError, 'saved-field'):owner.parents(*args)
                ap.write_text(json.dumps(dict(action, postprocessing_cost={'wall_s':1})))
                with self.assertRaisesRegex(ValueError, 'build/state'):owner.parents(*args)
                br.update(fresh_compile_count=20, build_plan_matches_console=True, cache_checks=902,
                          cache_all_bitwise_equal=True, historical_custom_objects_used=False,
                          material_runtime_qualified=False)
                bm['phase'] = 'P'
                with self.assertRaisesRegex(ValueError, 'build/state'):owner.parents(*args)
                bm['phase'] = 'defect'; m['temperature_kelvin'] = 8.05; mp.write_text(json.dumps(m))
                with self.assertRaisesRegex(ValueError, 'build/state'):owner.parents(*args)

    def test_native_2K_tail_rows_stage_readback_and_stale_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); fixture = native.CompactDerivativeTailTest()
            compact, state = fixture.prepare(base)
            fixture.compile(base, 'compact_p_native_pass_v2.f90', 'stable-P.x')
            shutil.copy2(base/'stable-P.x', base/'fresh.x'); (base/'fresh.x').replace(base/'pass.x')
            prior, done = first.CompactPNativePassTest().run_pass(base, compact, state, 'complete-P', 0, 65)
            self.assertEqual(done.returncode, 0, done.stderr)
            fixture.compile(base, 'compact_defect_native_pass_v2.f90', 'temperature-compact.x')
            (prior/'native.in').write_text('fixture native input')
            (prior/'temperature-compact-start.in').write_text('isolated startup fixture')
            p = dict(cwd=str(prior), counts=[65, 67, 67, 3], fingerprint='c'*64)
            prep = dict(cwd=str(compact)); bm = dict(cwd=str(base))
            paths = [owner.R/name for name in owner.SOURCES]
            parents = (p, prep, bm, {str(path):identity(path) for path in paths})
            root = base/'selected-defect'; args = (base/'pm', base/'pr', base/'ap', base/'bm', base/'br')
            with patch.object(owner, 'parents', return_value=parents):
                m = owner.stage(*args, root)
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.stage(*args, root)
                done = subprocess.run(m['command'], cwd=root, capture_output=True, text=True)
                self.assertEqual(done.returncode, 0, done.stderr)
                out = root/'results/material'; out.mkdir(parents=True)
                # Native pass uses synthetic kernels; startup lifecycle is tested separately.
                (out/'console.log').write_text(done.stdout+'\nTEMPERATURE_2K_COMPACT_START_PASS\n')
                receipt = dict(status='PASS', exit=0, error=None, command=m['command'], cwd=m['cwd'], wall_s=1.,
                    guard_source_sha256=m['guard_source_sha256'], continuous_deadline_s=90,
                    max_individual_descendant_rss_bytes=1024, sampled_peak_group_rss_bytes=1024)
                receiptpath = out/'receipt.json'; receiptpath.write_text(json.dumps(receipt))
                (root/'campaign_launch_watch.json').write_text('{"phase":"completed"}')
                mp = root/'run-manifest.json'; result = owner.analyze(mp)
                self.assertFalse(result['complete_coverage']); self.assertFalse(result['outward_certified'])
                self.assertFalse(result['full_space_norm_measured']); self.assertFalse(result['physical_response_verified'])
                self.assertEqual(result['independent_coefficient_controls'], 18)
                self.assertEqual(result['independent_rows'], [1, 32, 64, 66, 99, 132])
                self.assertLess(result['row_max_error_over_bound'], .001)
                original = mp.read_text(); m['guard_seconds'] = 91; mp.write_text(json.dumps(m))
                with self.assertRaisesRegex(ValueError, 'owner/context/limits'):owner.analyze(mp)
                mp.write_text(original); receipt['wall_s'] = 91; receiptpath.write_text(json.dumps(receipt))
                with self.assertRaisesRegex(ValueError, 'receipt'):owner.analyze(mp)
                receipt['wall_s'] = 1; receiptpath.write_text(json.dumps(receipt))
                progress = root/'compact-defect-progress.txt'; original = progress.read_text()
                lines = original.splitlines(); fields = lines[-1].split(); fields[1] = '63'; lines[-1] = ' '.join(fields)
                progress.write_text('\n'.join(lines)+'\n')
                with self.assertRaisesRegex(ValueError, 'progress coverage'):owner.analyze(mp)
                progress.write_text(original)
                with (root/'compact-c.bin').open('r+b') as stream:array.array('d', [123.]).tofile(stream)
                with self.assertRaisesRegex(ValueError, 'row mismatch|coefficient mismatch'):owner.analyze(mp)

    def test_parent_closure_binds_same_inverse_and_exact_prospective_plan(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); compact = root/'compact'; compact.mkdir(); b = root/'build'; b.mkdir()
            shared = dict(inverse_manifest='inverse', inverse_result='inverse-result', qe_root=str(root/'qe'))
            pbuild = root/'pbuild'; pbuild.write_text(json.dumps(shared))
            pilot = root/'pilot'; pilot.write_text(json.dumps(dict(build_manifest=str(pbuild))))
            (root/'compact-P-control.in').write_text('header\n'+str(compact)+'\n')
            (root/'results/material').mkdir(parents=True)
            paths = [root/'run-manifest.json', root/'campaign_launch_watch.json', root/'results/material/receipt.json',
                     root/'results/material/console.log', root/'compact-p.bin', b/'temperature-compact.x',
                     *(compact/name for name in ('compact-state.meta', 'compact-state.bin', 'compact-q.bin', 'compact-u.bin', 'compact-w.bin'))]
            for path in paths:path.write_text('isolated parent fixture')
            for name in ('build-plan.txt', 'prospective-build-plan.txt'):(b/name).write_text('same pinned plan')
            sources = [*owner.build.sources('defect').values(), owner.R/'temperature_compact_controls_build.py',
                       owner.R/'temperature_compact_controls.mk']
            pins = {str(p):identity(p) for p in [*root.rglob('*'), *sources] if p.is_file()}
            m = dict(cwd=str(root), files=list(pins.values()), predecessor_manifest=str(pilot),
                     counts=[66867, 67940, 67940, 58], temperature_kelvin=2)
            mp = root/'manifest'; mp.write_text(json.dumps(m)); rp = root/'result'
            rp.write_text(json.dumps(dict(outputs={'compact-p.bin':identity(root/'compact-p.bin')})))
            action = dict(independent_full_P_action_controls_passed=True, checked_input_fields=1,
                          held_out_direction_claimed=False, bindings={})
            ap = root/'action'; ap.write_text(json.dumps(dict(action, postprocessing_cost={})))
            bmp = root/'bm'; bmp.write_text('{}'); brp = root/'br'; brp.write_text('{}')
            bm = dict(shared, cwd=str(b), phase='defect')
            br = dict(phase='defect', fresh_compile_count=20, build_plan_matches_console=True, cache_checks=902,
                      cache_all_bitwise_equal=True, historical_custom_objects_used=False, material_runtime_qualified=False)
            with patch.object(owner, 'action_readback', return_value=action), \
                 patch.object(owner, 'accepted', return_value=(bm, br, pins)), \
                 patch.object(owner.build, 'parent', return_value=(Path(shared['qe_root']), pins)), \
                 patch.object(owner.build, 'plan_check') as plan:
                args = (mp, rp, ap, bmp, brp); result = owner.parents(*args)
                self.assertEqual(result[1]['cwd'], str(compact)); plan.assert_called_once()
                self.assertIn(str(owner.R/'temperature_compact_defect.py'), result[3])
                bm['inverse_manifest'] = 'old inverse'
                with self.assertRaisesRegex(ValueError, 'inverse/build'):owner.parents(*args)
                bm['inverse_manifest'] = shared['inverse_manifest']
                changed = b/'prospective-build-plan.txt'; changed.write_text('different plan')
                pins[str(changed)] = identity(changed)
                with self.assertRaisesRegex(ValueError, 'changed inverse input|prospective'):owner.parents(*args)
