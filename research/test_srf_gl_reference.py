"""Independent GL reference normalization and weak-field stability controls."""
from pathlib import Path
import math
import sys
import subprocess
import tempfile
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).parent/'srf'))
from gl_reference import GL


class GLReferenceTests(unittest.TestCase):
    def test_zero_field_bulk_and_positive_hessian(self):
        model=GL(48);profile=model.solve(0)
        np.testing.assert_allclose(profile['f'],1,atol=1e-12)
        np.testing.assert_equal(profile['q'],0)
        self.assertEqual(profile['field'],0)
        for wave in [0,8,14]:self.assertGreaterEqual(model.eigenvalue(profile,wave),1-1e-10)

    def test_london_and_large_kappa_field_normalization(self):
        model=GL(128)
        self.assertAlmostEqual(model.solve(.01)['field'],math.sqrt(2)*.01,delta=5e-6)
        large=GL(128,1e4)
        self.assertAlmostEqual(large.solve(1/math.sqrt(3))['field'],math.sqrt(5)/3,delta=.002)

    def test_probe_preserves_stale_receipt_before_loading_seed(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['surface_grid_probe.py','stability.py','bcs_reference.py']:
                (target/name).write_bytes((Path(__file__).parent/'srf'/name).read_bytes())
            receipt=target/'surface_grid_probe_004.json'
            stale=b'{"old_schema":true,"status":"unfinished"}\n'
            receipt.write_bytes(stale)
            result=subprocess.run([sys.executable,str(target/'surface_grid_probe.py')],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('Existing receipt retained',result.stderr)
            self.assertEqual(receipt.read_bytes(),stale)

    def test_gradient_energy_and_natural_boundary(self):
        model=GL(32);rng=np.random.default_rng(4);v=rng.normal(size=model.s)
        energy=np.einsum('i,ij,j->',v,model.stiffness,v)
        self.assertAlmostEqual(energy,float(np.sum(np.diff(v)**2/model.h)),places=9)
        self.assertLess(np.max(np.abs(np.einsum('ij,j->i',model.stiffness,np.ones(model.s)))),1e-12)


if __name__=='__main__':unittest.main()
