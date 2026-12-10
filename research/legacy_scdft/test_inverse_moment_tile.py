from fractions import Fraction as F
from pathlib import Path
import subprocess
import tempfile
import unittest

from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal,squared_frobenius
from inverse_frobenius_fit import fit
from inverse_moment_tile import enclose_g,projections,moments,fixed_candidate,cross_moment
from joint_summary_tile_enclosure import enclose


def box(a):return [[[float(x),float(x)] for x in row] for row in a]


class InverseMomentTileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.exe=Path(cls.tmp.name)/'interval'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(Path(__file__).with_name('interval_tile_product.c')),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def enclosed(self,bounded,exact):
        for row,target in zip(bounded,exact):
            self.assertEqual(len(row),len(target))
            for (lo,hi),value in zip(row,target):
                self.assertLessEqual(F(lo),value);self.assertGreaterEqual(F(hi),value)

    def test_unequal_sides_nonsymmetric_dense_complete_moments_and_fixed_inverse(self):
        n,left,rank=5,2,2
        a=[[F((i*3+j*2)%7-3,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
        u=[[F((i+2)*(k+1)%5-2,8) for k in range(rank)] for i in range(n)]
        d=[F(i+3,16) for i in range(n)]
        transforms=[[[F(1)],[F(1,4)]],[[F(1),F(1,4)],[F(-1,2),F(3,4)]]]
        z=[[F(0) for _ in range(3)] for _ in range(n)]
        for side,(first,last) in enumerate(((0,left),(left,n))):
            for i,row in enumerate(mm(u[first:last],transforms[side])):z[first+i][side:side+len(row)]=row
        l=mm(a,diagonal(d));v=mm(transpose(z),l);zt=transpose(z)
        c=mm(v,transpose(v));t=mm(v,z);h=mm(zt,z);raw=squared_frobenius(l)
        accumulated={key:[[(F(0),F(0)) for _ in range(3)] for _ in range(3)] for key in ('projected_square','projected_action')};rs=(F(0),F(0))
        for side,indices in enumerate((range(left),range(left,n))):
            opposite=range(left,n) if side==0 else range(left)
            select=lambda m:[[row[j] for j in indices] for row in m]
            aa=[[a[i][j] for j in indices] for i in opposite]
            g=mm(transpose([u[i] for i in opposite]),aa)
            vv,zz=projections(self.exe,side,box(g),[[float(d[j])]*2 for j in indices],
                box(transpose([u[j] for j in indices])),[[list(map(float,row)) for row in s] for s in transforms],timeout_s=5)
            self.enclosed(vv,select(v));self.enclosed(zz,select(zt))
            squares=[sum(a[i][j]**2 for i in range(n)) for j in indices]
            out=moments(self.exe,vv,zz,[[float(x)]*2 for x in squares],[[float(d[j])]*2 for j in indices],timeout_s=5)
            rs=tuple(x+F(y) for x,y in zip(rs,out['raw_square']))
            for key in accumulated:
                for i in range(3):
                    for j in range(3):accumulated[key][i][j]=tuple(x+F(y) for x,y in zip(accumulated[key][i][j],out[key][i][j]))
        self.assertLessEqual(rs[0],raw);self.assertGreaterEqual(rs[1],raw)
        from block_frobenius_enclosure import outward
        packed={key:[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in a] for key,a in accumulated.items()}
        self.enclosed(packed['projected_square'],c);self.enclosed(packed['projected_action'],t)
        selected=fit(raw,h,c,t);k=[[float(x) for x in row] for row in selected['correction']]
        out=fixed_candidate(self.exe,[outward(rs[0],False),outward(rs[1],True)],box(h),packed['projected_square'],packed['projected_action'],k,timeout_s=5)
        exactk=[[F(x) for x in row] for row in k]
        b=add(eye(n),mm(mm(z,exactk),zt));e=add(eye(n),scale(mm(b,add(eye(n),scale(l,-1))),-1))
        self.enclosed([[out['squared_frobenius_interval']]],[[squared_frobenius(e)]])
        self.assertGreaterEqual(F(out['operator_upper'])**2,squared_frobenius(e))
        self.assertFalse(out['material_norm_certified'])

    def test_g_only_enclosure_matches_frozen_all_summary_owner(self):
        g=[[.125,-.25],[.5,.25]];maximum=[1.,2.];squares=[3.,7.]
        args=dict(count=7,denominator_min=.75,weight_relative_error=1e-15)
        a,b=enclose_g(g,maximum,squares,umax=[2.,3.],**args)
        old=enclose(g,g,g,maximum,squares,factor_maxima={k:[2.,3.] for k in ('h','g','p')},factor_errors={k:[0.,0.] for k in ('h','g','p')},**args)
        self.assertEqual(a,old['projections']['g']);self.assertEqual(b,old['column_square_intervals'])

    def test_wide_cross_moments_and_interval_corners(self):
        a=[[F((i+3*j)%9-4,16) for j in range(137)] for i in range(3)]
        b=[[F((2*i+j)%7-3,32) for j in range(137)] for i in range(2)]
        self.enclosed(cross_moment(self.exe,box(a),box(b),timeout_s=5),mm(a,transpose(b)))
        # A scalar non-point moment box, including nonsymmetric-action signs.
        for cc in (F(1,8),F(1,4)):
            for tt in (F(-1,8),F(1,8)):
                k=F(1,4);value=F(2)+2*k*(cc-tt)+k*k*(cc-2*tt+1)
                out=fixed_candidate(self.exe,[2.,2.],box([[1]]),[[[.125,.25]]],[[[-.125,.125]]],[[.25]],timeout_s=5)
                self.enclosed([[out['squared_frobenius_interval']]],[[value]])

    def test_invalid_dimensions_transforms_candidate_and_negative_raw_reject(self):
        point=[[[1.,1.]]]
        for side,transform in [(True,[[[1.]],[[1.]]]),(0,[[[float('nan')]],[[1.]]]),(0,[[[1.]*17],[[1.]]])]:
            with self.assertRaises(ValueError):projections(self.exe,side,point,[[1.,1.]],point,transform,timeout_s=5)
        with self.assertRaises(ValueError):cross_moment(self.exe,point,box([[1,2]]),timeout_s=5)
        with self.assertRaises(ValueError):moments(self.exe,point,point,[[-1.,1.]],[[1.,1.]],timeout_s=5)
        with self.assertRaises(ValueError):fixed_candidate(self.exe,[1.,1.],point,point,point,[[float('inf')]],timeout_s=5)


if __name__=='__main__':unittest.main()
