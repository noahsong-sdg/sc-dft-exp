import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from prepare_nested_velocity import run


class PrepareNestedVelocityTests(unittest.TestCase):
    def test_owner_protocol_stale_output_and_stale_input_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();mp=root/'run-manifest.json'
            owner=Path(__file__).resolve().parent/'prepare_nested_velocity.py'
            base=dict(cwd=str(root),command=[sys.executable,str(owner)],coarse_grid=32,source_grid=32,q=[1e-12,0.,0.],files=[])
            mp.write_text(json.dumps(base))
            with self.assertRaisesRegex(ValueError,'owner'):run(root)
            with patch('prepare_nested_velocity.Path.cwd',return_value=root):
                for key,value in (('coarse_grid',64),('source_grid',48),('q',[1.,0.,0.])):
                    mp.write_text(json.dumps(dict(base,**{key:value})))
                    with self.subTest(key=key),self.assertRaisesRegex(ValueError,'protocol'):run(root)
                mp.write_text(json.dumps(base));(root/'nested-velocity.bin').write_bytes(b'stale')
                with self.assertRaisesRegex(ValueError,'Fresh'):run(root)
                (root/'nested-velocity.bin').unlink()
                p=root/'changed';p.write_text('new')
                mp.write_text(json.dumps(dict(base,files=[dict(path=str(p),bytes=3,sha256='0'*64)])))
                with self.assertRaisesRegex(ValueError,'changed inverse'):run(root)
