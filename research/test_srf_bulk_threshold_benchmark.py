"""External-limit checks for the independent bulk-threshold experiment."""
import importlib.util
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).parent/'srf'
with patch.object(sys, 'path', [str(ROOT), *sys.path]):
    spec = importlib.util.spec_from_file_location('bulk_benchmark', ROOT/'bulk_threshold_benchmark.py')
    benchmark = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(benchmark)
    spec = importlib.util.spec_from_file_location('usadel_threshold', ROOT/'usadel_threshold_reference.py')
    usadel = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(usadel)


class BulkThresholdBenchmarkTests(unittest.TestCase):
    def test_zero_current_anderson_limit_for_analytic_reference(self):
        omega = np.array([.1, 1., 30.])
        for gamma in [6.190642638333088, 640.]:
            f, g, current = benchmark.analytic_state(.83, 0., gamma, omega, np.ones(3))
            np.testing.assert_allclose(f*f+g*g, 1., atol=3e-16)
            np.testing.assert_allclose(f, .83/np.hypot(omega, .83), atol=1e-16)
            self.assertEqual(current, 0.)

    def test_high_frequency_born_residual_respects_floating_point_spacing(self):
        nodes, weights = benchmark.matsubara_rule(16, 16384, 6)
        factor = 2*.6*math.exp(.5772156649015329)
        omega = factor*(nodes+.5)
        delta, q = .2720981897987428, .017007936622937907
        f, g, current = benchmark.analytic_state(delta, q, math.pi/20, omega, factor*weights)
        self.assertTrue(np.isfinite(f).all() and np.isfinite(g).all())
        self.assertLess(current, 0.)
        self.assertLess(abs(f[-1]*omega[-1]/delta-1), 1e-8)
        self.assertLess(abs(g[-1]-1), 1e-9)

    def test_dirty_published_threshold_matches_maxwell_current_integral(self):
        result = benchmark.dirty_zero_temperature()
        z = result['zeta']
        # Independently differentiate the analytic dirty depairing current.
        derivative = 1/(2*z)-3*math.pi/8-(4/(3*math.pi))/(1-4*z/(3*math.pi))
        self.assertLess(abs(derivative), 2e-15)
        nodes, weights = np.polynomial.legendre.leggauss(24)
        zeta = (nodes+1)*z/2
        delta = np.exp(-math.pi*zeta/4)
        # Maxwell integral with s=zeta*Delta and dirty stiffness.
        field2 = math.pi*z/2*np.dot(weights, delta**2*(1-4*zeta/(3*math.pi))*(1-math.pi*zeta/4))
        self.assertAlmostEqual(math.sqrt(field2), result['field_over_bc0'], places=13)
        self.assertLess(abs(result['field_over_bc0']-.795), .001)

    def test_finite_temperature_usadel_approaches_published_cold_limit(self):
        nodes, weights = benchmark.matsubara_rule(16, 65536, 8)
        result = usadel.threshold(.025, nodes, weights, benchmark.bulk_gap(.025))
        self.assertLess(abs(result['field_over_bc0']-benchmark.dirty_zero_temperature()['field_over_bc0']), 5e-5)


if __name__ == '__main__':
    unittest.main()
