"""Derivative finite differences and stale matched-state boundary controls."""
import array
import json
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
from temperature_candidate_readback import occupation
import temperature_inverse_inputs as owner
from temperature_z_run import expected_beta


class OccupationDerivativeTest(unittest.TestCase):
    def test_independent_centered_differences_symmetry_and_limits(self):
        beta = expected_beta(2)
        self.assertEqual(owner.derivative(0., 0., beta), 1.)
        for x, gap in ((0., 1e-5), (1e-6, 2e-5), (.001, .0001), (0., 0.)):
            h = 1e-9
            finite = (occupation(x, gap+h, beta)-occupation(x, gap-h, beta))/(2*h)
            exact = owner.derivative(x, gap, beta)
            self.assertLess(abs(exact-finite), 2e-8)
            self.assertEqual(exact, owner.derivative(-x, -gap, beta))
        self.assertAlmostEqual(owner.derivative(.001, 0., beta), 1.)
        # The thermal derivative remains positive after tanh rounds to one.
        self.assertGreater(owner.derivative(0., .0005, beta), 0.)
        for args in ((0., 0., 0.), (math.nan, 0., beta), (0., math.inf, beta)):
            with self.assertRaises(ValueError):owner.derivative(*args)


class MatchedInverseInputsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.basis = self.root/'basis'; self.basis.mkdir()
        self.geometry = self.root/'geometry'
        self.zroot = self.root/'z'; self.zroot.mkdir()
        self.candidate = self.root/'candidate'; self.candidate.mkdir()
        self.beta = expected_beta(2)
        self.context = 'a'*64
        self.counts = [1, 2, 2, 1]
        self.gap = [1e-4, 0., 2e-4, 3e-4]
        self.state = dict(xi=[0., 0., .001, -.001], dk=[1., 0., 1., 1.])
        self.saved = [-3*x for x in self.gap]
        self.completed_manifest = self.root/'completed.json'
        self.completed_manifest.write_text(json.dumps(dict(cwd=str(self.zroot))))
        raw = self.basis/'occupation-preparation.json'
        raw.write_text(json.dumps(dict(geometry_root=str(self.geometry), context_sha256=self.context)))
        self.prep = self.root/'prep.json'
        self.prep.write_text(json.dumps(dict(output_root=str(self.basis), raw_preparation=identity(raw))))
        (self.basis/'basis.meta').write_text(f'tc-basis-v1\n4 1\n{self.beta}\n{self.context}\n1 10 10 2 1 2\n')
        (self.basis/'basis.bin').write_bytes(array.array('d', [0.]*8).tobytes())
        (self.candidate/'temperature-candidate.bin').write_bytes(array.array('d', [1., 2., *self.gap, *self.gap]).tobytes())
        (self.candidate/'temperature-candidate.meta').write_text('\n'.join(['fixture']*3+[self.context]+['fixture']*3)+'\n')
        (self.zroot/'full-z.bin').write_bytes(array.array('d', [2.]*4).tobytes())
        paths = (self.completed_manifest, self.prep, raw, self.basis/'basis.meta', self.basis/'basis.bin')
        self.pins = {str(p):identity(p) for p in paths}
        self.observed = dict(full_native_residual_verified=True, phase='full')
        self.m = dict(cwd=str(self.root), phase='full', candidate_manifest='candidate-manifest',
                      candidate_result='candidate-result', oracle_manifest='z-manifest', oracle_result='z-result',
                      context_sha256='b'*64)
        self.cm = dict(cwd=str(self.candidate), preparation_manifest=str(self.prep), context_sha256=self.context)
        self.cr = dict(temperature_kelvin=2, reduced_candidate_verified=True, dimensions=[1, 2, 2, 1, 1, 2], context_sha256=self.context)
        self.zm = dict(geometry_root=str(self.geometry), completed_manifest=str(self.completed_manifest))
        self.zr = dict(temperature_kelvin=2, six_uncached_full_sums_bitwise_equal=True)

    def invoke(self, recorded=None):
        parents = [(self.m, self.observed if recorded is None else recorded, self.pins),
                   (self.cm, self.cr, {}), (self.zm, self.zr, {})]
        with patch.object(owner, 'accepted', side_effect=parents), \
             patch.object(owner, 'native_arrays', return_value=(self.counts, self.state)), \
             patch.object(owner, 'readback', return_value=self.observed), \
             patch.object(owner, 'checkpoint', return_value=self.saved):
            return owner.load('manifest', 'result')

    def test_matched_active_derivative_residual_and_zero_padding(self):
        result = self.invoke()
        self.assertEqual(result['residual'], array.array('d', [0.]*4))
        self.assertEqual(result['diagonal'][1], 0.)
        self.assertEqual(result['diagonal'][0], owner.derivative(0., 1e-4, self.beta))
        self.assertEqual(result['basis'], self.basis/'basis.bin')
        self.assertEqual(result['operator_sha256'], self.context)
        self.assertNotEqual(result['operator_sha256'], result['action_context_sha256'])

    def test_reject_stale_basis_temperature_unaccepted_or_changed_readback(self):
        with self.assertRaisesRegex(ValueError, 'Unaccepted'):
            self.invoke(dict(full_native_residual_verified=False))
        with self.assertRaisesRegex(ValueError, 'replayed'):
            self.invoke(dict(full_native_residual_verified=True, phase='qualification'))
        path = self.basis/'basis.meta'; original = path.read_text()
        for text in (original.replace(self.context, 'c'*64), original.replace(str(self.beta), '1.')):
            path.write_text(text); self.pins[str(path)] = identity(path)
            with self.assertRaisesRegex(ValueError, 'basis'):self.invoke()

    def test_reject_changed_publication_missing_pin_and_nonzero_padding(self):
        self.state['xi'][1] = 1.
        with self.assertRaisesRegex(ValueError, 'padding'):self.invoke()
        self.state['xi'][1] = 0.
        del self.pins[str(self.basis/'basis.bin')]
        with self.assertRaisesRegex(ValueError, 'provenance'):self.invoke()
        self.pins[str(self.basis/'basis.bin')] = identity(self.basis/'basis.bin')
        raw = self.basis/'occupation-preparation.json'
        raw.write_text(raw.read_text()+'\n'); self.pins[str(raw)] = identity(raw)
        with self.assertRaisesRegex(ValueError, 'publication|published'):self.invoke()
