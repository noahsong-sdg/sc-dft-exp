import array
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import both_grid_spectrum_run as owner
from inverse_material_run import identity


class BothGridSpectrumRunTest(unittest.TestCase):
    def test_pack_preserves_values_and_rejects_changed_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);a=root/'a';b=root/'b';a.write_bytes(array.array('d',[1.,-0.,2.]).tobytes());b.write_bytes(array.array('d',[3.,4.]).tobytes())
            sources={1:(a,0,24),4:(b,0,16)};expected={1:hashlib.sha256(a.read_bytes()).hexdigest(),4:hashlib.sha256(b.read_bytes()).hexdigest()}
            owner.pack_kernels(root/'packed',[1,4],sources,[2,3],expected)
            self.assertEqual((root/'packed').read_bytes(),array.array('d',[0.,0.,1.,-0.,2.,3.,4.,0.,0.,0.]).tobytes())
            a.write_bytes(b'changed')
            with self.assertRaises(ValueError):owner.pack_kernels(root/'bad',[1,4],sources,[2,3],expected)

    def test_owner_control_indices_console_and_final_pin_boundaries(self):
        for fault in ('none','cwd','stale','control','indices','console','pin'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                root=Path(directory).resolve();sdk=root/'sdk';sdk.write_bytes(b'fixture SDK');indexfile=root/'indices';indexfile.write_text('1\n66\n')
                m=dict(cwd=str(root),command=[sys.executable,str(Path(owner.__file__).resolve())],compact='compact',cfile='cfile',kfile='kfile',indexfile=str(indexfile),indices=[1,66],counts=[65,67,5],reference='reference',reference_indices=[1],compiler=sys.executable,sdk=str(sdk))
                control=root/'both-grid-control.in';control.write_text('both-grid-spectrum-v1\n'+'\n'.join(m[k] for k in ('compact','cfile','kfile','indexfile'))+'\n65 67 5 2\n')
                m['files']=[identity(p) for p in (sdk,indexfile,control,Path(sys.executable),owner.RESEARCH/'both_grid_spectrum.f90',owner.RESEARCH/'both_grid_spectrum_readback.py')];(root/'run-manifest.json').write_text(json.dumps(m))
                if fault=='cwd':
                    with self.assertRaises(ValueError):owner.run(root)
                    continue
                if fault=='stale':(root/'row-errors.bin').write_text('stale')
                if fault=='control':control.write_text('stale')
                if fault=='indices':indexfile.write_text('1\n67\n')
                def native(*args,**kwargs):
                    for name in owner.OUTPUTS:
                        if name!='both-grid-build-command.json':(root/name).write_text('fixture')
                    if fault=='pin':sdk.write_text('changed')
                    return SimpleNamespace(stdout='bad' if fault=='console' else 'BOTH_GRID_SPECTRUM_COMPLETE; no kernels or adopted inverse\n',stderr='')
                with contextlib.chdir(root),patch.object(owner.subprocess,'run',side_effect=native),patch.object(owner,'check',return_value=dict(inverse_adopted=False)),contextlib.redirect_stdout(io.StringIO()):
                    if fault=='none':self.assertFalse(owner.run(root)['terminal_guard_pass'])
                    else:
                        with self.assertRaises(ValueError):owner.run(root)
                        self.assertFalse((root/'both-grid-readback.json').exists())

    def test_registration_inventory_and_extra_parent_conflict_fail_before_outputs(self):
        for fault in ('stale-inventory','validation-overlap','parent-conflict'):
            with self.subTest(fault=fault),tempfile.TemporaryDirectory() as directory:
                root=Path(directory).resolve();compact=root/'compact';compact.mkdir();state=compact/'compact-state.bin';state.write_bytes(b'fixture state')
                failed=root/'failed';failed.write_text(json.dumps(dict(counts=[100,103,63],compact=str(compact))))
                entry=dict(manifest=dict(path=str(root/'enrichment_action_complete001_manifest.json')),result=dict(path=str(root/'result')))
                inventory=root/'inventory';inventory.write_text(json.dumps(dict(same_state_sha256=identity(state)['sha256'],available_same_state_rows_including_original_training=[dict(global_index=i,sha256='a'*64) for i in list(range(1,77))+list(range(101,113))],passes=[entry])))
                validation=root/'validation';validation.write_text(json.dumps(dict(state=identity(state),inventory=identity(inventory),outcomes_evaluated=False,rows=[dict(global_index=1 if fault=='validation-overlap' else 99)])))
                if fault=='stale-inventory':inventory.write_text(inventory.read_text()+'\n')
                item=identity(failed);conflict=dict(item,sha256='b'*64)
                recorded=dict(diagnosis_only=True,original_native_run_accepted=False,inverse_adopted=False,indices_one_based=[1,2])
                answers=[(dict(failed_manifest=str(failed)),recorded,{str(failed):item}),(dict(),dict(),{str(failed):conflict})]
                with patch.object(owner,'accepted',side_effect=answers) as acceptance,self.assertRaises(ValueError):owner.stage('diagnosis-manifest','diagnosis-result',inventory,validation,root/'new')
                self.assertEqual(acceptance.call_count,2 if fault=='parent-conflict' else 1)
                self.assertFalse((root/'new').exists())

    def test_legacy_relative_inventory_identity_is_resolved_at_repo_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();path=root/'research/artifact.json';path.parent.mkdir();path.write_bytes(b'committed legacy artifact')
            legacy=dict(identity(path),path='research/artifact.json')
            with patch.object(owner,'RESEARCH',root/'research'):
                self.assertEqual(owner.inventory_item(legacy),identity(path))
                stale=dict(legacy,sha256='a'*64)
                self.assertNotEqual(owner.inventory_item(stale),identity(path))
