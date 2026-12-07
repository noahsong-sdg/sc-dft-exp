"""Nb experiment parameter/seed contracts; no saved spectrum is re-labelled."""
import math
import json
from pathlib import Path
import sys
import unittest
import tempfile
from unittest.mock import patch
import numpy as np
sys.path.insert(0, str(Path(__file__).parent/'srf'))
from nb_scattering import configuration, seed_state
import nb_scattering as study
from nb_scattering_summary import summarize
from stability import KAPPA


class NbScatteringTests(unittest.TestCase):
    def test_uniform_only_preserves_background_without_claiming_wave_qualification(self):
        class Model:
            def __init__(self, layers):
                self.n = len(layers[0][1])
            def solve(self, q, seed, progress=None):
                if progress is not None:progress(seed.copy(), (1e-12,))
                return dict(state=seed, gap=seed[:self.n], potential=seed[self.n:],
                            magnetic=np.zeros(self.n+1), history=[1e-12])
            def branch_tangent(self, profile):
                return None, 0.
            def zero_wave(self, profile):
                return np.eye(2*self.n)
            def work_weights(self):
                return np.ones(2*self.n)
        def response(gap, *args):
            n = len(gap)
            return dict(phase=np.zeros((n, 3*n-1)), jx=np.zeros((n+1, 3*n-1)),
                        jy=np.zeros((n, 3*n-1)), born_residual=0.)
        with tempfile.TemporaryDirectory() as temporary:
            seed = Path(temporary)/'seed.json'
            seed.write_text(json.dumps(dict(widths=[[1.]*4], gap=[1.]*4,
                                           potential=[.2]*4, history=[1e-12])))
            def shared_response(gap, q, h, ratio, gamma, rule, bulk, waves, *angles):
                self.assertEqual(ratio, .6)
                return {wave: response(gap) for wave in waves}
            for uniform_only, joint in [(False, False), (True, False), (False, True), (True, True)]:
                path = Path(temporary)/f'{uniform_only}_{joint}.json'
                argv = ['experiment', '--clean', '--qs', '1.5', '--cells', '4',
                        '--seed', str(seed), '--waves', '.125', '--output', str(path)]
                if uniform_only:
                    argv.append('--uniform-only')
                if joint:
                    argv.extend(['--joint-waves', '--ratio', '.6', '--waves', '.125', '.5'])
                with patch.object(sys, 'argv', argv), patch.object(study, 'Background', Model), \
                     patch.object(study, 'evaluate', side_effect=response) as transport, \
                     patch.object(study, 'evaluate_waves', side_effect=shared_response) as shared, \
                     patch.object(study, 'finite_wave_matrix', return_value=np.eye(1)), \
                     patch.object(study, 'eigen_record', side_effect=[{'lowest_real': .1},
                         {'lowest_real': -.1 if joint else .1}, {'lowest_real': .2}]):
                    study.main()
                result = json.loads(path.read_text())
                case = result['cases'][0]
                self.assertEqual(result['status'], 'complete')
                self.assertTrue(case['background_qualified'])
                self.assertEqual(transport.call_count, 0 if uniform_only or joint else 1)
                self.assertEqual(shared.call_count, int(joint and not uniform_only))
                self.assertEqual(result['settings']['ratio'], .6 if joint else .2)
                self.assertEqual(result['settings']['joint_waves'], joint)
                self.assertEqual(len(case['modes']), 0 if uniform_only else (2 if joint else 1))
                self.assertEqual(case['status'], 'uniform_positive_unprobed' if uniform_only
                                 else ('sampled_negative' if joint else 'sampled_positive'))

    def test_duplicate_joint_waves_fail_before_loading_a_seed(self):
        with tempfile.TemporaryDirectory() as temporary:
            argv = ['experiment', '--clean', '--qs', '1.5', '--joint-waves',
                    '--waves', '.125', '.125', '--seed', '/missing/seed.json',
                    '--output', str(Path(temporary)/'result.json')]
            with patch.object(sys, 'argv', argv), self.assertRaisesRegex(ValueError, 'Distinct'):
                study.main()

    def test_driver_interruption_persists_an_unqualified_iterate(self):
        class InterruptedModel:
            def __init__(self,layers):pass
            def solve(self,q,seed,progress=None):
                progress(seed,(10.,))
                trial=seed.copy();trial[0]=.7
                progress(trial,(10.,1e-4))
                raise InterruptedError('simulated pressure interruption')
        with tempfile.TemporaryDirectory() as temporary:
            seed=Path(temporary)/'seed.json';output=Path(temporary)/'output.json'
            seed.write_text(json.dumps(dict(widths=[[1.]*4],gap=[1.]*4,
                potential=[.2]*4,history=[1e-12])))
            argv=['experiment','--clean','--qs','1.5','--cells','4',
                  '--seed',str(seed),'--output',str(output)]
            with patch.object(sys,'argv',argv), patch.object(study,'Background',InterruptedModel):
                with self.assertRaises(InterruptedError):study.main()
            saved=json.loads(output.read_text());case=saved['cases'][0]
            self.assertEqual(saved['status'],'unresolved')
            self.assertFalse(case['background_qualified'])
            self.assertNotIn('uniform',case)
            self.assertFalse(case['last_iterate']['background_qualified'])
            self.assertEqual(case['last_iterate']['history'],[10.,1e-4])
            self.assertEqual(seed_state(saved,np.array(case['last_iterate']['widths'][0]),use_iterate=True)[0],.7)
            self.assertFalse(output.with_name(output.name+'.tmp').exists())

    def test_saved_unqualified_iterate_is_an_explicit_guess_only(self):
        iterate=dict(widths=[[1.,1.]],gap=[.8,1.],potential=[.6,.2],
                     history=[10.,1e-4],background_qualified=False)
        data=dict(cases=[dict(background_qualified=False,last_iterate=iterate)])
        with self.assertRaisesRegex(ValueError,'Qualified'):
            seed_state(data,np.ones(2))
        np.testing.assert_allclose(seed_state(data,np.ones(2),use_iterate=True),[.8,1.,.6,.2])
        self.assertFalse(iterate['background_qualified'])
        # Pre-change interrupted artifacts have no iterate and cannot invent one.
        with self.assertRaisesRegex(ValueError,'Saved iterate'):
            seed_state(dict(cases=[dict(background_qualified=False)]),np.ones(2),use_iterate=True)
        iterate['gap']=[np.nan,1.]
        with self.assertRaisesRegex(ValueError,'Finite positive'):
            seed_state(data,np.ones(2),use_iterate=True)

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

    def test_temperature_changes_only_the_requested_material_temperature(self):
        original, h = configuration(1., 8, 10.)
        changed, new_h = configuration(1., 8, 10., .6)
        self.assertEqual(changed['ratio'], .6)
        np.testing.assert_array_equal(h, new_h)
        changed['ratio'] = original['ratio']
        self.assertEqual(changed, original)
        for ratio in [0., 1., -.1, np.nan, np.inf]:
            with self.assertRaises(ValueError):
                configuration(1., 8, 10., ratio)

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
