import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from inverse_material_run import identity
import temperature_native_cross_pilot as owner


class NativeCrossOwnerTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.base = Path(self.temp.name)
        self.paths = [self.base/f'{i}.json' for i in range(4)]
        for p in self.paths:p.write_text('{}\n')
        self.exe = self.base/'source.x'; self.exe.write_bytes(b'fixture executable')
        self.native = self.base/'source.in'; self.native.write_text('fixture input\n')
        self.data = dict(compact=str(self.base/'compact'), executable=str(self.exe), native=str(self.native),
            startup='temperature-2K-compact-start-v1\nfixture\n', meta=['header', '65 67 67 3', '1.25', 'a'*64, 'b'*64, 'c'*64],
            counts=[65, 67], rank=3, beta=1.25, cpath=str(self.base/'c.bin'), statepath=str(self.base/'state.bin'),
            reference=str(self.base/'ref'), kernels=['k1', 'k2'], fingerprint='d'*64, dependencies={'fixture': True},
            pins={str(p): identity(p) for p in (self.exe, self.native)})
        self.root = self.base/'pilot'

    def stage(self):
        with patch.object(owner, 'parents', return_value=self.data):return owner.stage(*self.paths, self.root)

    def ready(self):
        m = self.stage(); folder = self.root/'results/material'; folder.mkdir(parents=True)
        self.receipt = dict(status='PASS', exit=0, error=None, command=m['command'], cwd=m['cwd'],
            guard_source_sha256=m['guard_source_sha256'], continuous_deadline_s=60, wall_s=1.,
            max_individual_descendant_rss_bytes=1000, sampled_peak_group_rss_bytes=1000)
        self.receipt_path = folder/'receipt.json'; self.receipt_path.write_text(json.dumps(self.receipt))
        (folder/'console.log').write_text('TEMPERATURE_2K_COMPACT_START_PASS\nNATIVE_CROSS_SUMMARY_COMPLETE rows= 64 left= 65\nPARTIAL CROSS; opposite orientation incomplete; no norm acceptance\n')
        (self.root/'campaign_launch_watch.json').write_text('{"phase":"completed"}\n')
        for name in owner.OUTPUTS:(self.root/name).write_bytes(b'fixture output')
        return m

    def analyze(self):
        with patch.object(owner, 'parents', return_value=self.data), patch.object(owner, 'check', return_value={'fixture': True}):
            return owner.analyze(self.root/'run-manifest.json')

    def test_fresh_stage_and_receipt_bound_output_identity(self):
        self.ready(); r = self.analyze()
        self.assertTrue(r['terminal_guard_pass']); self.assertFalse(r['material_restart_qualified'])
        self.assertFalse(r['physical_response_verified'])
        self.assertEqual(r['outputs']['cross-h.bin'], identity(self.root/'cross-h.bin'))
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.stage()

    def test_old_manifest_widened_guard_changed_control_and_failed_receipt_rejected(self):
        m = self.ready(); path = self.root/'run-manifest.json'
        changed = dict(m, guard_seconds=61); path.write_text(json.dumps(changed))
        with self.assertRaises(ValueError):self.analyze()
        path.write_text(json.dumps(m))
        self.receipt['status'] = 'FAIL'; self.receipt_path.write_text(json.dumps(self.receipt))
        with self.assertRaises(ValueError):self.analyze()
        self.receipt['status'] = 'PASS'; self.receipt_path.write_text(json.dumps(self.receipt))
        (self.root/'cross-projection-control.in').write_text('stale\n')
        with self.assertRaises(ValueError):self.analyze()

    def test_unaccepted_build_metadata_rejected_before_any_material_parent(self):
        bm = dict(phase='cross', source_ci={'conclusion': 'success'})
        br = dict(phase='cross', fresh_compile_count=19, cache_checks=902, build_plan_matches_console=True,
            historical_custom_objects_used=False, material_runtime_qualified=False,
            independent_persisted_recheck=True, source_ci=bm['source_ci'])
        for changes in ({'phase': 'P'}, {'fresh_compile_count': 20}, {'cache_checks': 901},
                        {'independent_persisted_recheck': False}, {'source_ci': {'conclusion': 'failure'}}):
            with patch.object(owner, 'accepted', return_value=(bm, dict(br, **changes), {})):
                with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.parents(*self.paths)


if __name__ == '__main__':unittest.main()
