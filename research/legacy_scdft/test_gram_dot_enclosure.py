import array
from fractions import Fraction as F
import math
import json
from pathlib import Path
import random
import shutil
import subprocess
import tempfile
import unittest
from gram_dot_enclosure import enclosure,radius
from saved_u_gram_readback import check

R=Path(__file__).resolve().parent


class GramDotEnclosureTest(unittest.TestCase):
    def test_random_signed_cancellation_and_subnormal_dots(self):
        rng=random.Random(712)
        cases=[([1e16,1.,-1e16],[1.,1.,1.]),([math.ulp(0.)]*3,[.5,-.5,.5]),([0.],[0.])]
        for count in (1,2,17,129):
            cases.append(([rng.uniform(-3,3) for _ in range(count)],[rng.uniform(-2,2) for _ in range(count)]))
        for a,b in cases:
            computed=0.
            for x,y in zip(a,b):computed+=x*y
            exact=sum(F(x)*F(y) for x,y in zip(a,b))
            low,high=enclosure(computed,len(a),max(map(abs,a)),max(map(abs,b)))
            self.assertLessEqual(F(low),exact);self.assertGreaterEqual(F(high),exact)
        self.assertGreater(radius(1,0.,0.),0) # absolute underflow allowance is retained

    def test_invalid_or_unbounded_arithmetic(self):
        for args in ((0,1.,1.),(True,1.,1.),(1,-1.,1.),(1,math.inf,1.),(2**52,1.,1.)):
            with self.assertRaises(ValueError):radius(*args)
        with self.assertRaises(ValueError):enclosure(math.nan,1,1.,1.)

    def test_actual_native_gram_each_entry_and_exact_maxima(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);exe=root/'gram.x'
            subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
                            str(R/'saved_u_gram.f90'),'-o',str(exe)],check=True,capture_output=True)
            left,right,rank=5,7,3;n=left+right
            u=[[math.sin(7*i+3*k)*.17 for i in range(n)] for k in range(rank)]
            u[0][0]=math.ulp(0.);path=root/'u.bin'
            path.write_bytes(array.array('d',(x for col in u for x in col)).tobytes())
            control=f'original-u-gram-v1\n{path}\n{left} {right} {rank}\n'
            (root/'saved-u-gram-control.in').write_text(control)
            done=subprocess.run([str(exe)],cwd=root,capture_output=True,text=True)
            self.assertEqual(done.returncode,0,done.stderr)
            for side,first,last in ((1,0,left),(2,left,n)):
                gram=array.array('d');gram.frombytes((root/f'block-{side}-gram.bin').read_bytes())
                maxima=array.array('d');maxima.frombytes((root/f'block-{side}-maxima.bin').read_bytes())
                self.assertEqual(maxima.tolist(),[max(map(abs,col[first:last])) for col in u])
                for j in range(rank):
                    for i in range(rank):
                        exact=sum(F(u[i][k])*F(u[j][k]) for k in range(first,last))
                        low,high=enclosure(gram[j*rank+i],last-first,maxima[i],maxima[j])
                        self.assertLessEqual(F(low),exact);self.assertGreaterEqual(F(high),exact)
            report=check(root,path,[left,right],rank)
            self.assertEqual(json.loads(json.dumps(report,allow_nan=False)),report)
            self.assertEqual([x['all_entries_enclosed'] for x in report['blocks']],[9,9])
            self.assertEqual([len(x['exact_dot_controls']) for x in report['blocks']],[9,9])
            target=root/'block-1-gram.bin';before=target.read_bytes()
            with target.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError,'outside enclosure'):check(root,path,[left,right],rank)
            target.write_bytes(before)
            target=root/'block-1-maxima.bin';before=target.read_bytes()
            with target.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError,'maxima mismatch'):check(root,path,[left,right],rank)
            target.write_bytes(before)
            # A stale/mismatched persisted control is rejected before new outputs.
            bad=root/'bad';bad.mkdir();(bad/'saved-u-gram-control.in').write_text(control.replace(f'{left} {right} {rank}',f'{left} {right} {rank+1}'))
            failed=subprocess.run([str(exe)],cwd=bad,capture_output=True,text=True)
            self.assertNotEqual(failed.returncode,0);self.assertFalse((bad/'block-1-gram.bin').exists())


if __name__=='__main__':unittest.main()
