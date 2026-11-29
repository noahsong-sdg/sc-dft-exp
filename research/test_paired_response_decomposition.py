import math
import unittest

from anisotropic_moment_analysis import coefficients
from linear_response import stiffness
from paired_response_decomposition import decompose


class PairedResponseDecompositionTests(unittest.TestCase):
    def fixture(self):
        dims=[2,1,2,1,2];physical=[.01,10.,.01,0.,0.]
        raw=dict(xi0=[-.01,.01],dx0=[.5,.5],dos=[1.,1.,1.,0.]*2,
                 second=[4.,4.,0.,0.]*2,curvature=[3.,3.,0.,0.]*2)
        counts=[3,3,3];state=dict(xi=[-.01,.01,.2]*2,kindx=[1]*6,bindx=[1,1,2]*2)
        assigned=dict(dk=[.5,.5,-.2]*2,dxq=[2.]*6,d2xq=[3.]*6)
        return dims,physical,raw,dict(raw),counts,state,assigned,[.0001]*6,1000.

    def test_resolved_and_signed_single_terms_match_independent_state_sum(self):
        args=self.fixture();rows,totals=decompose(*args)
        states=[(-.01,.0001,.5,200.,30000.),(.01,.0001,.5,200.,30000.),(.2,.0001,-.2,200.,30000.)]
        expected=stiffness(states,1000.,10.)
        for total in totals:self.assertAlmostEqual(total,expected,delta=1e-12)
        self.assertEqual([sum(r['states'] for r in rows if r['side']==s) for s in (0,1)],[3,3])
        self.assertTrue(any(r['branch']=='native-single' for r in rows))
        self.assertEqual(totals[0],totals[1])

    def test_changed_energy_or_branch_support_rejected(self):
        args=list(self.fixture());args[5]['xi'][0]=-.02
        with self.assertRaisesRegex(ValueError,'energy support'):decompose(*args)
        args=list(self.fixture());args[3]['dos']=[1.,0.,1.,0.]*2
        with self.assertRaisesRegex(ValueError,'single-state'):decompose(*args)
        args=list(self.fixture());args[4]=[0,0,3]
        with self.assertRaisesRegex(ValueError,'Incomplete'):decompose(*args)

    def test_asymmetric_gap_changes_only_one_side_and_reconciles_both_terms(self):
        args=list(self.fixture());base=decompose(*args)[1];args[7][0]*=2
        rows,totals=decompose(*args)
        self.assertEqual(totals[1],base[1]);self.assertNotEqual(totals[0],base[0])
        t,h=coefficients(-.01,.0002,1000.)
        row=next(r for r in rows if r['side']==0 and r['xi_ry']==-.01)
        self.assertAlmostEqual(row['thermal_velocity_squared'],.5*t*4/(10*.01**2))
        self.assertAlmostEqual(row['curvature'],.5*h*3/(10*.01**2))
        self.assertTrue(math.isfinite(sum(totals)))
