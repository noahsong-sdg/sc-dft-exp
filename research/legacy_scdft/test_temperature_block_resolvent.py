"""Matched correction parent/fresh-owner contracts; numerical core tested separately."""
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
import temperature_block_resolvent as owner


class TemperatureBlockResolventTest(unittest.TestCase):
    def test_unrechecked_or_wrong_state_parent_rejected(self):
        with patch.object(owner, 'accepted', return_value=(dict(counts=[66867, 67940], rank=58, temperature_kelvin=2),
                                                         dict(independent_persisted_recheck=False), {})):
            with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.parents('m', 'r')

    def test_stage_replay_owner_freshness_and_no_false_adoption(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory).resolve(); paths = [base/name for name in ('u', 'c', 'd', 'libfixture.a')]
            for p in paths:p.write_bytes(bytes(8))
            compiler = Path('/usr/bin/true')
            pins = {str(p):identity(p) for p in (*paths, compiler, *(owner.R/name for name in owner.SOURCES))}
            data = dict(upath=str(paths[0]), cpath=str(paths[1]), diagonal_path=str(paths[2]), counts=[3, 4], rank=2,
                        compiler=str(compiler), libraries=[str(paths[3])], rhs=array.array('d', [.125]*7), pins=pins)
            root = base/'new'
            with patch.object(owner, 'parents', return_value=data):
                m = owner.stage(base/'pm', base/'pr', root)
                self.assertEqual(owner.replay(root/'run-manifest.json'), m)
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.stage(base/'pm', base/'pr', root)
                rhs = root/'base-residual.bin'; original = rhs.read_bytes(); rhs.write_bytes(bytes(56))
                with self.assertRaisesRegex(ValueError, 'changed inverse input'):owner.replay(root/'run-manifest.json')
                rhs.write_bytes(original)
            with self.assertRaisesRegex(ValueError, 'owner/limits'):owner.run(root)
            def native(command, **kwargs):
                (root/'block-resolvent.x').write_text('isolated executable fixture')
                if len(command) == 1:
                    for side in (1, 2):
                        for suffix in ('matrix.bin', 'status.txt'):(root/f'block-{side}-{suffix}').write_text('isolated native fixture')
                return SimpleNamespace(stdout='SAVED_BLOCK_RESOLVENT_COMPLETE; no kernels or inverse adoption\n', stderr='')
            with contextlib.chdir(root), patch.object(owner.subprocess, 'run', side_effect=native), \
                 patch.object(owner, 'readback', return_value={'isolated_fixture':True}), contextlib.redirect_stdout(io.StringIO()):
                result = owner.run(root)
                self.assertFalse(result['terminal_guard_pass']); self.assertFalse(result['inverse_adopted'])
                self.assertFalse(result['native_kernels_evaluated'])
                with self.assertRaisesRegex(ValueError, 'Fresh'):owner.run(root)
