import contextlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import temperature_occupation_candidate_v2_run as owner


class TemperatureCandidateOwnerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve();self.root=self.base/'candidate';self.root.mkdir()
        self.geometry=self.base/'geometry';self.geometry.mkdir();self.oldroot=self.base/'old';self.oldroot.mkdir()
        self.context='a'*64
        for name in ('native-init.meta','native-init.bin'):(self.geometry/name).write_bytes(b'fixture')
        for name in ('reduced-gap.bin','reduced-result.txt'):(self.oldroot/name).write_bytes(b'fixture')
        self.oldmp=self.base/'old-manifest.json';self.oldrp=self.base/'old-result.json'
        self.oldm=dict(cwd=str(self.oldroot),command=['fixture-old.x'],temperature_kelvin=8.05)
        self.oldmp.write_text(json.dumps(self.oldm))
        self.oldr=dict(beta=owner.expected_beta(8.05),manifest_sha256=owner.digest(self.oldmp),inputs_unchanged=True,
                       dimensions=[66867,67940,67940,100,51],terminal_receipt=dict(status='PASS',exit=0,error=None,
                       command=self.oldm['command'],cwd=self.oldm['cwd']),
                       sha256={name:owner.digest(folder/name) for folder,names in
                               ((self.oldroot,('reduced-gap.bin','reduced-result.txt')),
                                (self.geometry,('native-init.meta','native-init.bin'))) for name in names})
        self.save_old()
        self.image=self.base/'image.json';self.pilot=self.base/'pilot.json'
        self.image.write_text(json.dumps(dict(pilot_manifest=str(self.pilot))))
        self.pilot.write_text(json.dumps(dict(geometry_root=str(self.geometry))))
        self.mm=dict(context_sha256=self.context,qe_root='/qe',image_manifest=str(self.image),cwd=str(self.base/'mode'))
        self.mr=dict(temperature_kelvin=2,fresh_Ritz_computation_verified=True,full_basis_built=True,
                     all_images_once_normalized_bitwise=True,gap_seed_qualified=False)
        self.m=dict(cwd=str(self.root),command=[sys.executable,str(Path(owner.__file__).resolve())],
                    preparation_manifest=str(self.base/'preparation.json'),preparation_result='preparation-result',context_sha256=self.context,qe_root='/qe',
                    old_gap_manifest=str(self.oldmp),old_gap_result=str(self.oldrp))
        (self.base/'preparation.json').write_text(json.dumps(dict(output_root=str(self.base/'mode'))))
        self.mm['geometry_root']=str(self.geometry)
        self.m['build_command']=['/usr/bin/make','-f',str(owner.R/'temperature_candidate_v2.mk'),
                                 'RESEARCH='+str(owner.R),'QE_ROOT=/qe','temperature-candidate.x']
        (self.root/'run-manifest.json').write_text(json.dumps(self.m))
        (self.root/'temperature-candidate-control.in').write_text(
            f'temperature-2K-nonlinear-warm-start-v1\n{self.base}/mode\n{self.geometry}\n{self.oldroot}/reduced-gap.bin\n{self.context}\n'
            f'{owner.expected_beta(2):.17g} {owner.expected_beta(8.05):.17g}\n')

    def save_old(self):self.oldrp.write_text(json.dumps(self.oldr))

    def invoke(self,execute=None):
        with contextlib.chdir(self.root),patch.object(owner,'check_pins',return_value={}),patch.object(owner,'require'), \
             patch.object(owner,'preparation',return_value=(self.mm,self.mr,{})), \
             patch.object(owner.subprocess,'run',side_effect=execute or AssertionError('must not execute')):
            return owner.run(self.root)

    def test_changed_operator_context_and_runtime_reject_before_build(self):
        for key in ('context_sha256','qe_root'):
            old=self.mm[key];self.mm[key]='different'
            with self.assertRaisesRegex(ValueError,'Unaccepted enriched'):self.invoke()
            self.mm[key]=old

    def test_stale_initial_temperature_hash_or_geometry_reject(self):
        original=json.loads(json.dumps(self.oldr))
        for change in ('beta','gap','geometry'):
            self.oldr=json.loads(json.dumps(original))
            if change=='beta':self.oldr['beta']=owner.expected_beta(2)
            else:self.oldr['sha256']['reduced-gap.bin' if change=='gap' else 'native-init.bin']='stale'
            self.save_old()
            with self.assertRaisesRegex(ValueError,'Stale old-gap'):self.invoke()

    def test_reused_root_and_changed_control_reject(self):
        (self.root/'old.o').touch()
        with self.assertRaisesRegex(ValueError,'Fresh nonlinear'):self.invoke()
        (self.root/'old.o').unlink();(self.root/'temperature-candidate-control.in').write_text('old control')
        with self.assertRaisesRegex(ValueError,'Different nonlinear candidate control'):self.invoke()

    def test_failed_build_withholds_readback(self):
        with self.assertRaises(subprocess.CalledProcessError):
            self.invoke(lambda *a,**k:subprocess.CompletedProcess([],2,stdout='fail',stderr='fixture'))
        self.assertFalse((self.root/'temperature-candidate-readback.json').exists())

    def test_accepted_operator_does_not_require_or_promote_failed_linear_seed(self):
        def execute(command,**kwargs):
            if command==self.m['build_command']:
                for name in ('reduced_nonlinear_core.o','temperature_candidate_driver_v2.o','temperature-candidate.x'):(self.root/name).touch()
            else:
                self.assertEqual(command,[str(self.root/'temperature-candidate.x')])
                for name in ('temperature-candidate.meta','temperature-candidate.bin','start-coefficients.bin'):(self.root/name).touch()
            return subprocess.CompletedProcess(command,0,stdout='fixture',stderr='')
        with patch.object(owner,'readback',return_value=dict(full_native_residual_verified=False,old_mode_certificate_imported=False)):
            result=self.invoke(execute)
        self.assertFalse(result['terminal_guard_pass']);self.assertFalse(result['full_native_residual_verified'])
        self.assertFalse(result['old_mode_certificate_imported']);self.assertEqual(result['fresh_custom_compile_count'],2)


if __name__=='__main__':unittest.main()
