"""Owner freshness/provenance boundaries, independent of numerical fixtures."""
import contextlib
import io
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_joint_projection as owner


class JointOwnerTest(unittest.TestCase):
    def test_unchecked_parent_rejected(self):
        with patch.object(owner,'accepted',return_value=(dict(counts=[66867,67940],rank=58,temperature_kelvin=2),{},{})):
            with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.parents('m','r')

    def test_stage_replay_freshness_and_scoped_run(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve();paths={name:base/name for name in ('c','state','u','q','weights','k1','k2')}
            for p in paths.values():p.write_bytes(bytes(8))
            compiler=Path('/usr/bin/true')
            pins={str(p):identity(p) for p in (*paths.values(),compiler,*(owner.R/name for name in owner.SOURCES))}
            data=dict(cpath=str(paths['c']),statepath=str(paths['state']),upath=str(paths['u']),qpath=str(paths['q']),
                      weights=str(paths['weights']),kernels=[str(paths[k]) for k in ('k1','k2')],counts=[66867,67940],rank=58,
                      stopat=64,repeats=8,beta=78943.75620101669,compiler=str(compiler),pins=pins)
            root=base/'new'
            with patch.object(owner,'parents',return_value=data):
                m=owner.stage('m','r',root);self.assertEqual(owner.replay(root/'run-manifest.json'),m)
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.stage('m','r',root)
                for p in (root/'joint-projection-control.in',paths['q'],paths['weights']):
                    before=p.read_bytes();p.write_bytes(before+b'stale')
                    with self.assertRaisesRegex(ValueError,'changed inverse input'):owner.replay(root/'run-manifest.json')
                    p.write_bytes(before)
                with self.assertRaisesRegex(ValueError,'owner/limits'):owner.run(root)
                def native(command,**kwargs):
                    for name in owner.OUTPUTS:
                        if name!='joint-build-command.json':(root/name).write_text('isolated owner fixture')
                    return SimpleNamespace(stdout='SAVED_JOINT_PROJECTION_COMPLETE; nearest gradual; no kernels or inverse adoption\n',stderr='')
                with contextlib.chdir(root),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'readback',return_value={'fixture':True}),contextlib.redirect_stdout(io.StringIO()):
                    result=owner.run(root)
                    for key in ('terminal_guard_pass','native_kernels_evaluated','full_space_norm_measured','conditioned_gap_error_bounded','physical_response_verified'):
                        self.assertFalse(result[key])
                    with self.assertRaisesRegex(ValueError,'Fresh'):owner.run(root)
