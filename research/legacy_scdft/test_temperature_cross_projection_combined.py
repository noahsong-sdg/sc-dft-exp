"""Matched source/fresh-root owner boundaries; numerical core tested separately."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_cross_projection_combined as owner


class CombinedProjectionOwnerTest(unittest.TestCase):
    def test_unchecked_parent_rejected(self):
        with patch.object(owner,'accepted',return_value=(dict(counts=[66867,67940],rank=58,temperature_kelvin=2),{},{})):
            with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.parents('m','r')

    def test_stage_replay_control_identity_freshness_and_no_adoption(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve();paths=[base/name for name in ('c','state','k1','k2','lib.a','u')]
            for path in paths:path.write_bytes(bytes(8))
            compiler=Path('/usr/bin/true');pins={str(p):identity(p) for p in (*paths,compiler,*(owner.R/name for name in owner.SOURCES))}
            data=dict(cpath=str(paths[0]),statepath=str(paths[1]),upath=str(paths[5]),kernels=list(map(str,paths[2:4])),counts=[66867,67940],rank=58,
                stopat=64,repeats=8,beta=owner.expected_beta(2),compiler=str(compiler),libraries=[str(paths[4])],pins=pins)
            root=base/'new'
            with patch.object(owner,'parents',return_value=data):
                m=owner.stage('m','r',root);self.assertEqual(owner.replay(root/'run-manifest.json'),m)
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.stage('m','r',root)
                control=root/'combined-projection-control.in';before=control.read_bytes();control.write_bytes(before+b'stale\n')
                with self.assertRaisesRegex(ValueError,'changed inverse input'):owner.replay(root/'run-manifest.json')
                control.write_bytes(before)
                up=paths[5];original=up.read_bytes();up.write_bytes(b'stale-U!')
                with self.assertRaisesRegex(ValueError,'changed inverse input'):owner.replay(root/'run-manifest.json')
                up.write_bytes(original)
            with self.assertRaisesRegex(ValueError,'owner/limits'):owner.run(root)
            def native(command,**kwargs):
                for name in ('cross-projection.x','separate-h.bin','combined-h.bin','separate-g.bin','combined-g.bin','separate-raw.bin','combined-raw.bin','combined-timing.txt','cross_projection_blocked.mod','cross_projection_combined.mod'):
                    (root/name).write_text('isolated owner fixture')
                return SimpleNamespace(stdout='SAVED_COMBINED_PROJECTION_COMPLETE; no kernels or inverse adoption\n',stderr='')
            with contextlib.chdir(root),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'readback',return_value={'fixture':True}),contextlib.redirect_stdout(io.StringIO()):
                result=owner.run(root);self.assertFalse(result['terminal_guard_pass']);self.assertFalse(result['complete_H'])
                self.assertFalse(result['inverse_adopted']);self.assertFalse(result['native_kernels_evaluated'])
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.run(root)
