"""Shared Born equilibria preserve independent per-wave responses and closure."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import numpy as np

sys.path.insert(0, str(Path(__file__).parent/'srf'))
import born_cell as cell


class BornWaveTests(unittest.TestCase):
    def test_clean_and_scattered_waves_match_independent_calls_and_ward(self):
        gap=np.array([.8,.9,.95]);q=np.array([1.1,.7,.2]);h=np.array([.1,.3,.7])
        original=[v.copy() for v in [gap,q,h]]
        for gamma in [0.,3.]:
            with patch.object(cell,'frequency',wraps=cell.frequency) as solve:
                shared=cell.frequency_waves(gap,q,h,.31,gamma,[0.,.17,-.5],4,8)
            self.assertEqual(solve.call_count,1)
            for wave,measured in shared.items():
                expected=cell.frequency(gap,q,h,.31,gamma,wave,4,8)
                for key in ['mean','sigma','response','phase','jx','jy','current']:
                    np.testing.assert_allclose(measured[key],expected[key],atol=3e-11,rtol=3e-10)
                defect=np.diff(measured['jx'],axis=0)/h[:,None]-wave*measured['jy']
                np.testing.assert_allclose(defect,2*np.sqrt(6)/np.pi*gap[:,None]*measured['phase'],
                                           atol=5e-11,rtol=5e-10)
                self.assertLess(measured['residual'],2e-12*(1+gamma))
        for value,expected in zip([gap,q,h],original):
            np.testing.assert_array_equal(value,expected)

    def test_changed_profiles_do_not_reuse_a_stale_equilibrium(self):
        args=([.8,.9],[1.1,.2],[.1,.7],.31,3.)
        old=cell.frequency_waves(*args,[0.,.5],4,8)
        changed=cell.frequency_waves([.7,.85],*args[1:],[0.,.5],4,8)
        expected=cell.frequency([.7,.85],*args[1:],.5,4,8)
        np.testing.assert_allclose(changed[.5]['response'],expected['response'],atol=3e-11,rtol=3e-10)
        self.assertGreater(np.max(abs(changed[.5]['sigma']-old[.5]['sigma'])),1e-3)
        old[0.]['sigma'][:]=0.
        self.assertGreater(np.max(abs(old[.5]['sigma'])),.1)

    def test_streamed_matsubara_results_match_single_wave_integration(self):
        args=([.8,.9],[1.1,.2],[.1,.7],.2,3.,([0.,1.,4.],[1.,2.,3.]),1.)
        measured=cell.evaluate_waves(*args,[0.,.17,.5],4,8)
        for wave,value in measured.items():
            expected=cell.evaluate(*args,wave,4,8)
            for key in expected:
                np.testing.assert_allclose(value[key],expected[key],atol=3e-11,rtol=3e-10)

    def test_wave_map_rejects_empty_duplicate_or_nonfinite_keys(self):
        for waves in [[],[.1,.1],[np.nan],[[.1]]]:
            with self.subTest(waves=waves):
                with self.assertRaises(ValueError):
                    cell.frequency_waves([.8],[0.],[.1],.31,3.,waves)
                with self.assertRaises(ValueError):
                    cell.evaluate_waves([.8],[0.],[.1],.2,3.,([0.],[1.]),1.,waves)


if __name__=='__main__':unittest.main()
