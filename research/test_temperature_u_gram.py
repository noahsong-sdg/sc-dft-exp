import contextlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from inverse_material_run import identity
import temperature_u_gram as owner


class OriginalGramOwnerTest(unittest.TestCase):
    def test_unaccepted_parent_rejected(self):
        with patch.object(owner,'accepted',return_value=(dict(counts=[66867,67940],rank=58),{},{})):
            with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.parents('m','r')

    def test_fresh_stage_stale_U_control_cwd_and_terminal_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve();upath=base/'u';upath.write_bytes(bytes(8));compiler=Path('/usr/bin/true')
            pins={str(p):identity(p) for p in (upath,compiler,*(owner.R/name for name in owner.SOURCES))}
            data=dict(upath=str(upath),counts=[66867,67940],rank=58,compiler=str(compiler),pins=pins)
            root=base/'new'
            with patch.object(owner,'parents',return_value=data):
                m=owner.stage('m','r',root);self.assertEqual(owner.replay(root/'run-manifest.json'),m)
                self.assertEqual(m['guard_seconds'],60)
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.stage('m','r',root)
                before=upath.read_bytes();upath.write_bytes(b'stale-U!')
                with self.assertRaisesRegex(ValueError,'changed inverse input'):owner.replay(root/'run-manifest.json')
                upath.write_bytes(before)
                control=root/'saved-u-gram-control.in';before=control.read_bytes();control.write_bytes(before+b'old\n')
                with self.assertRaisesRegex(ValueError,'changed inverse input'):owner.replay(root/'run-manifest.json')
                control.write_bytes(before)
            with self.assertRaisesRegex(ValueError,'owner/limits'):owner.run(root)
            def native(command,**kwargs):
                for name in ('saved-u-gram.x','block-1-gram.bin','block-2-gram.bin','block-1-maxima.bin','block-2-maxima.bin','gram-arithmetic.txt'):
                    (root/name).write_text('isolated fixture')
                return SimpleNamespace(stdout='SAVED_ORIGINAL_U_GRAM_COMPLETE; no kernels or inverse adoption\n',stderr='')
            with contextlib.chdir(root),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'readback',return_value={'fixture':True}),contextlib.redirect_stdout(io.StringIO()):
                result=owner.run(root);self.assertFalse(result['terminal_guard_pass']);self.assertFalse(result['inverse_adopted'])
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.run(root)
            command=json.loads((root/'projection-build-command.json').read_text())
            self.assertIn('-ffp-contract=off',command);self.assertEqual(command[-1],str(root/'saved-u-gram.x'))


if __name__=='__main__':unittest.main()
