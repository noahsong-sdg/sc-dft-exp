"""Exact unequal-side signed projection, short final tile and corrupted outputs."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from block_factor_readback import vector
from cross_projection_readback import check

R = Path(__file__).resolve().parent


class CrossProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name); cls.exe = cls.base/'projection.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
            '-J', str(cls.base), str(R/'streamed_defect_core.f90'), str(R/'cross_projection_core.f90'),
            str(R/'cross_projection_benchmark.f90'), '-llapack', '-lblas', '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def test_exact_signed_projection_both_orientations_short_tile_and_corruption(self):
        root = self.base/'exact'; root.mkdir(); left, right, rank = 35, 39, 3; n = left+right
        c = [[F((7*i+3*k)%17-8, 64) for i in range(n)] for k in range(rank)]
        d = [F(i%4, 4) for i in range(n)]; dk = [F(1 if i%3 else -1, 2) for i in range(n)]
        z = [F((1 << (i%3))-1) for i in range(n)]
        kernels = [root/f'kernel-{i}' for i in (1,2)]
        def kernel(i,j,plane):return F(((13*i+7*j)%23-11) if plane==0 else ((17*i+5*j)%29-14),32)
        for p, first, last in zip(kernels,(0,32),(32,left)):
            with p.open('wb') as stream:array.array('d',(float(kernel(i,j,plane)) for plane in (0,1) for j in range(first,last) for i in range(right))).tofile(stream)
        cp, state = root/'c', root/'state'
        with cp.open('wb') as stream:array.array('d',(float(c[k][i]) for i in range(n) for k in range(rank))).tofile(stream)
        with state.open('wb') as stream:array.array('d',map(float,[F(0)]*(2*n)+dk+z+d)).tofile(stream)
        control='saved-cross-projection-layout-v1\n'+'\n'.join(map(str,(cp,state,*kernels)))+'\n35 39 3 35 2\n4\n'
        (root/'cross-projection-control.in').write_text(control)
        run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
        self.assertEqual(run.returncode,0,run.stderr)
        report=check(root,cp,state,kernels,[left,right],rank,left,4,2,True)
        self.assertEqual(report['independent_coefficients'],rank*n);self.assertFalse(report['complete_H'])
        expected=[]
        for j in range(n):
            for k in range(rank):
                if j<left:
                    value=sum(c[k][left+i]*d[left+i]*(-kernel(i,j,1)*dk[j]/(1+z[left+i])) for i in range(right))
                else:
                    value=sum(c[k][i]*d[i]*(-kernel(j-left,i,0)*dk[j]/(1+z[i])) for i in range(left))
                expected.append(float(value))
        for name in ('reference-projection.bin','transposed-projection.bin'):
            self.assertEqual(vector(root/name,rank*n).tolist(),expected)
        target=root/'transposed-projection.bin'
        with target.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
        with self.assertRaisesRegex(ValueError,'projection mismatch'):check(root,cp,state,kernels,[left,right],rank,left,4,2)

    def test_stale_control_and_wrong_coverage_rejected_before_payload(self):
        for name,control in (('protocol','old-protocol\n'),('coverage','saved-cross-projection-layout-v1\na\nb\nc\nd\n35 39 3 65 2\n4\n')):
            root=self.base/name;root.mkdir();(root/'cross-projection-control.in').write_text(control)
            run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(run.returncode,0);self.assertFalse((root/'reference-projection.bin').exists())
