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
                return dict(state=seed, gap=seed[:self.n], potential=seed[self.n:],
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

    def test_local_integral_matches_qualified_depairing_reference(self):
        result = limit.local_field(1.5734345441332431, 6.190642638333088,
                                   1.85/18, limit.matsubara_rule(8))
        self.assertLess(abs(result-.813933974132701), 2e-8)


if __name__ == '__main__':
    unittest.main()
