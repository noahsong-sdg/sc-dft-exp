"""File-bound driver uses emitted weights, not a thermal-weight reconstruction."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from cross_projection_joint_readback import check

R=Path(__file__).resolve().parent


class JointBenchmarkTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.base=Path(cls.temp.name);cls.exe=cls.base/'bench.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all',
                        '-ffree-line-length-none','-J',str(cls.base),
                        *(str(R/name) for name in ('cross_projection_blocked.f90','cross_projection_summary.f90',
                          'cross_projection_joint.f90','cross_projection_joint_benchmark.f90')),
                        '-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def stage(self,name,left=35,right=39,stopat=35):
        root=self.base/name;root.mkdir();n=left+right;r=3
        q=[[F((5*i+7*k)%19-9,32) for i in range(n)] for k in range(r)]
        d=[F(i%4,4) for i in range(n)];z=[F(2**(i%3)-1) for i in range(n)]
        # Deliberately different from beta/xi/dk-derived weights.
        w=[F(2*((i+1)%2)-1,16) for i in range(n)]
        def write(name,values):
            p=root/name;p.write_bytes(array.array('d',map(float,values)).tobytes());return p
        c=write('c',(F((7*i+3*k)%17-8,64) for i in range(n) for k in range(r)))
        state=write('state',[F(0)]*(2*n)+[F(1,2)]*n+z+d)
        u=write('u',(q[k][i]*2 for k in range(r) for i in range(n)))
        qp=write('q',(q[k][i] for k in range(r) for i in range(n)))
        wp=write('weights',w)
        kernels=[]
        def kernel(i,j,plane):return F(((13*i+7*j)%23-11) if plane==0 else ((17*i+5*j)%29-14),32)
        for label,first,last in (('k1',0,32),('k2',32,stopat)):
            kernels.append(write(label,(kernel(i,j,plane) for plane in (0,1) for j in range(first,last) for i in range(right))))
        text='saved-cross-projection-joint-v1\n'+'\n'.join(map(str,(c,state,u,qp,wp,*kernels)))+f'\n{left} {right} {r} {stopat} 2\n'
        (root/'joint-projection-control.in').write_text(text)
        return root,q,d,z,w,kernel

    def run_driver(self,root):
        return subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)

    def test_exact_new_outputs_actual_weights_and_frozen_bits(self):
        for left,right,stopat in ((33,37,33),(35,39,35),(67,39,35)):
            root,q,d,z,w,kernel=self.stage(f'exact-{left}',left,right,stopat);n=left+right
            run=self.run_driver(root);self.assertEqual(run.returncode,0,run.stderr)
            expected=[];squares=[]
            for j in range(n):
                if j<stopat:terms=[(-kernel(i,j,1)*w[j]/(1+z[left+i]),left+i) for i in range(right)]
                elif j<left:terms=[]
                else:terms=[(-kernel(j-left,i,0)*w[j]/(1+z[i]),i) for i in range(stopat)]
                expected.extend(sum(q[k][i]*d[i]*a for a,i in terms) for k in range(3))
                squares.append(sum(a*a for a,i in terms))
            for name,values in (('joint-p.bin',expected),('joint-column-square.bin',squares)):
                self.assertEqual((root/name).read_bytes(),array.array('d',map(float,values)).tobytes())
            for label in ('h','g','raw','amax','vmax'):
                self.assertEqual((root/f'frozen-{label}.bin').read_bytes(),(root/f'joint-{label}.bin').read_bytes())
            self.assertIn('nearest gradual; no kernels',run.stdout)
            times=list(map(float,(root/'joint-timing.txt').read_text().splitlines()[2].split()))
            self.assertEqual(len(times),4);self.assertTrue(all(x>=0 for x in times));self.assertGreater(min(times[::2]),0)

    def test_independent_readback_rejects_matching_corruption(self):
        root,*_=self.stage('readback');run=self.run_driver(root)
        self.assertEqual(run.returncode,0,run.stderr)
        args=(root,root/'c',root/'u',root/'q',root/'state',root/'weights',
              [root/'k1',root/'k2'],[35,39],3,35,2)
        result=check(*args);self.assertEqual(result['independent_column_squares'],74)
        self.assertFalse(result['outward_certified'])
        for names in (('joint-h.bin','frozen-h.bin'),('joint-raw.bin','frozen-raw.bin'),('joint-p.bin','control-p.bin'),
                      ('joint-column-square.bin','control-column-square.bin')):
            paths=[root/name for name in names];before=[p.read_bytes() for p in paths]
            for p in paths:
                with p.open('r+b') as stream:stream.write(array.array('d',[123.]).tobytes())
            with self.assertRaisesRegex(ValueError,'Independent joint'):check(*args)
            for p,raw in zip(paths,before):p.write_bytes(raw)
        p=root/'control-p.bin';before=p.read_bytes();p.write_bytes(before[:-8])
        with self.assertRaisesRegex(ValueError,'Stale'):check(*args)
        p.write_bytes(before)
        weights=root/'weights';before=weights.read_bytes();weights.write_bytes(bytes(len(before)))
        with self.assertRaisesRegex(ValueError,'Independent joint'):check(*args)
        weights.write_bytes(before)

    def test_missing_stale_nonfinite_or_malformed_inputs_never_finish(self):
        for mode in ('old','trailing','shape','nonfinite','missing','dimensions'):
            root,*_=self.stage(mode)
            control=root/'joint-projection-control.in'
            if mode=='old':control.write_text(control.read_text().replace('joint-v1','old-v0'))
            elif mode=='trailing':control.write_text(control.read_text()+'extra\n')
            elif mode=='shape':(root/'q').write_bytes(b'')
            elif mode=='nonfinite':(root/'weights').write_bytes(array.array('d',[float('nan')]*74).tobytes())
            elif mode=='missing':(root/'weights').unlink()
            else:control.write_text(control.read_text().replace('35 39 3 35 2','35 39 3 35 2 extra'))
            self.assertNotEqual(self.run_driver(root).returncode,0)
            self.assertFalse((root/'joint-timing.txt').exists())


if __name__=='__main__':unittest.main()
