"""Real streamed algebra through a fresh owner; parent replay is isolated."""
import array
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_inverse_run as owner


class TemperatureInverseRunTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name); self.destination = self.root/'run'
        self.mp = self.root/'parent.json'; self.mp.write_text('{}\n')
        self.rp = self.root/'result.json'; self.rp.write_text('{}\n')
        basis = self.root/'basis.bin'
        columns = [[1., 0., 0., 0.], [0., 1., 0., 0.],
                   [.1, .2, .3, 0.], [.2, -.1, .2, .1]]
        with basis.open('wb') as stream:
            for col in columns:array.array('d', col).tofile(stream)
        self.data = dict(basis=basis, counts=[2, 2, 2, 1], rank=2, beta=78943.75620101669,
                         operator_sha256='a'*64, action_context_sha256='b'*64,
                         gap=[.1]*4, xi=[0.]*4, dk=[1.]*4, z=[2.]*4,
                         diagonal=[.8, .7, .6, .5], residual=[1e-12, -2e-12, 3e-12, 4e-12],
                         pins={str(basis):identity(basis)})

    def stage(self):
        with patch.object(owner, 'load', return_value=self.data):
            return owner.stage(self.mp, self.rp, self.destination)

    def run_owner(self):
        with patch.object(owner, 'load', return_value=self.data), \
             patch.object(owner.Path, 'cwd', return_value=self.destination), \
             patch('builtins.print'):
            return owner.run(self.destination)

    def test_fresh_owner_real_matrix_inverse_compact_roundtrip(self):
        self.stage(); report = self.run_owner()
        self.assertEqual(report['rank'], 2)
        self.assertFalse(report['terminal_guard_pass'])
        self.assertFalse(report['full_space_conditioning_verified'])
        self.assertFalse(report['physical_response_verified'])
        self.assertLessEqual(report['compact_action_max_error'], report['compact_action_bound'])
        self.assertLessEqual(report['independent_action_max_errors'][0], report['independent_action_bounds'][0])
        self.assertEqual(set(report['outputs']), set(owner.OUTPUTS)-{'temperature-inverse-readback.json'})
        for name, item in report['outputs'].items():
            self.assertEqual(item, identity(self.destination/name))
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.run_owner()
        with self.assertRaisesRegex(ValueError, 'Fresh'):self.stage()

    def test_stale_pin_context_and_deadline_rejected_before_outputs(self):
        m = self.stage(); mp = self.destination/'run-manifest.json'
        for key, value in (('guard_seconds', 181), ('operator_sha256', 'c'*64)):
            changed = dict(m); changed[key] = value
            mp.write_text(json.dumps(changed))
            with self.assertRaises(ValueError):self.run_owner()
            self.assertFalse(any((self.destination/name).exists() for name in owner.OUTPUTS))
        mp.write_text(json.dumps(m))
        self.mp.write_text('{"stale":true}')
        with self.assertRaisesRegex(ValueError, 'changed'):self.run_owner()

    def test_changed_consumed_closure_rejected(self):
        self.stage()
        self.data['pins'][str(self.root/'missing')] = dict(path='missing', bytes=0, sha256='0'*64)
        with self.assertRaisesRegex(ValueError, 'closure'):self.run_owner()
        self.assertFalse((self.destination/'inverse-matrix.bin').exists())
