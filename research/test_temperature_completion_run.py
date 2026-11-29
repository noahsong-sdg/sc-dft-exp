import contextlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch
import test_temperature_residual_v2_run as fixture
import temperature_completion_run as owner


class CompletionOwnerTests(unittest.TestCase):
    save=fixture.ResidualOwnerTests.save

    def setUp(self):
        fixture.ResidualOwnerTests.setUp(self)
        for name in ('direct','head','tail'):shutil.rmtree(self.root/name)
        self.old=self.base/'interrupted';self.old.mkdir();(self.old/'nonlinear-weights.bin').write_bytes(b'weights')
        self.fm=dict(cwd=str(self.old));self.prefix=self.old/'full/checkpoint-016384'
        self.m.update(command=[sys.executable,str(Path(owner.__file__).resolve())],phase='completion',temperature_kelvin=2,
                      prefix_rows=16384,prefix_checkpoint=str(self.prefix),interrupted_manifest='stopmanifest',stop_result='stopresult')
        self.m['build_command']=['/usr/bin/make','-f',str(owner.R/'temperature_completion.mk'),
                                'RESEARCH='+str(owner.R),'QE_ROOT=/qe','temperature-completion.x']
        (self.root/'temperature-completion-control.in').write_text(
            f'temperature-2K-prefix-completion-v1\n{self.geometry}\n{self.z}\n{self.candidate}\n'+
            'a'*64+'\n'+self.m['context_sha256']+f'\ncompletion\n{self.prefix}\n16384\n')
        for done in (*range(24576,66868,8192),66867):
            (self.root/'full'/f'checkpoint-{done:06d}').mkdir(parents=True)
        self.save()

    def invoke(self,execute=None,readback=None):
        with contextlib.chdir(self.root),patch.object(owner,'check_pins',return_value={}),patch.object(owner,'require'), \
             patch.object(owner,'interruption',return_value=(self.fm,{})), \
             patch.object(owner,'accepted',side_effect=[(self.cm,self.cr,{}),(self.zm,self.zr,{})]), \
             patch.object(owner,'readback',side_effect=readback or (lambda *a:dict(full_native_action_computed=True,
                                                                                full_native_residual_verified=False))), \
             patch.object(owner.subprocess,'run',side_effect=execute or AssertionError('must not execute')):
            return owner.run(self.root)

    def execute(self,command,**kwargs):
        if command==self.m['build_command']:
            objects=(owner.OBJECTS-{'temperature_residual_driver_v2'})|{'temperature_completion_driver','temperature_completion_controls'}
            for name in objects:(self.root/(name+'.o')).touch()
            (self.root/'temperature-completion.x').touch()
        else:
            self.assertEqual(command,[str(self.root/'temperature-completion.x'),'-in',str(self.root/'native.in')])
            for name in ('nonlinear-weights.bin','completion-controls.bin','completion-controls.meta'):
                (self.root/name).write_bytes(b'weights')
        return subprocess.CompletedProcess(command,0,stdout='fixture',stderr='')

    def test_completion_withholds_terminal_and_candidate_acceptance(self):
        result=self.invoke(self.execute)
        self.assertEqual(result['fresh_custom_compile_count'],17)
        self.assertFalse(result['terminal_guard_pass']);self.assertFalse(result['full_native_residual_verified'])

    def test_missing_closure_bad_material_control_or_layout_stops_before_build(self):
        self.zr['temperature_kelvin']=8.05
        with self.assertRaisesRegex(ValueError,'Different completion material'):self.invoke()
        self.zr['temperature_kelvin']=2
        p=self.root/'full/checkpoint-024576/stale.bin';p.touch()
        with self.assertRaisesRegex(ValueError,'checkpoint layout'):self.invoke()
        p.unlink();(self.root/'temperature-completion-control.in').write_text('old')
        with self.assertRaisesRegex(ValueError,'Different completion inputs'):self.invoke()

    def test_changed_context_or_imported_weights_rejected(self):
        p=self.candidate/'temperature-candidate.bin';original=p.read_bytes();p.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'Different completion context'):self.invoke()
        p.write_bytes(original);(self.old/'nonlinear-weights.bin').write_bytes(b'different')
        with self.assertRaisesRegex(ValueError,'different nonlinear weights'):self.invoke(self.execute)
        self.assertFalse((self.root/'temperature-completion-readback.json').exists())

    def test_failed_build_or_changed_manifest_withholds_readback(self):
        with self.assertRaises(subprocess.CalledProcessError):
            self.invoke(lambda *a,**k:subprocess.CompletedProcess([],2,stdout='fail',stderr=''))
        def changed(*args):
            self.m['changed']=True;self.save();return {}
        with self.assertRaisesRegex(ValueError,'Changed completion manifest'):self.invoke(self.execute,changed)
        self.assertFalse((self.root/'temperature-completion-readback.json').exists())


if __name__=='__main__':unittest.main()
