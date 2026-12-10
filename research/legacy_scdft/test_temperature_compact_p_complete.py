"""Matched predecessor boundary and actual native final-short-tile completion."""
import json
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from fetch_public_response_inputs import digest
from inverse_material_run import identity
import temperature_compact_p_complete as owner
import test_compact_derivative_tail_v2 as native
import test_compact_p_native_pass as first


class TemperatureCompletePTest(unittest.TestCase):
    def test_predecessor_checks_exact_2K_rank_cost_replayed_verdict_and_stale_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); root = base/'prior'; (root/'results/material').mkdir(parents=True)
            for name in ('results/material/receipt.json', 'results/material/console.log', 'campaign_launch_watch.json'):
                (root/name).write_text('{}')
            payload = root/'compact-p.bin'; payload.write_bytes(b'isolated output contract')
            m = dict(cwd=str(root), files=[], counts=[66867, 67940, 67940, 58], temperature_kelvin=2,
                     fingerprint='f'*64, source_ci=dict(conclusion='success'), source_gate={},
                     new_native_total_before_s=1., admitted_native_cap_s=35300)
            mp = base/'pilot.json'; mp.write_text(json.dumps(m)); (root/'run-manifest.json').write_bytes(mp.read_bytes())
            replay = dict(material_restart_qualified=True, continuous_checkpoint=dict(completed_left_rows=64),
                          fingerprint=m['fingerprint'], manifest_sha256=digest(mp), receipt=dict(wall_s=2.),
                          outputs={'compact-p.bin':identity(payload)})
            recorded = dict(replay, source_ci=m['source_ci'], source_gate={}, independent_persisted_recheck=True,
                            guarded_native_total_before_s=1., guarded_native_total_after_s=3., guarded_native_cap_s=35300)
            rp = base/'result.json'; rp.write_text(json.dumps(recorded))
            with patch.object(owner, 'pilot_readback', return_value=replay):
                self.assertEqual(owner.predecessor(mp, rp)[0]['counts'], m['counts'])
                for fault in (dict(recorded, material_restart_qualified=False),
                              dict(recorded, guarded_native_total_after_s=4.), dict(recorded, unknown_acceptance=True)):
                    rp.write_text(json.dumps(fault))
                    with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.predecessor(mp, rp)
                rp.write_text(json.dumps(recorded))
                original = mp.read_text()
                for wrong in (dict(m, temperature_kelvin=8.05), dict(m, counts=[66867, 67940, 67940, 57])):
                    mp.write_text(json.dumps(wrong))
                    with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.predecessor(mp, rp)
                mp.write_text(original); payload.write_bytes(b'changed output')
                with self.assertRaisesRegex(ValueError, 'Changed matched P'):owner.predecessor(mp, rp)

    def test_actual_native_short_final_tile_prefix_progress_limits_and_control_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result = native.CompactDerivativeTailTest().prepare(base)
            native.CompactDerivativeTailTest().compile(base, 'compact_p_native_pass_v3.f90', 'controlled.x')
            replacement = base/'replacement.x'; shutil.copy2(base/'controlled.x', replacement); replacement.replace(base/'pass.x')
            prior_root, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'pilot', 0, 64, mode='qualify')
            self.assertEqual(done.returncode, 0, done.stderr)
            for name in owner.COPIED:
                if name == 'compact-P-native.x':shutil.copy2(base/'controlled.x', prior_root/name)
                else:(prior_root/name).write_text('isolated startup fixture '+name)
            prior = dict(cwd=str(prior_root), counts=[65, 67, 67, 3], fingerprint='c'*64)
            cpu = list(map(float, (prior_root/'compact-p.meta').read_text().splitlines()[4].split()))
            recorded = dict(continuous_checkpoint=dict(cpu_s=cpu))
            pins = {str(p):identity(p) for p in (*prior_root.iterdir(), *compact.iterdir(),
                    *(owner.R/name for name in owner.SOURCES)) if p.is_file()}
            root = base/'complete'; mp = base/'prior.json'; mp.write_text('{}'); rp = base/'prior-result.json'; rp.write_text('{}')
            with patch.object(owner, 'predecessor', return_value=(prior, recorded, pins)):
                m = owner.stage(mp, rp, root)
                self.assertEqual(m['guard_seconds'], 1200)
                self.assertEqual((root/'compact-P-control.in').read_text().splitlines()[-3:], [str(prior_root), '64 65', 'segment'])
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.stage(mp, rp, root)
                done = subprocess.run(m['command'], cwd=root, capture_output=True, text=True)
                self.assertEqual(done.returncode, 0, done.stderr)
                # Actual compact pass, synthetic state/kernel. Real QE startup is
                # covered separately; this fixture supplies its completion marker.
                out = root/'results/material'; out.mkdir(parents=True)
                (out/'console.log').write_text(done.stdout+'\nTEMPERATURE_2K_COMPACT_START_PASS\n')
                receipt = dict(status='PASS', exit=0, error=None, command=m['command'], cwd=m['cwd'], wall_s=1.,
                               guard_source_sha256=m['guard_source_sha256'], continuous_deadline_s=1200,
                               max_individual_descendant_rss_bytes=1024, sampled_peak_group_rss_bytes=1024)
                rpath = out/'receipt.json'; rpath.write_text(json.dumps(receipt))
                (root/'campaign_launch_watch.json').write_text('{"phase":"completed"}')
                manifest = root/'run-manifest.json'; observed = owner.analyze(manifest)
                self.assertTrue(observed['complete_P']); self.assertTrue(observed['completed_left_prefix_bitwise_equal'])
                self.assertFalse(observed['independent_full_P_action_controls_passed'])
                self.assertFalse(observed['full_space_norm_measured']); self.assertFalse(observed['physical_response_verified'])
                changed = dict(m, guard_seconds=1201); manifest.write_text(json.dumps(changed))
                with self.assertRaisesRegex(ValueError, 'owner/context/limits'):owner.analyze(manifest)
                manifest.write_text(json.dumps(m))
                receipt['wall_s'] = 1201; rpath.write_text(json.dumps(receipt))
                with self.assertRaisesRegex(ValueError, 'receipt'):owner.analyze(manifest)
                receipt['wall_s'] = 1; rpath.write_text(json.dumps(receipt))
                progress = root/'compact-P-progress.txt'; text = progress.read_text(); progress.write_text(text.replace('65', '64', 1))
                with self.assertRaisesRegex(ValueError, 'progress coverage'):owner.analyze(manifest)
                progress.write_text(text)
                with (root/'compact-p.bin').open('r+b') as stream:stream.write(struct.pack('<d', 123.))
                with self.assertRaisesRegex(ValueError, 'completed matched LEFT'):owner.analyze(manifest)
