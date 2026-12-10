import contextlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import failed_inverse_diagnosis as owner
from inverse_material_run import identity


class FailedInverseDiagnosisTest(unittest.TestCase):
    def fixture(self,base,status='FAIL'):
        source=base/'failed';source.mkdir();receipt=source/'results/material/receipt.json';receipt.parent.mkdir(parents=True)
        inputfile=base/'input';inputfile.write_text('immutable source')
        m=dict(cwd=str(source),command=['fixture'],counts=[65,67,63],full='full',compact='compact',trials='trials',previous='previous',oldc='oldc',reference='reference',files=[identity(inputfile)],guard_seconds=240,guard_source_sha256='a'*64)
        for p in (source/'run-manifest.json',base/'failed-manifest.json'):p.write_text(json.dumps(m))
        receipt.write_text(json.dumps(dict(status=status,error='TimeoutError: Native continuous deadline',exit=-15,command=m['command'],cwd=m['cwd'],guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=240,wall_s=646.7)))
        (source/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='failed')))
        for name in owner.OUTPUTS:(source/name).write_bytes(b'preserved native output')
        full=dict(cwd='full',counts=m['counts'],compact='compact',trials='trials')
        with patch.object(owner,'accepted',return_value=(full,dict(complete_A_and_P=True),{})):
            out=owner.stage(base/'failed-manifest.json','action-manifest','action-result',base/'diagnosis')
        return source,inputfile,Path(out['cwd'])

    def test_failed_source_is_only_read_and_never_adopted(self):
        with tempfile.TemporaryDirectory() as directory:
            source,_,root=self.fixture(Path(directory).resolve());before={str(p):p.read_bytes() for p in source.rglob('*') if p.is_file()}
            result=dict(inverse_adopted=False,full_space_norm_measured=False,outward_certified=False,physical_response_verified=False,sampled_contraction_gate_pass=False)
            with contextlib.chdir(root),patch.object(owner,'check',return_value=result):out=owner.run(root)
            self.assertFalse(out['original_native_run_accepted']);self.assertTrue(out['diagnosis_only'])
            self.assertFalse(out['terminal_guard_pass']);self.assertEqual(out['outputs'],{})
            self.assertEqual(before,{str(p):p.read_bytes() for p in source.rglob('*') if p.is_file()})

    def test_stale_source_owner_output_and_terminal_boundary(self):
        for fault in ('native','receipt','cwd','stale','final-pin','pass-receipt'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                base=Path(directory).resolve()
                if fault=='pass-receipt':
                    with self.assertRaises(ValueError):self.fixture(base,status='PASS')
                    self.assertFalse((base/'diagnosis').exists());continue
                source,inputfile,root=self.fixture(base)
                if fault=='cwd':
                    with self.assertRaises(ValueError):owner.run(root)
                    continue
                if fault=='native':(source/'enriched-c.bin').write_text('changed')
                if fault=='receipt':(source/'results/material/receipt.json').write_text('changed')
                if fault=='stale':(root/'failed-inverse-readback.json').write_text('stale')
                def readback(*args):
                    if fault=='final-pin':inputfile.write_text('changed after check')
                    return dict(inverse_adopted=False)
                with contextlib.chdir(root),patch.object(owner,'check',side_effect=readback),self.assertRaises(ValueError):owner.run(root)
