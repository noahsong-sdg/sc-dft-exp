import contextlib
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import temperature_mode_run as owner


class FreshModeOwnerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve();self.context='a'*64
        self.m=dict(cwd=str(self.root),command=[sys.executable,str(Path(owner.__file__).resolve())],
                    image_manifest='image-manifest',image_result='image-result',context_sha256=self.context)
        self.im=dict(phase='segment',context_sha256=self.context,pilot_manifest=str(self.root/'pilot.json'),cwd='/images')
        self.ir=dict(temperature_kelvin=2,cases=[dict(completed=66867,full_images_complete=True,unnormalized=True)])
        (self.root/'pilot.json').write_text(json.dumps(dict(oracle_manifest=str(self.root/'oracle.json'),geometry_root='/geometry',cwd='/pilot')))
        (self.root/'oracle.json').write_text(json.dumps(dict(completed_manifest=str(self.root/'Z.json'),qe_root='/qe')))
        (self.root/'Z.json').write_text(json.dumps(dict(cwd=str(self.root/'Z'))))
        (self.root/'Z').mkdir();(self.root/'Z/native.in').write_text('registered input\n')
        (self.root/'native.in').write_text('registered input\n')
        (self.root/'temperature-mode-control.in').write_text(
            f'temperature-2K-complete-image-Ritz-v1\n/geometry\n{self.root}/Z\n/pilot/trials\n/images/segment\n{self.context}\n')
        self.m['build_command']=['/usr/bin/make','-f',str(owner.R/'temperature_mode.mk'),
                                 'RESEARCH='+str(owner.R),'QE_ROOT=/qe','temperature-mode.x']
        self.save_manifest()

    def save_manifest(self):
        (self.root/'run-manifest.json').write_text(json.dumps(self.m))

    def invoke(self,**overrides):
        mocks=dict(check_pins=patch.object(owner,'check_pins',return_value={}),
                   accepted=patch.object(owner,'accepted',return_value=(self.im,self.ir,{})),
                   require=patch.object(owner,'require'),
                   execute=patch.object(owner.subprocess,'run'))
        with contextlib.ExitStack() as stack:
            active={name:stack.enter_context(mock) for name,mock in mocks.items()}
            for name,value in overrides.items():setattr(active[name], 'side_effect',value)
            with contextlib.chdir(self.root):
                return owner.run(self.root)

    def test_partial_old_temperature_or_normalized_source_stops_before_build(self):
        baseline=copy.deepcopy(self.ir)
        for change in (dict(completed=65536),dict(full_images_complete=False),dict(unnormalized=False)):
            self.ir=copy.deepcopy(baseline);self.ir['cases'][0].update(change)
            with self.assertRaisesRegex(ValueError,'Unaccepted complete2K'):self.invoke(execute=AssertionError('must not build'))
        self.ir=copy.deepcopy(baseline);self.ir['temperature_kelvin']=8.05
        with self.assertRaisesRegex(ValueError,'Unaccepted complete2K'):self.invoke(execute=AssertionError('must not build'))

    def test_changed_context_or_missing_parent_closure_stops_before_build(self):
        self.im['context_sha256']='b'*64
        with self.assertRaisesRegex(ValueError,'Unaccepted complete2K'):self.invoke(execute=AssertionError('must not build'))
        self.im['context_sha256']=self.context
        with patch.object(owner,'accepted',return_value=(self.im,self.ir,{'missing-pin':'required'})):
            with contextlib.chdir(self.root),patch.object(owner,'check_pins',return_value={}):
                with self.assertRaisesRegex(ValueError,'Unaccepted complete2K'):owner.run(self.root)

    def test_reused_root_wrong_owner_and_input_are_rejected(self):
        (self.root/'old.o').touch()
        with self.assertRaisesRegex(ValueError,'Fresh mode root'):self.invoke()
        (self.root/'old.o').unlink();self.m['command']=['different-owner'];self.save_manifest()
        with self.assertRaisesRegex(ValueError,'Different fresh mode owner'):self.invoke()
        self.m['command']=[sys.executable,str(Path(owner.__file__).resolve())];self.save_manifest()
        (self.root/'native.in').write_text('stale input')
        with self.assertRaisesRegex(ValueError,'Different fresh mode input'):self.invoke(execute=AssertionError('must not build'))

    def test_failed_build_cannot_write_an_accepted_readback(self):
        failed=subprocess.CompletedProcess([],2,stdout='build failed',stderr='fixture')
        with self.assertRaises(subprocess.CalledProcessError):
            self.invoke(execute=lambda *a,**k:failed)
        self.assertFalse((self.root/'temperature-mode-readback.json').exists())

    def test_successful_owner_withholds_terminal_acceptance_and_excludes_old_mode(self):
        def execute(command,**kwargs):
            if command==self.m['build_command']:
                for name in ('temperature_mode_driver','temperature_trial_q','linear_image_checkpoint','tc_subspace',
                             'native_rotation','slab_operator','cached_kel','cached_phonon','native_coefficients',
                             'streamed_coulomb','saved_coulomb','native_state_io','hash_stream','hash_pipe'):
                    (self.root/(name+'.o')).touch()
                (self.root/'temperature-mode.x').write_bytes(b'fixture executable')
            else:
                self.assertEqual(command,[str(self.root/'temperature-mode.x'),'-in',str(self.root/'native.in')])
                for name in ('basis.meta','basis.bin','ritz.meta','reduced.bin','selected.meta','next.meta','next-vectors.bin'):
                    (self.root/name).write_bytes(b'fixture output')
            return subprocess.CompletedProcess(command,0,stdout='fixture',stderr='')
        with patch.object(owner,'readback',return_value=dict(selected_index=0,gap_seed_qualified=False)):
            result=self.invoke(execute=execute)
        self.assertFalse(result['terminal_guard_pass'])
        self.assertFalse(result['old_operator_images_imported'])
        self.assertFalse(result['old_mode_certificate_imported'])
        self.assertNotIn('selected.bin',result['outputs'])
        self.assertEqual(result['fresh_custom_compile_count'],14)
        self.assertEqual(json.loads((self.root/'temperature-mode-readback.json').read_text()),result)


if __name__=='__main__':unittest.main()
