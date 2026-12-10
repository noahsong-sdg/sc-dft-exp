import contextlib
import io
import json
import shutil
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import iterated_inverse_run as owner
from inverse_material_run import identity


class IteratedInverseRunTest(unittest.TestCase):
    def test_owner_stale_control_console_and_changed_pin(self):
        for fault in ('none','owner','stale','control','console','pin'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                root=Path(directory).resolve();sdk=root/'sdk';sdk.write_text('fixture SDK')
                m=dict(cwd=str(root),command=[sys.executable,str(Path(owner.__file__).resolve())],counts=[65,67,2],compiler=sys.executable,sdk=str(sdk),**{k:'fixture' for k in ('compact','trials','full','previous','oldc')})
                refroot=root/'reference';refroot.mkdir();m['reference']=str(refroot);reference=refroot/'enriched-norms.bin';reference.write_text('fixture reference')
                control=root/'enriched-inverse-control.in';control.write_text('iterated-inverse-rows-v1\n'+'fixture\n'*5+'65 67 2\n')
                m['files']=[identity(p) for p in (control,sdk,reference,Path(sys.executable),owner.RESEARCH/'iterated_inverse_rows.f90',owner.RESEARCH/'iterated_inverse_readback.py')]
                (root/'run-manifest.json').write_text(json.dumps(m))
                if fault=='owner':
                    with self.assertRaises(ValueError):owner.run(root)
                    continue
                if fault=='stale':(root/'inverse.x').write_text('old')
                if fault=='control':control.write_text('stale')
                def native(*args,**kwargs):
                    for name in owner.OUTPUTS:
                        if name!='inverse-build-command.json':(root/name).write_text('fixture')
                    if fault=='pin':sdk.write_text('changed')
                    return SimpleNamespace(stdout='bad' if fault=='console' else 'ENRICHED_INVERSE_ROWS_COMPLETE; DIAGNOSTIC ONLY, no adopted inverse\n',stderr='')
                with contextlib.chdir(root),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'check',return_value=dict(inverse_adopted=False)),contextlib.redirect_stdout(io.StringIO()):
                    if fault=='none':self.assertFalse(owner.run(root)['terminal_guard_pass'])
                    else:
                        with self.assertRaises(ValueError):owner.run(root)
                        self.assertFalse((root/'inverse-readback.json').exists())

    def test_stage_binds_context_reference_and_rank_before_outputs(self):
        for fault in ('none','lineage','context','reference','rank'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                base=Path(directory).resolve();research=base/'research';research.mkdir()
                for name in ('iterated_inverse_rows.f90','iterated_inverse_readback.py','macos_native_guard_v2.py'):
                    shutil.copy2(owner.RESEARCH/name,research/name)
                compact=base/'compact';compact.mkdir();reference=base/'reference';reference.mkdir()
                for name in ('compact-c.bin','compact-p.bin'):(compact/name).write_bytes(b'fixture input')
                ref=reference/'enriched-norms.bin';ref.write_bytes(b'accepted reference')
                inv=base/'inverse-manifest';inv.write_text(json.dumps(dict(cwd=str(reference),counts=[65,67,59 if fault=='lineage' else 60])))
                counts=[65,67,64 if fault=='rank' else 63]
                context=research/'iterated_native_context001_manifest.json';context.write_text(json.dumps(dict(cwd=str(compact),counts=[65,67,62] if fault=='context' else counts,inverse_manifest=str(inv))))
                full=dict(cwd=str(base/'full'),compact=str(compact),trials=str(compact),counts=counts,stop=65)
                pins={str(p):identity(p) for p in (context,inv,ref,compact/'compact-c.bin',compact/'compact-p.bin')}
                if fault=='reference':ref.write_bytes(b'changed after receipt')
                recorded=dict(complete_A_and_P=True)
                sdk=base/'fixture-Accelerate.tbd';sdk.write_bytes(b'fixture SDK identity')
                macsdk='/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk/System/Library/Frameworks/Accelerate.framework/Accelerate.tbd'
                def fixture_identity(path):
                    return dict(identity(sdk),path=str(path)) if str(path)==macsdk else identity(path)
                with patch.object(owner,'identity',side_effect=fixture_identity),patch.object(owner,'RESEARCH',research),patch.object(owner,'accepted',return_value=(full,recorded,pins)),patch.object(owner,'controls',return_value=recorded):
                    if fault=='none':
                        m=owner.stage(base/'full-manifest',base/'full-result',base/'new')
                        self.assertEqual(m['reference'],str(reference));self.assertEqual(m['counts'],[65,67,63])
                    else:
                        with self.assertRaises(ValueError):owner.stage(base/'full-manifest',base/'full-result',base/'new')
                        self.assertFalse((base/'new').exists())
