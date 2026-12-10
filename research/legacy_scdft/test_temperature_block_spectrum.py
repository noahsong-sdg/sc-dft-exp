"""Current-parent, scaling and fresh-owner contracts; numerical core tested separately."""
import array
import contextlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_block_spectrum as owner


class TemperatureBlockSpectrumTest(unittest.TestCase):
    def test_scaling_convention_positive_domain_and_stale_parent_rejection(self):
        state = [[0., .25], [0., -.5], [.5, .25], [.25, .5], [.5, 1.]]
        h = owner.scalings(state, 2.)
        self.assertEqual(h['unit'], [1., 1.]); self.assertEqual(h['gap_thermal'][0], 1.)
        self.assertAlmostEqual(h['quadrature_derivative'][0], (1.25*.25*.5)**-.5)
        state[-1][0] = 0.
        with self.assertRaisesRegex(ValueError, 'positive measure'):owner.scalings(state, 2.)
        with tempfile.TemporaryDirectory() as directory:
            mp = Path(directory)/'manifest'; rp = Path(directory)/'result'
            mp.write_text('{}'); rp.write_text('{}')
            checked = dict(temperature_kelvin=2)
            with patch.object(owner, 'defect_readback', return_value=checked), patch.object(owner, 'check_pins', return_value={}):
                with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.parents(mp, rp)

    def fixture(self, base):
        u = base/'u'; u.write_bytes(bytes(8)); c = base/'c'; c.write_bytes(bytes(8))
        lib = base/'libfixture.a'; lib.write_text('isolated pinned reference fixture')
        compiler = Path('/usr/bin/true')
        paths = [u, c, lib, compiler, *(owner.R/name for name in owner.SOURCES)]
        pins = {str(p):identity(p) for p in paths}
        return dict(upath=str(u), cpath=str(c), counts=[3, 4], rank=2, compiler=str(compiler),
                    libraries=[str(lib)], diagonal=[.5]*7, scalings={name:[1.+i/8 for i in range(7)] for name in owner.MODES}, pins=pins)

    def test_stage_parent_replay_owner_limits_output_freshness_and_console(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory).resolve(); data = self.fixture(base); root = base/'new'
            with patch.object(owner, 'parents', return_value=data):
                m = owner.stage(base/'pm', base/'pr', root)
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.stage(base/'pm', base/'pr', root)
                self.assertEqual(owner.replay_inputs(root/'run-manifest.json'), m)
                h = root/'unit/scaling.bin'; before = h.read_bytes(); h.write_bytes(array.array('d', [2.]*7).tobytes())
                with self.assertRaisesRegex(ValueError, 'changed inverse input'):owner.replay_inputs(root/'run-manifest.json')
                h.write_bytes(before)
            with self.assertRaisesRegex(ValueError, 'owner/limits'):owner.run(root)
            def native(command, **kwargs):
                (root/'block-spectrum.x').write_text('isolated executable fixture')
                if len(command) == 1:
                    for name in owner.PAYLOADS:(Path(kwargs['cwd'])/name).write_text('isolated native output')
                return SimpleNamespace(stdout='SAVED_BLOCK_FACTOR_SPECTRUM_PASS; no kernels or full-space certificate\n', stderr='')
            with contextlib.chdir(root), patch.object(owner.subprocess, 'run', side_effect=native), \
                 patch.object(owner, 'readback', return_value={'isolated_fixture':True}), contextlib.redirect_stdout(io.StringIO()):
                result = owner.run(root); self.assertFalse(result['terminal_guard_pass'])
                self.assertFalse(result['native_kernels_evaluated']); self.assertEqual(len(result['outputs']), 32)
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.run(root)
