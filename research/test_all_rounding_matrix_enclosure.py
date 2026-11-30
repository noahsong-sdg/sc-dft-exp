from fractions import Fraction as F
import math
import sys
import unittest

from all_rounding_matrix_enclosure import matrix_interval,TINY


def rounded(x,mode,flush):
    value=float(x)
    if mode=='up' and F(value)<x:value=math.nextafter(value,math.inf)
    if mode=='down' and F(value)>x:value=math.nextafter(value,-math.inf)
    if mode=='zero':
        if x>0 and F(value)>x:value=math.nextafter(value,-math.inf)
        if x<0 and F(value)<x:value=math.nextafter(value,math.inf)
    return 0. if flush and 0<abs(F(value))<TINY else value


def archived(c,d,u,mode,flush,diagonal):
    def operand(x):return F(0) if flush and 0<abs(F(x))<TINY else F(x)
    cd=[rounded(F(a)*F(b),mode,flush) for a,b in zip(c,d)]
    total=0.
    for a,b in zip(cd,u):
        product=rounded(-operand(a)*operand(b),mode,flush)
        total=rounded(operand(total)+operand(product),mode,flush)
    if diagonal:total=rounded(operand(total)+1,mode,flush)
    return total


class AllRoundingMatrixTest(unittest.TestCase):
    def test_every_ieee_direction_flush_and_signed_cancellation(self):
        fixtures=(([.1,-.2,.7],[.3,.6,.9],[.8,-.4,.2]),
                  ([1.,-1.,.1],[1.,1.,.2],[1.,math.nextafter(1.,math.inf),.3]),
                  ([float(16*TINY),-float(16*TINY)],[1.,1.],[1.,math.nextafter(1.,math.inf)]))
        for c,d,u in fixtures:
            maxima=[max(map(abs,v)) for v in (c,d,u)]
            minima=[min(abs(x) for x in v if x) for v in (c,d,u)]
            target=-sum(F(a)*F(b)*F(v) for a,b,v in zip(c,d,u))
            for diagonal in (False,True):
                exact=target+int(diagonal)
                for mode in ('nearest','up','down','zero'):
                    for flush in (False,True):
                        center=archived(c,d,u,mode,flush,diagonal)
                        lo,hi=matrix_interval(center,len(c),maxima,minima,diagonal)
                        self.assertLessEqual(F(lo),exact);self.assertGreaterEqual(F(hi),exact)

    def test_zero_contraction_and_invalid_proof_contexts(self):
        self.assertEqual(matrix_interval(1.,3,[0.,1.,1.],[0.,1.,1.],True),[1.,1.])
        for args in ((0.,0,[1.]*3,[1.]*3,False),(0.,True,[1.]*3,[1.]*3,False),
                     (0.,2,[1.]*3,[0.]*3,False),(0.,2,[1.]*3,[1.]*2,False),
                     (0.,2,[1.]*3,[1.]*3,1),(math.nan,2,[1.]*3,[1.]*3,False),
                     (0.,2,[1.]*3,[True,1.,1.],False),
                     (0.,2,[float(TINY),1.,1.],[float(TINY),1.,1.],False),
                     (0.,2,[sys.float_info.max]*3,[1.]*3,False),
                     (1.,2,[sys.float_info.max,sys.float_info.max,0.],[1.,1.,0.],True),
                     (0.,2,[0.,1.,1.],[0.,1.,1.],True)):
            with self.assertRaises(ValueError):matrix_interval(*args)


if __name__=='__main__':unittest.main()
