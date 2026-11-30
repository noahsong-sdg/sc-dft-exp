"""Exact dense joint oracle, cross-side covariance and bounded protocol controls."""
from fractions import Fraction as F
from itertools import combinations,product as corners
from pathlib import Path
import subprocess
import tempfile
import unittest

from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal,squared_frobenius
from block_frobenius_enclosure import outward
from joint_projected_tile import projected_columns,tile_covariance,covariance_norms
from projected_error_bound import operator_bound
from projected_gram_enclosure import projected_gram


def box(a):
    assert all(F(float(x))==x for row in a for x in row)
    return [[[float(x),float(x)] for x in row] for row in a]


def determinant(a):
    if len(a)==1:return a[0][0]
    return sum(((-1)**j*a[0][j]*determinant([row[:j]+row[j+1:] for row in a[1:]])
                for j in range(len(a))),F(0))


class JointProjectedTileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=tempfile.TemporaryDirectory();cls.exe=Path(cls.directory.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(Path(__file__).with_name('interval_tile_product.c')),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.directory.cleanup()

    def enclose(self,bounded,exact):
        self.assertEqual(len(bounded),len(exact))
        for row,target in zip(bounded,exact):
            self.assertEqual(len(row),len(target))
            for (lo,hi),value in zip(row,target):
                self.assertLessEqual(F(lo),value);self.assertGreaterEqual(F(hi),value)

    def test_complete_unequal_dense_operator_both_sides_and_cross_covariance(self):
        left,n,rank=2,5,2
        a=[[F((i*3+j*2)%7-3,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
        u=[[F((i+2)*(k+1)%5-2,8) for k in range(rank)] for i in range(n)]
        q=[[F((i+1)*(k+3)%7-3,8) for k in range(rank)] for i in range(n)]
        c=[[F((k+2)*(j+1)%5-2,16) for j in range(n)] for k in range(rank)]
        d0=[F(i+2,8) for i in range(n)];d=[F(i+3,16) for i in range(n)]
        w0=[[F(1),F(1,4)],[F(-1,2),F(3,4)]]
        ws=[[[F(3,4),F(-1,4)],[F(1,2),F(1)]],[[F(1,2),F(1,4)],[F(-1,4),F(5,4)]]]
        transforms=[[[F(1)],[F(1,4)]],[[F(1),F(1,4)],[F(-1,2),F(3,4)]]]
        b0=add(eye(n),mm(mm(mm(u,w0),transpose(q)),diagonal(d0)));t=eye(n);blocks=[]
        basis=[[F(0) for _ in range(3)] for _ in range(n)]
        for side,(start,stop) in enumerate(((0,left),(left,n))):
            us=u[start:stop];cs=[row[start:stop] for row in c];ds=d0[start:stop]
            tb=add(eye(stop-start),mm(mm(mm(us,ws[side]),cs),diagonal(ds)))
            for i,row in enumerate(tb):t[start+i][start:stop]=row
            ns=add(eye(rank),mm(mm(mm(ws[side],cs),diagonal(ds)),us))
            blocks.append(dict(w=box(ws[side]),n=box(ns),gram=box(mm(transpose(us),us))))
            for i,row in enumerate(mm(us,transforms[side])):basis[start+i][side:side+len(row)]=row
        bnew=mm(t,b0)
        e=add(eye(n),scale(mm(bnew,add(eye(n),scale(mm(a,diagonal(d)),-1))),-1))
        y=mm(transpose(basis),e);cov=mm(y,transpose(y))
        rawp=mm(mm(transpose(q),diagonal(d0)),a);qd=mm(transpose(q),diagonal(d0));cd=mm(c,diagonal(d0))
        accumulated=[[(F(0),F(0)) for _ in range(3)] for _ in range(3)]
        for side,indices in enumerate((range(left),range(left,n))):
            opposite=range(left,n) if side==0 else range(left)
            ast=[[a[i][j] for j in indices] for i in opposite];uo=[u[i] for i in opposite]
            co=[[c[k][i]*d0[i] for i in opposite] for k in range(rank)]
            select=lambda m:[[row[j] for j in indices] for row in m]
            report=projected_columns(self.exe,side,box(mm(co,ast)),box(mm(transpose(uo),ast)),
                box(select(rawp)),box(select(cd)),box(select(qd)),[[float(d[j])]*2 for j in indices],
                box(w0),blocks,[[list(map(float,row)) for row in s] for s in transforms],timeout_s=5)
            self.enclose(report['projected_intervals'],select(y))
            self.assertEqual(report['output_widths'],[1,2]);self.assertFalse(report['full_input_coverage'])
            bounded=tile_covariance(self.exe,report['projected_intervals'],timeout_s=5)
            self.enclose(bounded,mm(select(y),transpose(select(y))))
            for i in range(3):
                for j in range(3):
                    lo,hi=accumulated[i][j];a0,b0=bounded[i][j]
                    accumulated[i][j]=(lo+F(a0),hi+F(b0))
        self.assertTrue(any(cov[0][j]!=0 for j in (1,2)))
        bounded=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in accumulated]
        self.enclose(bounded,cov);norms=covariance_norms(bounded)
        gram=projected_gram(box(mm(transpose(basis),basis)),[[float(i==j) for j in range(3)] for i in range(3)])
        bound=operator_bound(outward(squared_frobenius(e),True),norms['projected_spectral_square_upper'],
            norms['projected_frobenius_square_lower'],gram['gram_eigenvalue_lower'],gram['gram_eigenvalue_upper'])
        # All principal minors nonnegative proves q² I-E^T E is PSD exactly.
        residual=add(scale(eye(n),F(bound['operator_square_upper'])),scale(mm(transpose(e),e),-1))
        for size in range(1,n+1):
            for subset in combinations(range(n),size):
                self.assertGreaterEqual(determinant([[residual[i][j] for j in subset] for i in subset]),0)

    def test_covariance_splits_native_inner_dimension_and_signed_intervals(self):
        center=[[F((i*7+j*3)%17-8,32) for j in range(137)] for i in range(3)]
        error=F(1,1024)
        bounded=[[[float(x-error),float(x+error)] for x in row] for row in center]
        covariance=tile_covariance(self.exe,bounded,timeout_s=5)
        for sign in (-1,0,1):
            values=[[x+sign*error*((i+j)%3-1) for j,x in enumerate(row)] for i,row in enumerate(center)]
            self.enclose(covariance,mm(values,transpose(values)))
        self.assertFalse(covariance_norms(covariance)['material_norm_certified'])

    def test_projection_propagates_all_signed_input_interval_corners(self):
        pair=[-.125,.25];point=[[[.5,.5]]];block=dict(w=point,n=point,gram=point)
        report=projected_columns(self.exe,0,[[pair]],[[pair]],[[pair]],[[pair]],[[pair]],
            [pair],point,[block,block],[[[1.]],[[1.]]],timeout_s=5)
        for h,g,p,c,q,d in corners(map(F,pair),repeat=6):
            z0=F(1,4)*p*d-F(1,4)*q-F(1,2)*c
            z1=(F(1,4)*p+F(1,2)*h)*d-F(1,4)*q
            self.enclose(report['projected_intervals'],[[F(1,2)*z0],[g*d+F(1,2)*z1]])

    def test_complete_covariance_can_improve_frobenius_above_one(self):
        e=diagonal([F(13,16),F(13,16),F(1,64)]);y=e[:2]
        covariance=tile_covariance(self.exe,box(y),timeout_s=5);norms=covariance_norms(covariance)
        self.enclose(covariance,mm(y,transpose(y)))
        result=operator_bound(float(squared_frobenius(e)),norms['projected_spectral_square_upper'],
            norms['projected_frobenius_square_lower'],1.,1.)
        self.assertGreater(squared_frobenius(e),1);self.assertLess(result['operator_upper'],1)
        self.assertGreaterEqual(F(result['operator_square_upper']),F(13,16)**2)

    def test_maximum_stacked_rows_and_full_tile_width(self):
        point=[[[1.,1.]]];block=dict(w=point,n=point,gram=point)
        report=projected_columns(self.exe,0,point,point,point,point,point,[[1.,1.]],
            point,[block,block],[[[1.]*32],[[1.]*32]],timeout_s=5)
        values=[F(-1)]*32+[F(2)]*32
        self.enclose(report['projected_intervals'],[[x] for x in values])
        self.enclose(tile_covariance(self.exe,report['projected_intervals'],timeout_s=5),
                     [[a*b for b in values] for a in values])
        wide=box([[F(1,4)]*256,[F(-1,8)]*256])
        self.enclose(tile_covariance(self.exe,wide,timeout_s=5),
                     [[F(16),F(-8)],[F(-8),F(4)]])

    def test_invalid_dimensions_transforms_covariances_and_psd_zero_trace(self):
        point=[[[1.,1.]]];block=dict(w=point,n=point,gram=point)
        args=[self.exe,0,point,point,point,point,point,[[1.,1.]],point,[block,block],[[[1.]],[[1.]]]]
        for index,value in ((1,True),(3,[[[1.,1.],[1.,1.]]]),(9,[block]),
                            (10,[[[True]],[[1.]]]),(10,[[[float('nan')]],[[1.]]]),
                            (10,[[[2**53+1]],[[1.]]]),(10,[[[1.],[2.]],[[1.]]])):
            bad=list(args);bad[index]=value
            with self.assertRaises(ValueError):projected_columns(*bad,timeout_s=5)
        for bad in ([],[[[0.,0.]]]*65,[[[0.,0.]]*257]):
            with self.assertRaises(ValueError):tile_covariance(self.exe,bad,timeout_s=5)
        for bad in ([[[-2.,-1.]]],[[[1.,1.],[2.,2.]],[[3.,3.],[1.,1.]]],[[[1.,1.],[0.,0.]]]):
            with self.assertRaises(ValueError):covariance_norms(bad)
        self.assertEqual(covariance_norms([[[-1.,1.]]])['projected_frobenius_square_lower'],0.)


if __name__=='__main__':unittest.main()
