import array
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import test_cross_projection_native_pass as previous
from compact_defect_state import compact as pack

R=Path(__file__).resolve().parent


class NativeJointPassTest(previous.NativeCrossPassTest):
    def fixture(self,base):
        result=super().fixture(base)
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all',
                        '-ffree-line-length-none','stubs.f90',
                        *(str(R/name) for name in ('reduced_nonlinear_core.f90','compact_defect_io.f90',
                                                   'cross_projection_joint.f90','cross_projection_native_pass_v4.f90')),
                        'main.f90','-llapack','-lblas','-o','cross.x'],cwd=base,check=True,capture_output=True)
        return result

    def run_pass(self,base,compact,result,cp,name,stopat,edit=None,mode=''):
        def version(lines,root):
            lines[0]='ordered-cross-projection-pass-v4'
            if edit:edit(lines,root)
        return super().run_pass(base,compact,result,cp,name,stopat,version,mode)

    def test_complete_joint_columns_projection_and_retained_controls(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);compact,result,c,vectors,cp=self.fixture(base)
            root,done=self.run_pass(base,compact,result,cp,'full-joint',65)
            self.assertEqual(done.returncode,0,done.stderr)
            state=[pack(row,[65,67,67],False) for row in vectors]
            d,z=state[4],state[3]
            weights=array.array('d');weights.frombytes((root/'cross-weights.bin').read_bytes())
            q=array.array('d');q.frombytes((compact/'compact-q.bin').read_bytes())
            expected=[[0.]*132 for _ in range(3)];squares=[0.]*132
            for j in range(65):
                for i in range(67):
                    a01=-((13*(i+1)+7*(j+1))%23-11)/32*weights[65+i]/(1+z[j])
                    a10=-((17*(i+1)+5*(j+1))%29-14)/32*weights[j]/(1+z[65+i])
                    squares[65+i]+=a01*a01;squares[j]+=a10*a10
                    for k in range(3):
                        expected[k][65+i]+=(q[k*132+j]*d[j])*a01
                        expected[k][j]+=(q[k*132+65+i]*d[65+i])*a10
            for name,values in [('cross-p.bin',[expected[k][j] for j in range(132) for k in range(3)]),
                                ('cross-column-square.bin',squares)]:
                actual=array.array('d');actual.frombytes((root/name).read_bytes())
                self.assertEqual(len(actual),len(values))
                for a,b in zip(actual,values):self.assertLessEqual(abs(a-b),2e-14*(1+abs(b)))
            pilot,pdone=self.run_pass(base,compact,result,cp,'pilot-joint',64)
            self.assertEqual(pdone.returncode,0,pdone.stderr)
            partial=array.array('d');partial.frombytes((pilot/'cross-p.bin').read_bytes())
            self.assertEqual(partial[64*3:65*3],array.array('d',[0.,0.,0.]))
            partial_square=array.array('d');partial_square.frombytes((pilot/'cross-column-square.bin').read_bytes())
            self.assertEqual(partial_square[64],0.)
            for name in ('cross-kernel-1.bin','cross-kernel-2.bin'):
                self.assertEqual((root/name).read_bytes(),(pilot/name).read_bytes())
            controls=array.array('d');controls.frombytes((root/'cross-right-kernels.bin').read_bytes())
            self.assertEqual(len(controls),65*3*2)
            for plane in range(2):
                for k,i in enumerate((0,33,66)):
                    for j in range(65):
                        expected_kernel=(((13*(i+1)+7*(j+1))%23-11) if plane==0 else
                                         ((17*(i+1)+5*(j+1))%29-14))/32
                        self.assertEqual(controls[plane*65*3+k*65+j],expected_kernel)
            partial_controls=array.array('d');partial_controls.frombytes((pilot/'cross-right-kernels.bin').read_bytes())
            for k in range(6):self.assertEqual(partial_controls[k*65+64],0.)
            self.assertIn('checkpoint-v4',(root/'cross-checkpoint.meta').read_text())
            self.assertIn('NATIVE_JOINT_CROSS_COMPLETE',done.stdout)

    def test_stale_joint_payload_or_old_protocol_rejected_before_checkpoint(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);compact,result,_,_,cp=self.fixture(base)
            cases=[(name,lambda lines,root,name=name:(root/name).write_bytes(b'old'))
                   for name in ('cross-p.bin','cross-column-square.bin','cross-kernel-1.bin','cross-kernel-2.bin','cross-right-kernels.bin')]
            cases.extend((('old-protocol',lambda lines,root:lines.__setitem__(0,'ordered-cross-projection-pass-v2')),
                          ('v3-protocol',lambda lines,root:lines.__setitem__(0,'ordered-cross-projection-pass-v3'))))
            for index,(name,edit) in enumerate(cases):
                root,done=self.run_pass(base,compact,result,cp,'bad'+str(index),65,edit)
                self.assertNotEqual(done.returncode,0)
                self.assertFalse((root/'cross-checkpoint.meta').exists())
                if name.endswith('.bin'):self.assertEqual((root/name).read_bytes(),b'old')

    def test_versioned_make_selects_joint_dependency_before_driver(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);qe=base/'qe';qe.mkdir()
            (qe/'make.inc').write_text('MPIF90 = /usr/bin/false\nLD = /usr/bin/false\nF90FLAGS = -O2\n')
            plan=subprocess.check_output(['make','-n','-f',str(R/'temperature_cross_projection_native_v4.mk'),
                                          'RESEARCH='+str(R),'QE_ROOT='+str(qe),
                                          'temperature-cross-projection.x'],cwd=base,text=True)
            self.assertIn('cross_projection_joint.f90',plan)
            self.assertIn('cross_projection_native_pass_v4.f90',plan)
            self.assertLess(plan.index('cross_projection_joint.f90'),plan.index('cross_projection_native_pass_v4.f90'))
            self.assertNotIn('cross_projection_summary',plan)
            self.assertNotIn('cross_projection_native_pass_v2',plan)
            self.assertNotIn('Accelerate',plan)
            self.assertIn('-ffp-contract=off',plan)


if __name__=='__main__':unittest.main()
