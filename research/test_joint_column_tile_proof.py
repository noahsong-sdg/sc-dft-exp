"""Independent unequal-block dense oracle, arbitrary chosen noninverse factors."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import tempfile
import unittest

from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal
from joint_column_tile_proof import columns,sum_blocks


def box(a):
    assert all(F(float(x))==x for row in a for x in row)
    return [[[float(x),float(x)] for x in row] for row in a]


class ColumnProofTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=tempfile.TemporaryDirectory();cls.exe=Path(cls.directory.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(Path(__file__).with_name('interval_tile_product.c')),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.directory.cleanup()

    def test_both_orientations_against_direct_dense_BA_and_defect(self):
        left,n,rank=2,5,2
        a=[[F((i*3+j*2)%7-3,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
        u=[[F((i+2)*(k+1)%5-2,8) for k in range(rank)] for i in range(n)]
        q=[[F((i+1)*(k+3)%7-3,8) for k in range(rank)] for i in range(n)]
        c=[[F((k+2)*(j+1)%5-2,16) for j in range(n)] for k in range(rank)]
        d0=[F(i+2,8) for i in range(n)];d=[F(i+3,16) for i in range(n)]
        w0=[[F(1),F(1,4)],[F(-1,2),F(3,4)]]
        ws=[[[F(3,4),F(-1,4)],[F(1,2),F(1)]],[[F(1,2),F(1,4)],[F(-1,4),F(5,4)]]]
        b0=add(eye(n),mm(mm(mm(u,w0),transpose(q)),diagonal(d0)));t=eye(n);blocks=[]
        for side,(start,stop) in enumerate(((0,left),(left,n))):
            us=u[start:stop];cs=[row[start:stop] for row in c];ds=d0[start:stop]
            block=add(eye(stop-start),mm(mm(mm(us,ws[side]),cs),diagonal(ds)))
            for i,row in enumerate(block):t[start+i][start:stop]=row
            ns=add(eye(rank),mm(mm(mm(ws[side],cs),diagonal(ds)),us))
            blocks.append(dict(w=box(ws[side]),n=box(ns),gram=box(mm(transpose(us),us))))
        bnew=mm(t,b0);ba=mm(bnew,a);e=add(eye(n),scale(mm(bnew,add(eye(n),scale(mm(a,diagonal(d)),-1))),-1))
        rawp=mm(mm(transpose(q),diagonal(d0)),a);qd=mm(transpose(q),diagonal(d0));cd=mm(c,diagonal(d0))
        for side,indices in enumerate((range(left),range(left,n))):
            opposite=range(left,n) if side==0 else range(left)
            ast=[[a[i][j] for j in indices] for i in opposite];uo=[u[i] for i in opposite]
            co=[[c[k][i]*d0[i] for i in opposite] for k in range(rank)]
            h=mm(co,ast);g=mm(transpose(uo),ast)
            raw=[[float(sum(a[i][j]**2 for i in opposite))]*2 for j in indices]
            select=lambda m:[[row[j] for j in indices] for row in m]
            result=columns(self.exe,side,box(h),box(g),box(select(rawp)),raw,box(select(cd)),box(select(qd)),
                [[float(d[j])]*2 for j in indices],box(w0),blocks,timeout_s=5)
            for label,dense in (('preconditioned',ba),('defect',e)):
                for k,j in enumerate(indices):
                    target=sum(dense[i][j]**2 for i in range(n));lo,hi=result[label+'_column_squares'][k]
                    self.assertLessEqual(F(lo),target);self.assertGreaterEqual(F(hi),target)
                    for s,rows in enumerate((range(left),range(left,n))):
                        target=sum(dense[i][j]**2 for i in rows);lo,hi=result[label+'_block_squares'][s][k]
                        self.assertLessEqual(F(lo),target);self.assertGreaterEqual(F(hi),target)
            self.assertFalse(result['full_space_norm_certified'])

    def test_signed_blocks_combined_before_nonnegativity_and_invalid_input(self):
        self.assertEqual(sum_blocks([[[-2.,1.]],[[-1.,3.]]]),[[0.,4.]])
        with self.assertRaisesRegex(ValueError,'Inconsistent'):sum_blocks([[[-2.,-1.]],[[-2.,-1.]]])
        a=[[[1.,1.]]];block=dict(w=a,n=a,gram=a)
        for side in (-1,2,True):
            with self.assertRaises(ValueError):columns(self.exe,side,a,a,a,[[1.,1.]],a,a,[[1.,1.]],a,[block,block],timeout_s=5)
        with self.assertRaises(ValueError):columns(self.exe,0,a,a,a,[[-1.,1.]],a,a,[[1.,1.]],a,[block,block],timeout_s=5)


if __name__=='__main__':unittest.main()
