"""Nb experiment parameter/seed contracts; no saved spectrum is re-labelled."""
import math
import json
from pathlib import Path
import sys
import unittest
import tempfile
import numpy as np
sys.path.insert(0, str(Path(__file__).parent/'srf'))
from nb_scattering import configuration, seed_state
from nb_scattering_summary import summarize
from stability import KAPPA


class NbScatteringTests(unittest.TestCase):
    def test_scattering_does_not_rescale_clean_material(self):
        for ell in [math.inf, 10., 3., 1.]:
            s, h = configuration(ell, 24, 8.)
            self.assertEqual(s['kappa_clean'], KAPPA)
            self.assertEqual(s['ratio'], .2)
            self.assertAlmostEqual(s['gamma'], 0. if math.isinf(ell) else math.pi/(2*ell))
            self.assertAlmostEqual(sum(h), 8.)
            self.assertGreater(min(h), 0.)
        with self.assertRaises(ValueError):
            configuration(0., 24, 8.)

    def test_preexisting_nb_seed_is_only_an_interpolated_guess(self):
        old = dict(widths=[[1., 1.]], gap=[.8, 1.], potential=[.6, .2], history=[1e-10])
        seed = seed_state(dict(cases=[old]), np.full(4, .5))
        np.testing.assert_allclose(seed, [.8, .85, .95, 1., .6, .5, .3, .2])
        self.assertNotIn('background_qualified', old)

    def test_stale_or_unqualified_seed_is_not_admitted(self):
        old = dict(widths=[[1., 1.]], gap=[.8, 1.], potential=[.6, .2], history=[1e-4])
        with self.assertRaisesRegex(ValueError, 'Qualified'):
            seed_state(old, np.ones(2))
        old['history'] = [1e-12]
        old['background_qualified'] = False
        with self.assertRaisesRegex(ValueError, 'Qualified'):
            seed_state(old, np.ones(2))
        old['background_qualified'] = True
        old['gap'] = [1.]
        with self.assertRaisesRegex(ValueError, 'shapes'):
            seed_state(old, np.ones(2))

    def test_summary_recovers_known_fold_without_calling_it_a_bound(self):
        # B(q)=.3-.1*(q-2)^2; endpoint field ordering alone misses the maximum.
        cases = []
        for q in [1.9, 2.2]:
            cases.append(dict(surface_q=q, field_tesla=.3-.1*(q-2)**2,
                              field_slope_tesla=-.2*(q-2), background_qualified=True,
                              history=[1e-12], uniform=dict(lowest_real=2-q),
                              modes=[dict(wave=.1, lowest_real=2-q, ward_defect=1e-14)]))
        record = dict(status='complete', cases=cases, bc_temperature_over_bc0=.95,
                      settings=dict(ell_over_xi=3, cells=24, depth=8,
                                    polar=16, azimuths=32, bc0_tesla=.2,
                                    frequency_nodes=[0., 1.]))
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)/'fold.json'
            path.write_text(json.dumps(record))
            result = summarize(path)
            self.assertAlmostEqual(result['interpolated_q'], 2.)
            self.assertAlmostEqual(result['interpolated_field_mt'], 300.)
            self.assertGreater(result['interpolated_field_mt'], max(result['endpoint_fields_mt']))
            cases[1]['uniform']['lowest_real'] = .1
            path.write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, 'not bracketed'):
                summarize(path)


if __name__ == '__main__':
    unittest.main()
