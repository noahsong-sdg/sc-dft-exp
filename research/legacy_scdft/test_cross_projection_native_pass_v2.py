import array
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import test_cross_projection_native_pass as previous
from compact_defect_state import compact as pack

R=Path(__file__).resolve().parent


class NativeCrossWeightsTest(previous.NativeCrossPassTest):
    def fixture(self, base):
        result=super().fixture(base)
        shutil.copy2(base/'cross.x',base/'baseline.x')
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all',
                        '-ffree-line-length-none','stubs.f90',
                        *(str(R/x) for x in ('reduced_nonlinear_core.f90','compact_defect_io.f90',
                                             'cross_projection_summary.f90','cross_projection_native_pass_v2.f90')),
                        'main.f90','-llapack','-lblas','-o','cross.x'],cwd=base,check=True,capture_output=True)
        return result

    def run_pass(self, base, compact, result, cp, name, stopat, edit=None, mode=''):
        def version(lines,root):
            lines[0]='ordered-cross-projection-pass-v2'
            if edit:edit(lines,root)
        return super().run_pass(base,compact,result,cp,name,stopat,version,mode)

    def test_native_weights_and_all_contractions_preserve_baseline_bits(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);compact,result,c,vectors,cp=self.fixture(base)
            root,done=self.run_pass(base,compact,result,cp,'new',64)
            self.assertEqual(done.returncode,0,done.stderr)
            state=[pack(row,[65,67,67],False) for row in vectors]
            expected=array.array('d',(k/2*(1.25/2 if x==0 else math.tanh(1.25*abs(x)/2)/abs(x)) for x,k in zip(state[1],state[2])))
            self.assertEqual((root/'cross-weights.bin').read_bytes(),expected.tobytes())
            old=base/'old';old.mkdir()
            for name in ('seed-control.in','cross-projection-control.in'):
                text=(root/name).read_text().replace('ordered-cross-projection-pass-v2','ordered-cross-projection-pass-v1')
                (old/name).write_text(text)
            baseline=subprocess.run([str(base/'baseline.x')],cwd=old,capture_output=True)
            self.assertEqual(baseline.returncode,0,baseline.stderr)
            for name in ('cross-h.bin','cross-g.bin','cross-amax.bin','cross-kernel-1.bin','cross-kernel-2.bin'):
                self.assertEqual((root/name).read_bytes(),(old/name).read_bytes())
            self.assertEqual((root/'cross-summary.bin').read_bytes()[:32],(old/'cross-summary.bin').read_bytes()[:32])
            self.assertIn('checkpoint-v2',(root/'cross-checkpoint.meta').read_text())

    def test_stale_weight_file_and_v1_protocol_rejected_before_checkpoint(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);compact,result,_,_,cp=self.fixture(base)
            for name,edit in [('stale',lambda lines,root:(root/'cross-weights.bin').write_bytes(b'old')),
                              ('protocol',lambda lines,root:lines.__setitem__(0,'ordered-cross-projection-pass-v1'))]:
                root,done=self.run_pass(base,compact,result,cp,name,64,edit)
                self.assertNotEqual(done.returncode,0)
                self.assertFalse((root/'cross-checkpoint.meta').exists())
            self.assertEqual((base/'stale/cross-weights.bin').read_bytes(),b'old')

    def test_versioned_make_selects_new_driver(self):
        old=(R/'temperature_cross_projection_native.mk').read_text()
        new=(R/'temperature_cross_projection_native_v2.mk').read_text()
        self.assertEqual(new,old.replace('cross_projection_native_pass.f90','cross_projection_native_pass_v2.f90'))
