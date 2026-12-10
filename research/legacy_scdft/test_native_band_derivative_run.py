import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys

from native_band_derivative_run import run


class NativeBandDerivativeOwnerTests(unittest.TestCase):
    def test_wrong_owner_stale_outputs_changed_protocol_and_missing_pins(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve()
            owner=Path(__file__).resolve().parent/'native_band_derivative_run.py'
            base=dict(cwd=str(root),command=[sys.executable,str(owner)],grid=32,
                      sample_stride=4,q=[.31,-.7,.23],files=[])
            mp=root/'run-manifest.json';mp.write_text(json.dumps(base))
            with self.assertRaisesRegex(ValueError,'owner'):run(root)
            with patch('native_band_derivative_run.Path.cwd',return_value=root):
                for key,value in (('grid',64),('sample_stride',2),('q',[1.,0.,0.])):
                    mp.write_text(json.dumps(dict(base,**{key:value})))
                    with self.subTest(key=key),self.assertRaisesRegex(ValueError,'protocol'):run(root)
                mp.write_text(json.dumps(base));(root/'derivative-readback.json').write_text('{}')
                with self.assertRaisesRegex(ValueError,'Fresh'):run(root)
                (root/'derivative-readback.json').unlink()
                changed=root/'changed';changed.write_text('new')
                mp.write_text(json.dumps(dict(base,files=[dict(path=str(changed),bytes=3,sha256='0'*64)])))
                with self.assertRaisesRegex(ValueError,'changed inverse'):run(root)
