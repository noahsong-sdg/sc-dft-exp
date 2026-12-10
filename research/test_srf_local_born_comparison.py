"""Independent-limit controls for the adaptive local Born comparator."""
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np
ROOT = Path(__file__).parent/'srf'
with patch.object(sys, 'path', [str(ROOT), *sys.path]):
    from local_born_comparison import threshold
    from bulk_threshold_benchmark import reference_threshold
    from stability import matsubara_rule


class LocalBornComparisonTests(unittest.TestCase):
    def test_adaptive_search_matches_existing_dirty_bracket_and_maxwell_identity(self):
        rule = matsubara_rule(8, 8192, 6)
        expected = reference_threshold(6.190642638333088, .2, rule)
        result = threshold(6.190642638333088, .2, rule, 16)
        # The legacy 33-step gap bisection jitters a flat current maximum.
        # Compare q to 2e-5; the field identities below carry the decision.
        self.assertLess(abs(result['critical']['q']-expected['q']), 2e-5)
        # Flat-maximum location noise also moves the reported field.
        # Require agreement within .002 mT at Bc0=200 mT; do not treat
        # the optimizer's tiny search interval as a field error bound.
        self.assertLess(abs(result['field_over_bc0']-expected['field_over_bc0']), 1e-5)
        self.assertLess(abs(result['maxwell_field_over_bc0']-result['field_over_bc0']), 2e-7)
        currents = [s['current'] for s in result['search_states']]
        self.assertTrue(all(b < a for a, b in zip(currents[:-2], currents[1:-1])))
        self.assertGreater(currents[-1], currents[-2])

    def test_clean_near_tc_matches_large_kappa_gl_limit(self):
        result = threshold(0., .999, matsubara_rule(8, 8192, 6), 16)
        self.assertLess(abs(result['field_over_bc0']/result['bc_over_bc0']-math.sqrt(5)/3), .001)
        self.assertLess(abs(result['maxwell_field_over_bc0']-result['field_over_bc0']), 2e-7)


if __name__ == '__main__':
    unittest.main()
