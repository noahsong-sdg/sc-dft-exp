import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from build_nested_velocity_response import build
from fetch_public_response_inputs import digest


class BuildNestedVelocityResponseTests(unittest.TestCase):
    def test_separate_build_pins_inputs_and_rejects_stale_parent_output(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();parent=root/'parent';(parent/'probe').mkdir(parents=True)
            exe=parent/'probe/velocity-moment-probe.x';exe.write_text('original')
            meta=parent/'build-result.json';meta.write_text(json.dumps(dict(point_capacity=300000,executable=str(exe),executable_sha256=digest(exe))))
            (parent/'qe').mkdir();(parent/'qe/make.inc').write_text('fixture')
            (parent/'lib.a').write_text('library');(parent/'fixture.mod').write_text('module')
            upstream=root/'upstream.f90';upstream.write_text('fixture')
            destination=root/'new'
            def compile(command,cwd,**kwargs):
                self.assertIn('nested_velocity_probe.mk',command[2])
                (cwd/'velocity-moment-probe.x').write_text('new executable')
            with patch('build_nested_velocity_response.generate',return_value='generated geometry'),patch('build_nested_velocity_response.subprocess.run',side_effect=compile):
                result=build(parent,upstream,destination)
                self.assertTrue(result['velocity_input_required']);self.assertFalse(result['numerical_response_qualified'])
                self.assertEqual((destination/'probe/current_geometry.f90').read_text(),'generated geometry')
                self.assertEqual(exe.read_text(),'original')
                with self.assertRaisesRegex(ValueError,'Fresh'):build(parent,upstream,destination)
            exe.write_text('changed')
            with self.assertRaisesRegex(ValueError,'parent'):build(parent,upstream,root/'rejected')
            self.assertFalse((root/'rejected').exists())

    def test_source_hash_rejected_before_output_creation(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();parent=root/'parent';(parent/'probe').mkdir(parents=True)
            exe=parent/'probe/velocity-moment-probe.x';exe.write_text('original')
            (parent/'build-result.json').write_text(json.dumps(dict(point_capacity=300000,executable=str(exe),executable_sha256=digest(exe))))
            upstream=root/'changed.f90';upstream.write_text('wrong hash')
            with self.assertRaisesRegex(ValueError,'source differs'):build(parent,upstream,root/'rejected')
            self.assertFalse((root/'rejected').exists())
