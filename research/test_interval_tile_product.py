"""Exact rational containment tests for the standalone proof primitive."""
from array import array
from fractions import Fraction as F
import math
from pathlib import Path
import random
import shutil
import struct
import subprocess
import tempfile
import unittest

from block_frobenius_enclosure import add, interval, multiply

R=Path(__file__).resolve().parent


class IntervalTileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=tempfile.TemporaryDirectory();cls.exe=Path(cls.directory.name)/'interval-tile'
        compiler=shutil.which('cc')
        if not compiler:raise RuntimeError('C compiler required')
        subprocess.run([compiler,'-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
                        str(R/'interval_tile_product.c'),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.directory.cleanup()

    def run_tile(self,a,b):
        m,k,n=len(a),len(a[0]),len(b[0])
        data=struct.pack('=iii',m,k,n)
        for matrix in (a,b):
            data+=array('d',[entry[side] for side in (0,1) for row in matrix for entry in row]).tobytes()
        result=subprocess.run([str(self.exe)],input=data,capture_output=True)
        return result,m,n

    def assert_contains(self,a,b):
        result,m,n=self.run_tile(a,b);self.assertEqual(result.returncode,0,result.stderr)
        actual=array('d');actual.frombytes(result.stdout);self.assertEqual(len(actual),2*m*n)
        for i in range(m):
            for j in range(n):
                exact=(F(0),F(0))
                for k in range(len(b)):exact=add(exact,multiply(interval(a[i][k]),interval(b[k][j])))
                self.assertLessEqual(F(actual[i*n+j]),exact[0])
                self.assertGreaterEqual(F(actual[m*n+i*n+j]),exact[1])

    def test_signed_nondegenerate_cancellation_and_subnormal_containment(self):
        rng=random.Random(1729)
        for m,k,n in ((1,1,1),(3,7,5),(4,58,3)):
            def matrix(rows,cols):
                output=[]
                for _ in range(rows):
                    row=[]
                    for _ in range(cols):
                        value=rng.uniform(-2,2)
                        row.append([value,math.nextafter(value,math.inf)])
                    output.append(row)
                return output
            self.assert_contains(matrix(m,k),matrix(k,n))
        self.assert_contains([[[1.,1.],[-1.,-1.],[.1,.2]]],
                             [[[1.,1.]],[[1.,math.nextafter(1.,math.inf)]],[[-.4,.7]]])
        tiny=math.ulp(0.)
        self.assert_contains([[[tiny,tiny],[-tiny,tiny],[1e-200,2e-200]]],
                             [[[.5,.5]],[[.5,1.]],[[1e-200,2e-200]]])
        self.assert_contains([[[0.,0.],[0.,0.]]],[[[0.,0.]],[[0.,0.]]])

    def test_invalid_domain_truncation_trailing_nonfinite_and_overflow(self):
        good=struct.pack('=iii',1,1,1)+array('d',[1.,1.,2.,2.]).tobytes()
        payloads=[good[:-1],good+b'x',struct.pack('=iii',65,1,1),struct.pack('=iii',1,0,1),
                  struct.pack('=iii',1,1,257)]
        for endpoints in ([2.,1.,1.,1.],[math.nan,1.,1.,1.],[1.,math.inf,1.,1.],
                          [1e308,1e308,2.,2.]):
            payloads.append(struct.pack('=iii',1,1,1)+array('d',endpoints).tobytes())
        for data in payloads:
            result=subprocess.run([str(self.exe)],input=data,capture_output=True)
            self.assertNotEqual(result.returncode,0);self.assertEqual(result.stdout,b'')


if __name__=='__main__':unittest.main()
