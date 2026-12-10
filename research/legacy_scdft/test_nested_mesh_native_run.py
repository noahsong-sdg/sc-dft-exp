import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import nested_mesh_native_run as owner


class NativeDenseMeshOwnerTests(unittest.TestCase):
    def fixture(self, root):
        data=dict(cwd=str(root),command=[sys.executable,str(Path(owner.__file__).resolve())],
                  cases=[dict(name=name,grid=n) for name,n in zip(owner.NAMES,(32,32,64))],files=[])
        (root/'run-manifest.json').write_text(json.dumps(data));return data

    def test_owner_stale_output_and_case_mutation_reject_before_compile(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();data=self.fixture(root)
            with patch.object(owner.Path,'cwd',return_value=root),patch.object(owner.subprocess,'run') as compile:
                for name in ('mesh-readback.json','mesh-bridge.x','released32'):
                    (root/name).touch()
                    with self.assertRaisesRegex(ValueError,'Fresh'):owner.run(root)
                    (root/name).unlink()
                data['cases'][2]['grid']=32;(root/'run-manifest.json').write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.run(root)
                compile.assert_not_called()
            self.fixture(root)
            with patch.object(owner.Path,'cwd',return_value=root.parent):
                with self.assertRaisesRegex(ValueError,'owner'):owner.run(root)

    def test_changed_persisted_input_rejects_before_compile(self):
        from inverse_material_run import identity
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();data=self.fixture(root);source=root/'source.xml';source.write_text('old')
            data['files']=[identity(source)];(root/'run-manifest.json').write_text(json.dumps(data));source.write_text('new')
            with patch.object(owner.Path,'cwd',return_value=root),patch.object(owner.subprocess,'run') as compile:
                with self.assertRaises(ValueError):owner.run(root)
                compile.assert_not_called()
            self.assertFalse((root/'build-command.json').exists())


if __name__=='__main__':unittest.main()
