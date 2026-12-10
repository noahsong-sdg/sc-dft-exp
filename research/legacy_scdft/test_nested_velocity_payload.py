import array
from itertools import product
import math
from pathlib import Path
import tempfile
import unittest

from nested_band_derivatives import directional
from nested_velocity_payload import values, write


class NestedVelocityPayloadTests(unittest.TestCase):
    def mesh(self,n):
        points=list(product(range(n),repeat=3))
        modes=((1,0,1),(0,1,-1))
        energies=array.array('d',(b+sum(math.cos(2*math.pi*sum(m[i]*p[i]/n for i in range(3))) for m in modes)
                                  for p in points for b in range(2)))
        return dict(grid=n,bands=2,fractional_coordinates=points,energies_ry=energies),list(range(n**3)),modes

    def test_same_grid_matches_qualified_general_stencil(self):
        mesh,indices,_=self.mesh(4);q=(.3,-.7,.2)
        actual=values(mesh,indices,4,q)
        for j,p in enumerate(product(range(4),repeat=3)):
            for b in range(2):
                self.assertAlmostEqual(actual[2*j+b],directional(mesh,indices,p,b,q,4)[0],delta=2e-15)

    def test_nested_nodes_and_fine_step_match_independent_fourier_symbol(self):
        mesh,indices,modes=self.mesh(8);q=(.31,-.7,.23)
        actual=values(mesh,indices,4,q)
        for j,p in enumerate(product(range(4),repeat=3)):
            expected=0.
            for m in modes:
                phase=2*math.pi*sum(m[i]*p[i]/4 for i in range(3))
                h=[2*math.pi*v/8 for v in m]
                expected-=math.sin(phase)*8/2*sum(q[i]*(8*math.sin(h[i])-math.sin(2*h[i]))/6 for i in range(3))
            for b in range(2):self.assertAlmostEqual(actual[2*j+b],expected,delta=4e-15)

    def test_written_order_freshness_and_stale_mesh(self):
        mesh,indices,_=self.mesh(4);q=(1e-12,0.,0.)
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);size=write(root,mesh,indices,4,q)
            self.assertEqual(size,2*4**3*8)
            self.assertEqual((root/'nested-velocity.bin').read_bytes(),values(mesh,indices,4,q).tobytes())
            self.assertEqual((root/'nested-velocity.in').read_text(),'nested-velocity-v1\n4 2 4 4\n1e-12 0.0 0.0\n')
            with self.assertRaisesRegex(ValueError,'Fresh'):write(root,mesh,indices,4,q)
        for coarse,direction in ((3,q),(8,q),(0,q),(4,(0.,0.,0.)),(4,(float('nan'),0.,0.))):
            with self.assertRaises(ValueError):values(mesh,indices,coarse,direction)
        with self.assertRaises(ValueError):values(mesh,indices[:-1],4,q)
