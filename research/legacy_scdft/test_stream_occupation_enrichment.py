import array
import math
from pathlib import Path
import tempfile
import unittest
from stream_occupation_enrichment import stream_enrich


class StreamEnrichmentTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'basis.bin'
        self.q=[[1.,0.,0.,0.],[0.,1.,0.,0.]]
        self.a=[[2.,1.,3.,0.],[4.,3.,0.,1.],[2.,-1.,5.,2.],[1.,2.,3.,6.]]
        self.u=[[row[j] for row in self.a] for j in range(2)];self.save()

    def save(self):self.path.write_bytes(array.array('d',(x for c in self.q+self.u for x in c)).tobytes())

    def apply(self,x):return [math.fsum(a*b for a,b in zip(row,x)) for row in self.a]

    def test_nonsymmetric_measured_action_is_subtracted_with_direction(self):
        f=[.2,.3,.4,.5];d,u,r=stream_enrich(self.path,4,2,f,self.apply(f))
        length=math.hypot(.4,.5)
        for got,want in zip(d,[0.,0.,.4/length,.5/length]):self.assertAlmostEqual(got,want,places=14)
        for got,want in zip(u,self.apply(d)):self.assertAlmostEqual(got,want,places=13)
        self.assertLess(r['new_direction_old_basis_overlap'],1e-14)
        self.assertFalse(r['inherited_operator_consistency_verified'])

    def test_nearly_spanned_direction_keeps_consistent_action(self):
        f=[1.,-.5,1e-8,-2e-8];d,u,r=stream_enrich(self.path,4,2,f,self.apply(f))
        for got,want in zip(u,self.apply(d)):self.assertAlmostEqual(got,want,places=7)
        self.assertAlmostEqual(r['new_direction_norm'],1.)

    def test_stale_nonfinite_and_spanned_inputs_rejected(self):
        for f in ([1.,2.,0.,0.],[math.nan,0.,1.,0.]):
            with self.assertRaises(ValueError):stream_enrich(self.path,4,2,f,[0.]*4)
        self.path.write_bytes(self.path.read_bytes()[:-1])
        with self.assertRaises(ValueError):stream_enrich(self.path,4,2,[0.,0.,1.,0.],[0.]*4)
        self.u[0][0]=math.inf;self.save()
        with self.assertRaises(ValueError):stream_enrich(self.path,4,2,[0.,0.,1.,0.],[0.]*4)


if __name__=='__main__':unittest.main()
