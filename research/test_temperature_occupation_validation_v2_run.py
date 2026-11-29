"""Owner rejects stale lineage and reused roots before any native execution."""
import contextlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import temperature_occupation_validation_v2_run as owner


class ResidualOwnerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve();self.root=self.base/'run';self.root.mkdir()
        self.geometry=self.base/'geometry';self.z=self.base/'z';self.candidate=self.base/'candidate'
        for folder,names in ((self.geometry,('native-init.meta','native-init.bin')),
                             (self.z,('full-z.meta','full-z.bin','native.in')),
                             (self.candidate,('temperature-candidate.meta','temperature-candidate.bin'))):
            folder.mkdir()
            for name in names:(folder/name).write_bytes(b'fixture')
        def save(name,value):
            path=self.base/name;path.write_text(json.dumps(value));return str(path)
        self.oracle='oracle-manifest'
        pilot=save('pilot.json',dict(oracle_manifest=self.oracle,geometry_root=str(self.geometry)))
        image=save('image.json',dict(pilot_manifest=pilot));mode=save('mode.json',dict(image_manifest=image))
        completed=save('completed.json',dict(cwd=str(self.z)))
        self.cm=dict(cwd=str(self.candidate),qe_root='/qe',context_sha256='a'*64,mode_manifest=mode)
        self.cr=dict(temperature_kelvin=2,reduced_candidate_verified=True,dimensions=[66867,67940,67940,100,58,2])
        action=save('action.json',dict(oracle_manifest=self.oracle))
        self.prep=dict(action_manifest=action,geometry_root=str(self.geometry),context_sha256='a'*64)
        self.cm.update(preparation_manifest='prep-manifest',preparation_result='prep-result')
        self.zm=dict(geometry_root=str(self.geometry),completed_manifest=completed,context_sha256='b'*64)
        self.zr=dict(temperature_kelvin=2,six_uncached_full_sums_bitwise_equal=True)
        record=owner.context_record(self.geometry,self.z,self.candidate,'a'*64,'b'*64)
        (self.root/'residual-context.json').write_text(json.dumps(record))
        context=owner.digest(self.root/'residual-context.json')
        self.m=dict(cwd=str(self.root),command=[sys.executable,str(Path(owner.__file__).resolve())],
                    candidate_manifest='candidate-manifest',candidate_result='candidate-result',
                    oracle_manifest=self.oracle,oracle_result='oracle-result',qe_root='/qe',
                    context_sha256=context,phase='full')
        self.m['build_command']=['/usr/bin/make','-f',str(owner.R/'temperature_residual_v2.mk'),
                                 'RESEARCH='+str(owner.R),'QE_ROOT=/qe','temperature-residual.x']
        self.save()
        (self.root/'temperature-residual-control.in').write_text(
            f'temperature-2K-full-residual-v1\n{self.geometry}\n{self.z}\n{self.candidate}\n'+
            'a'*64+'\n'+context+'\nfull\n')
        (self.root/'native.in').write_bytes((self.z/'native.in').read_bytes())
        for last in (*range(8192,66868,8192),66867):
            (self.root/'full'/f'checkpoint-{last:06d}').mkdir(parents=True)
        self.qualroot=self.base/'qualification'
        prefix=self.qualroot/'direct/checkpoint-000128';prefix.mkdir(parents=True)
        (prefix/'linear-image-checkpoint.bin').write_bytes(b'x'*1024)
        self.qm=dict(cwd=str(self.qualroot))

    def save(self):(self.root/'run-manifest.json').write_text(json.dumps(self.m))

    def invoke(self,execute=None,readback=None,closures=None):
        parents=[(self.cm,self.cr,{}),(self.zm,self.zr,{})] if closures is None else closures
        with contextlib.chdir(self.root),patch.object(owner,'check_pins',return_value={}),patch.object(owner,'require'), \
             patch.object(owner,'accepted',side_effect=parents),patch.object(owner,'preparation',return_value=(self.prep,{},{})),patch.object(owner,'nonrejection',return_value=(self.qm,{'candidate_rejected':False})),patch.object(owner,'readback',side_effect=readback or (lambda *a:dict(
                 phase='full',full_native_residual_verified=False,direct_split_bitwise_equal=True))), \
             patch.object(owner.subprocess,'run',side_effect=execute or AssertionError('must not execute')):
            return owner.run(self.root)

    def execute(self,command,**kwargs):
        if command==self.m['build_command']:
            for name in owner.OBJECTS:(self.root/(name+'.o')).touch()
            (self.root/'temperature-residual.x').touch()
        else:
            self.assertEqual(command,[str(self.root/'temperature-residual.x'),'-in',str(self.root/'native.in')])
            (self.root/'nonlinear-weights.bin').touch()
            (self.root/'full/checkpoint-066867/linear-image-checkpoint.bin').write_bytes(b'x'*1024)
        return subprocess.CompletedProcess(command,0,stdout='fixture',stderr='')

    def test_full_validation_does_not_promote_sampled_nonrejection(self):
        result=self.invoke(self.execute)
        self.assertEqual(result['fresh_custom_compile_count'],16)
        self.assertFalse(result['terminal_guard_pass']);self.assertFalse(result['full_native_residual_verified'])

    def test_full_readback_decides_acceptance_independently(self):
        result=self.invoke(self.execute,lambda *a:dict(phase='full',full_native_residual_verified=True))
        self.assertTrue(result['full_native_residual_verified'])
        self.assertFalse(result['validation_nonrejection']['candidate_rejected'])
        self.assertFalse(result['terminal_guard_pass'])

    def test_unaccepted_temperature_or_candidate_and_oracle_reject(self):
        for parent,key in ((self.cr,'reduced_candidate_verified'),(self.zr,'six_uncached_full_sums_bitwise_equal')):
            parent[key]=False
            with self.assertRaisesRegex(ValueError,'Unaccepted2K'):self.invoke()
            parent[key]=True
        self.zr['temperature_kelvin']=8.05
        with self.assertRaisesRegex(ValueError,'Unaccepted2K'):self.invoke()

    def test_conflicting_closures_and_different_context_reject(self):
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            self.invoke(closures=[(self.cm,self.cr,{'x':1}),(self.zm,self.zr,{'x':2})])
        (self.candidate/'temperature-candidate.bin').write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'Different residual context'):self.invoke()

    def test_reused_object_or_case_and_changed_control_reject(self):
        path=self.root/'stale.o';path.touch()
        with self.assertRaisesRegex(ValueError,'Fresh residual root'):self.invoke()
        path.unlink();path=self.root/'full/checkpoint-008192/stale.bin';path.touch()
        with self.assertRaisesRegex(ValueError,'Fresh residual case'):self.invoke()
        path.unlink();(self.root/'temperature-residual-control.in').write_text('old')
        with self.assertRaisesRegex(ValueError,'Different residual input'):self.invoke()

    def test_failed_build_and_changed_terminal_manifest_withhold_readback(self):
        with self.assertRaises(subprocess.CalledProcessError):
            self.invoke(lambda *a,**k:subprocess.CompletedProcess([],2,stdout='fail',stderr=''))
        self.assertFalse((self.root/'temperature-residual-readback.json').exists())
        def changed(*args):
            self.m['changed']=True;self.save();return {}
        with self.assertRaisesRegex(ValueError,'Changed residual manifest'):self.invoke(self.execute,changed)
        self.assertFalse((self.root/'temperature-residual-readback.json').exists())

    def test_action_rejects_qualification_phase(self):
        self.m['phase']='qualification';self.save()
        with self.assertRaisesRegex(ValueError,'requires one full action'):self.invoke()

    def test_changed_qualification_prefix_withholds_readback(self):
        (self.qualroot/'direct/checkpoint-000128/linear-image-checkpoint.bin').write_bytes(b'y'*1024)
        with self.assertRaisesRegex(ValueError,'qualification LEFT rows'):self.invoke(self.execute)
        self.assertFalse((self.root/'temperature-residual-readback.json').exists())

    def test_wrong_preparation_geometry_context_and_rank_reject(self):
        for key in ('geometry_root','context_sha256'):
            old=self.prep[key];self.prep[key]='changed'
            with self.assertRaisesRegex(ValueError,'microscopic lineage'):self.invoke()
            self.prep[key]=old
        self.cr['dimensions'][4]=57
        with self.assertRaisesRegex(ValueError,'microscopic lineage'):self.invoke()


if __name__=='__main__':unittest.main()
