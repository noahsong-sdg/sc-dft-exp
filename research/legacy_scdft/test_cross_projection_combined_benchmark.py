"""Exact unequal-side signed projection, short final tile and corrupted outputs."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from block_factor_readback import vector
from cross_projection_combined_readback import check

R = Path(__file__).resolve().parent


class CombinedProjectionBenchmarkTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name); cls.exe = cls.base/'projection.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
            '-J', str(cls.base), str(R/'cross_projection_blocked.f90'), str(R/'cross_projection_combined.f90'),
            str(R/'cross_projection_combined_benchmark.f90'), '-llapack', '-lblas', '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def test_exact_signed_projection_both_orientations_short_tile_and_corruption(self):
        for left,right,stopat in ((33,37,33),(34,38,34),(35,39,35),(67,39,35)):
            root = self.base/f'exact-{left}'; root.mkdir(); rank = 3; n = left+right
            c = [[F((7*i+3*k)%17-8, 64) for i in range(n)] for k in range(rank)]
            u = [[F((5*i+7*k)%19-9,32) for i in range(n)] for k in range(rank)]
            d = [F(i%4, 4) for i in range(n)]; dk = [F(1 if i%3 else -1, 2) for i in range(n)]
            z = [F((1 << (i%3))-1) for i in range(n)]
            kernels = [root/f'kernel-{i}' for i in (1,2)]
            def kernel(i,j,plane):return F(((13*i+7*j)%23-11) if plane==0 else ((17*i+5*j)%29-14),32)
            for p, first, last in zip(kernels,(0,32),(32,stopat)):
                with p.open('wb') as stream:array.array('d',(float(kernel(i,j,plane)) for plane in (0,1) for j in range(first,last) for i in range(right))).tofile(stream)
            cp, state, up = root/'c', root/'state', root/'u'
            with up.open('wb') as stream:array.array('d',(float(u[k][i]) for k in range(rank) for i in range(n))).tofile(stream)
            with cp.open('wb') as stream:array.array('d',(float(c[k][i]) for i in range(n) for k in range(rank))).tofile(stream)
            with state.open('wb') as stream:array.array('d',map(float,[F(0)]*(2*n)+dk+z+d)).tofile(stream)
            control='saved-cross-projection-combined-v1\n'+'\n'.join(map(str,(cp,state,up,*kernels)))+f'\n{left} {right} 3 {stopat} 2\n4\n'
            (root/'combined-projection-control.in').write_text(control)
            run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            report=check(root,cp,up,state,kernels,[left,right],rank,stopat,4,2,True)
            self.assertEqual(report['projections']['h']['independent_coefficients'],rank*(stopat+right))
            self.assertEqual(report['projections']['g']['independent_coefficients'],rank*(stopat+right))
            self.assertEqual(report['weighted_square_controls'],4);self.assertFalse(report['complete_H'])
            for label,factor in (('h',[[c[k][i]*d[i] for i in range(n)] for k in range(rank)]),('g',u)):
                expected=[]
                for j in range(n):
                    for k in range(rank):
                        if j<stopat:
                            value=sum(factor[k][left+i]*(-kernel(i,j,1)*dk[j]/(1+z[left+i])) for i in range(right))
                        elif j<left:
                            value=F(0)
                        else:
                            value=sum(factor[k][i]*(-kernel(j-left,i,0)*dk[j]/(1+z[i])) for i in range(stopat))
                        expected.append(float(value))
                for variant in ('separate','combined'):
                    self.assertEqual(vector(root/f'{variant}-{label}.bin',rank*n).tolist(),expected)
            raw=[sum((-kernel(i,j,0)*dk[left+i]/(1+z[j])*d[left+i])**2 for j in range(stopat) for i in range(right)),
                 sum((-kernel(i,j,1)*dk[j]/(1+z[left+i])*d[j])**2 for j in range(stopat) for i in range(right))]
            for variant in ('separate','combined'):
                self.assertEqual(vector(root/f'{variant}-raw.bin',2).tolist(),list(map(float,raw)))
            for name in ('combined-h.bin','combined-g.bin','combined-raw.bin'):
                target=root/name;before=target.read_bytes()
                with target.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
                with self.assertRaisesRegex(ValueError,'mismatch'):check(root,cp,up,state,kernels,[left,right],rank,stopat,4,2)
                target.write_bytes(before)
            # Agreement between variants alone must not accept matching corruption.
            for label in ('h','g'):
                paths=[root/f'{variant}-{label}.bin' for variant in ('separate','combined')]
                originals=[path.read_bytes() for path in paths]
                for path in paths:
                    with path.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
                with self.assertRaisesRegex(ValueError,'Independent oriented'):check(root,cp,up,state,kernels,[left,right],rank,stopat,4,2)
                for path,payload in zip(paths,originals):path.write_bytes(payload)
            timing=root/'combined-timing.txt';before=timing.read_text();timing.write_text(before.replace('combined-v1','old-v0'))
            with self.assertRaisesRegex(ValueError,'timing'):check(root,cp,up,state,kernels,[left,right],rank,stopat,4,2)
            timing.write_text(before)
    def test_stale_control_and_wrong_coverage_rejected_before_payload(self):
        for name,control in (('protocol','old-protocol\n'),('coverage','saved-cross-projection-combined-v1\na\nb\nc\nd\ne\n35 39 3 65 2\n4\n')):
            root=self.base/name;root.mkdir();(root/'combined-projection-control.in').write_text(control)
            run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(run.returncode,0);self.assertFalse((root/'separate-h.bin').exists())



if __name__ == "__main__": unittest.main()
