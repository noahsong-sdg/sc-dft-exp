import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).parent/'srf'))
from nonlinear_screening import local_coating
from born_cell import evaluate
from bulk_threshold_benchmark import analytic_state
from stability import bulk_gap,matsubara_rule


class NonlinearScreeningTests(unittest.TestCase):
    def test_local_law_matches_independent_homogeneous_current_and_gap(self):
        ratio=1.85/18;gamma=6.190642638333088;rule=matsubara_rule(8)
        bulk=bulk_gap(ratio);delta=.76;q=1.75
        r=local_coating([delta],[q],ratio,gamma,rule,bulk)
        factor=2*ratio*np.exp(.5772156649015329)
        f,_,current=analytic_state(delta,q,gamma,factor*(rule[0]+.5),factor*rule[1])
        residual=np.dot(factor*rule[1],delta/np.hypot(factor*(rule[0]+.5),bulk)-f)
        self.assertAlmostEqual(r['current'][0],current,delta=3e-6)
        self.assertAlmostEqual(r['gap'][0],residual,delta=3e-6)

    def test_exact_tangent_and_no_intercell_transport(self):
        ratio=.2;gamma=6.2;rule=matsubara_rule(3,32,3);bulk=bulk_gap(ratio)
        gap=np.array([.81,.92]);q=np.array([1.7,.8]);direction=np.array([.13,-.07,.21,.09]);epsilon=2e-5
        r=local_coating(gap,q,ratio,gamma,rule,bulk)
        plus=local_coating(gap+epsilon*direction[:2],q+epsilon*direction[2:],ratio,gamma,rule,bulk)
        minus=local_coating(gap-epsilon*direction[:2],q-epsilon*direction[2:],ratio,gamma,rule,bulk)
        columns=[0,1,3,4]
        for key,tangent in [('gap','gap_tangent'),('current','jy')]:
            expected=np.einsum('ij,j->i',r[tangent][:,columns],direction)
            np.testing.assert_allclose((plus[key]-minus[key])/(2*epsilon),expected,rtol=2e-6,atol=2e-8)
        self.assertEqual(r['jy'][0,1],0.)
        self.assertEqual(r['gap_tangent'][1,3],0.)
        with self.assertRaisesRegex(ValueError,'background'):
            local_coating(gap,q,ratio,gamma,rule,bulk,wave=.5)
        with self.assertRaisesRegex(ValueError,'Matched'):
            local_coating(gap,q[:1],ratio,gamma,rule,bulk)

    def test_uniform_multicell_limit_matches_qualified_spatial_kernel(self):
        ratio=.2;gamma=6.2;rule=matsubara_rule(3,32,3);bulk=bulk_gap(ratio)
        local=local_coating([.8,.8],[1.7,1.7],ratio,gamma,rule,bulk)
        spatial=evaluate([.8,.8],[1.7,1.7],[.3,1.2],ratio,gamma,rule,bulk,polar=16,azimuths=32)
        for key in ['gap','current']:
            np.testing.assert_allclose(local[key],spatial[key],rtol=2e-10,atol=2e-11)


if __name__=='__main__':unittest.main()
