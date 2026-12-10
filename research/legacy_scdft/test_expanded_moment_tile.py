import copy
from fractions import Fraction as F
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm,transpose,diagonal,squared_frobenius
import expanded_moment_tile as tile
import inverse_moment_tile as old


class ExpandedMomentTileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.exe=Path(cls.tmp.name)/'interval'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
                        str(Path(__file__).parent/'interval_tile_product.c'),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def assert_encloses(self,pairs,exact):
        for row,target in zip(pairs,exact):
            for (lo,hi),value in zip(row,target):
                self.assertLessEqual(F(lo),value);self.assertGreaterEqual(F(hi),value)

    def test_sparse_blocks_against_independent_nonsymmetric_dense_model(self):
        left,n=2,5;p=2
        a=[[F((i+2*j)%5+1,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
        u=[[F(1),F(i+1,4)] for i in range(n)];s=[[[1.,.25],[.5,1.]],[[.5,-.25],[1.,.5]]]
        z=[[F(0)]*4 for _ in range(n)]
        for side,(first,last) in enumerate(((0,left),(left,n))):
            block=mm(u[first:last],[[F(x) for x in row] for row in s[side]])
            for i,row in enumerate(block):z[first+i][side*p:(side+1)*p]=row
        d=[F(1,4)]*n;l=mm(a,diagonal(d));v=mm(transpose(z),l);zt=transpose(z);total=None
        box=lambda x:[float(x),float(x)]
        for side,(first,last) in enumerate(((0,left),(left,n))):
            opposite=list(range(left,n)) if side==0 else list(range(left))
            g=[[sum((u[i][k]*a[i][j] for i in opposite),F(0)) for j in range(first,last)] for k in range(2)]
            uv=[[u[j][k] for j in range(first,last)] for k in range(2)]
            vv,zz=tile.projections(self.exe,side,[[box(x) for x in row] for row in g],
                                  [box(x) for x in d[first:last]],[[box(x) for x in row] for row in uv],s,timeout_s=5)
            self.assert_encloses(vv,[row[first:last] for row in v]);self.assert_encloses(zz,[row[first:last] for row in zt])
            raw=[box(sum((a[i][j]**2 for i in range(n)),F(0))) for j in range(first,last)]
            block=tile.moments(self.exe,side,vv,zz,raw,[box(x) for x in d[first:last]],timeout_s=5)
            total=tile.accumulate(total,block)
        c,t=mm(v,transpose(v)),mm(v,z)
        for output in (0,1):
            self.assert_encloses(total['projected_square_blocks'][output],[row[output*p:(output+1)*p] for row in c[output*p:(output+1)*p]])
            self.assert_encloses(total['projected_action_blocks'][output],[row[(1-output)*p:(2-output)*p] for row in t[output*p:(output+1)*p]])
        self.assertNotEqual(t,transpose(t));lo,hi=total['raw_square']
        self.assertLessEqual(F(lo),squared_frobenius(l));self.assertGreaterEqual(F(hi),squared_frobenius(l))

    def test_96_rows_remainder_and_unchanged_native_dimensions(self):
        rank,p,width=58,48,137;s=[[[float(i==j) for j in range(p)] for i in range(rank)] for _ in range(2)]
        g=[[[k/16,k/16] for _ in range(width)] for k in range(rank)]
        u=[[[.125,.125] for _ in range(width)] for _ in range(rank)];d=[[.25,.25] for _ in range(width)]
        calls=[];product=tile.product
        def observe(executable,a,b,**kw):
            calls.append((len(a),len(a[0]),len(b[0])));return product(executable,a,b,**kw)
        with patch.object(tile,'product',side_effect=observe):
            v,z=tile.projections(self.exe,0,g,d,u,s,timeout_s=5)
            result=tile.moments(self.exe,0,v,z,[[1.,1.]]*width,d,timeout_s=5)
        self.assertEqual(len(v),96);self.assertTrue(all(m<=48 and k<=64 and n<=256 for m,k,n in calls))
        self.assertIn((48,9,48),calls)
        c=[[F(width*i*j,4096) for j in range(p)] for i in range(p)]
        t=[[F(width*i,512) for j in range(p)] for i in range(p)]
        self.assert_encloses(result['projected_square'],c);self.assert_encloses(result['projected_action'],t)
        with self.assertRaises(ValueError):old.projections(self.exe,0,g,d,u,s,timeout_s=5)

    def test_structural_zero_shape_and_accumulation_invariants(self):
        v=[[[0.,0.]],[[1.,1.]]];z=[[[1.,1.]],[[0.,0.]]]
        valid=tile.moments(self.exe,0,v,z,[[1.,1.]],[[1.,1.]],timeout_s=5)
        total=tile.accumulate(None,valid)
        broken=copy.deepcopy(v);broken[0][0]=[0.,1e-300]
        with self.assertRaises(ValueError):tile.moments(self.exe,0,broken,z,[[1.,1.]],[[1.,1.]],timeout_s=5)
        for side in (True,2):
            with self.assertRaises(ValueError):tile.moments(self.exe,side,v,z,[[1.,1.]],[[1.,1.]],timeout_s=5)
        wrong=copy.deepcopy(valid);wrong['block_width']=2
        with self.assertRaises(ValueError):tile.accumulate(total,wrong)
        with self.assertRaises(ValueError):tile.cross_moment(self.exe,[[[0.,0.]]]*49,[[[0.,0.]]],timeout_s=5)


if __name__=='__main__':unittest.main()
