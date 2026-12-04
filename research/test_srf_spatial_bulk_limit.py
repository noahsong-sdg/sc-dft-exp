"""Keep a qualified equilibrium if the independent comparison fails."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).parent/'srf'
with patch.object(sys, 'path', [str(ROOT), *sys.path]):
    spec = importlib.util.spec_from_file_location('spatial_limit', ROOT/'spatial_bulk_limit.py')
    limit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(limit)


class SpatialBulkLimitTests(unittest.TestCase):
    def test_failed_reference_preserves_qualified_background(self):
        class Model:
            def __init__(self, layers):
                self.n = len(layers[0][1])
            def solve(self, q, seed):
                return dict(state=seed, surface_q=q, gap=seed[:self.n], potential=seed[self.n:],
                            magnetic=np.zeros(self.n+1), history=[0.])
            def zero_wave(self, profile):
                return np.eye(2*self.n)
            def work_weights(self):
                return np.ones(2*self.n)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'result.json'
            argv = ['experiment', '--factor', '4', '--qs', '1.68', '--waves', '.45', '--output', str(path)]
            with patch.object(sys, 'argv', argv), patch.object(limit, 'Background', Model), \
                 patch.object(limit, 'eigen_record', return_value={}), \
                 patch.object(limit, 'local_field', side_effect=RuntimeError('reference failure')):
                limit.main()
            result = json.loads(path.read_text())
            self.assertEqual(result['status'], 'unresolved')
            self.assertIn('reference failure', result['failure'])
            case = result['cases'][0]
            self.assertTrue(case['background_qualified'])
            self.assertEqual(len(case['gap']), 32)
            self.assertEqual(case['history'], [0.])
            self.assertEqual(case['modes'], [])

    def test_wave_vertex_and_unbracketed_minimum(self):
        modes = [dict(wave=k, lowest_real=(k-.83)**2-.002) for k in [.65, .8, .95]]
        self.assertAlmostEqual(limit.wave_vertex(modes), .83, places=13)
        with self.assertRaisesRegex(ValueError, 'bracket'):
            limit.wave_vertex([dict(wave=k, lowest_real=k) for k in [.65, .8, .95]])

    def test_fixed_field_uses_existing_field_background_convention(self):
        observed = []
        class Model:
            def __init__(self, layers):
                self.n = len(layers[0][1])
            def solve(self, boundary, seed):
                observed.append(boundary)
                return dict(state=seed, surface_q=1.76, gap=seed[:self.n],
                            potential=seed[self.n:], magnetic=np.r_[boundary, np.zeros(self.n)], history=[0.])
            def zero_wave(self, profile):
                return np.eye(2*self.n)
            def work_weights(self):
                return np.ones(2*self.n)
        def response(gap, *args):
            n = len(gap)
            return dict(gap=np.zeros(n), phase=np.zeros((n, 3*n-1)),
                        jx=np.zeros((n+1, 3*n-1)), jy=np.zeros((n, 3*n-1)), born_residual=0.)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'result.json'
            argv = ['experiment', '--factor', '1', '--field-mt', '480', '--waves', '.8', '--output', str(path)]
            with patch.object(sys, 'argv', argv), patch.object(limit, 'FieldBackground', Model), \
                 patch.object(limit, 'eigen_record', return_value={'lowest_real': .1}), \
                 patch.object(limit, 'evaluate', side_effect=response), \
                 patch.object(limit, 'finite_wave_matrix', return_value=np.eye(1)), \
                 patch.object(limit, 'local_field', return_value=.89):
                limit.main()
            result = json.loads(path.read_text())
            self.assertEqual(result['status'], 'complete')
            self.assertAlmostEqual(observed[0], -.480/11.544636318986678, places=14)
            self.assertAlmostEqual(result['cases'][0]['field_over_bc0']*.54, .480, places=14)
            self.assertEqual(result['cases'][0]['surface_q'], 1.76)

    def test_local_integral_matches_qualified_depairing_reference(self):
        result = limit.local_field(1.5734345441332431, 6.190642638333088,
                                   1.85/18, limit.matsubara_rule(8))
        self.assertLess(abs(result-.813933974132701), 2e-8)


if __name__ == '__main__':
    unittest.main()
