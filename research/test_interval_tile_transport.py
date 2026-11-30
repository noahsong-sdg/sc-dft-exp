"""Native composition checked against exact independent scalar polynomials."""
from fractions import Fraction as F
import itertools
import math
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from interval_tile_transport import product,projected_squares


class TransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=tempfile.TemporaryDirectory();cls.exe=Path(cls.directory.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(Path(__file__).with_name('interval_tile_product.c')),'-lm','-o',str(cls.exe)],
            check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.directory.cleanup()

    def test_rank_two_signed_polynomial_corners(self):
        low=[[[.5,.75]],[[-.5,-.25]]];g=[[[-.25,.25]],[[.5,.75]]]
        gram=[[[1.,1.25],[-.25,.125]],[[.25,.5],[1.5,2.]]];raw=[[.1,.2]]
        bound=projected_squares(self.exe,raw,low,g,gram,timeout_s=5)[0]
        leaves=[raw[0],low[0][0],low[1][0],g[0][0],g[1][0],*gram[0],*gram[1]]
        for values in itertools.product(*[[F(x) for x in pair] for pair in leaves]):
            r,a,b,c,d,k00,k01,k10,k11=values
            exact=r+2*(a*c+b*d)+a*(k00*a+k01*b)+b*(k10*a+k11*b)
            self.assertLessEqual(F(bound[0]),exact);self.assertGreaterEqual(F(bound[1]),exact)
        negative=projected_squares(self.exe,[[0.,0.]],[[[-1.,-1.]]],[[[1.,1.]]],[[[1.,1.]]],timeout_s=5)[0]
        self.assertLess(negative[1],0.)

    def test_multiple_columns_dense_identity(self):
        # Chosen exact dyadic A,U,L; direct dense ||A+UL||² per column.
        a=[[F(1,4),F(-1,2)],[F(-3,4),F(1,8)]]
        u=[[F(1,2),F(-1,4)],[F(3,4),F(1,8)]]
        l=[[F(-1,2),F(1,4)],[F(3,8),F(-1,4)]]
        g=[[sum(u[t][i]*a[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
        gram=[[sum(u[t][i]*u[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
        box=lambda m:[[[float(x),float(x)] for x in row] for row in m]
        raw=[[float(sum(a[t][j]**2 for t in range(2)))]*2 for j in range(2)]
        result=projected_squares(self.exe,raw,box(l),box(g),box(gram),timeout_s=5)
        for j,pair in enumerate(result):
            exact=sum((a[t][j]+sum(u[t][i]*l[i][j] for i in range(2)))**2 for t in range(2))
            self.assertLessEqual(F(pair[0]),exact);self.assertGreaterEqual(F(pair[1]),exact)

    def test_invalid_shapes_endpoints_deadline_and_output(self):
        a=[[[1.,1.]]]
        for bad in ([],[[]],[[[1.,0.]]],[[[0.,math.inf]]],[[[True,True]]]):
            with self.assertRaises(ValueError):product(self.exe,bad,a,timeout_s=5)
        for deadline in (0,math.inf,True):
            with self.assertRaises(ValueError):product(self.exe,a,a,timeout_s=deadline)
        with patch('interval_tile_transport.subprocess.run',return_value=type('Result',(),{'stdout':b'stale'})()):
            with self.assertRaisesRegex(ValueError,'shape'):product(self.exe,a,a,timeout_s=5)
        with self.assertRaises(ValueError):projected_squares(self.exe,[],a,a,a,timeout_s=5)


if __name__=='__main__':unittest.main()
