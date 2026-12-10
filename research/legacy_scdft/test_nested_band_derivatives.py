import array
from itertools import product
import math
import unittest

from nested_band_derivatives import directional


class NestedBandDerivativeTests(unittest.TestCase):
    def fixture(self, n=8):
        points = list(product(range(n), repeat=3))
        modes = [((1, 0, 0), 0.7), ((0, 1, 1), -0.3), ((1, -1, 1), 0.2)]
        values = [1.3+sum(a*math.cos(2*math.pi*sum(m[i]*p[i]/n for i in range(3)))
                          for m, a in modes) for p in points]
        return dict(grid=n, bands=1, fractional_coordinates=points,
                    energies_ry=array.array('d', values)), list(range(n**3)), points, modes

    def test_every_point_mixed_direction_against_fourier_symbols(self):
        mesh, indices, points, modes = self.fixture()
        n = mesh['grid']; q = (0.31, -0.7, 0.23)
        for order in (2, 4):
            for p in points:
                velocity = 0.; shift = 0.
                for mode, amplitude in modes:
                    h = [2*math.pi*v/n for v in mode]
                    phase = sum(h[i]*p[i] for i in range(3))
                    symbol = [math.sin(v) if order == 2 else (8*math.sin(v)-math.sin(2*v))/6 for v in h]
                    velocity -= amplitude*math.sin(phase)*n*sum(q[i]*symbol[i] for i in range(3))/2
                    diagonal = sum(q[i]**2*2*n*n*(math.cos(h[i])-1) for i in range(3))
                    cross = sum(2*q[i]*q[j]*n*n*(math.cos(h[i]+h[j])-math.cos(h[i])-math.cos(h[j])+1)
                                for i in range(3) for j in range(i))
                    shift += amplitude*math.cos(phase)*(diagonal+cross)/8
                got = directional(mesh, indices, p, 0, q, order)
                self.assertAlmostEqual(got[0], velocity, delta=2e-14)
                self.assertAlmostEqual(got[1], shift, delta=4e-14)
                wrapped = tuple(p[i]+(i-1)*3*n for i in range(3))
                self.assertEqual(directional(mesh, indices, wrapped, 0, q, order), got)

    def test_zero_direction_scaling_and_stencil_curvature_invariant(self):
        mesh, indices, points, _ = self.fixture()
        for p in points[::17]:
            q = (.2, -.4, .8)
            v, c = directional(mesh, indices, p, 0, q)
            v2, c2 = directional(mesh, indices, p, 0, tuple(2*x for x in q))
            self.assertEqual((v2, c2), (2*v, 4*c))
            self.assertEqual(directional(mesh, indices, p, 0, (0., 0., 0.)), (0., 0.))
            self.assertEqual(directional(mesh, indices, p, 0, q, 4)[1], c)

    def test_stale_mesh_and_invalid_controls_rejected(self):
        mesh, indices, _, _ = self.fixture()
        for q, order in (((1, 0), 2), ((float('nan'), 0, 0), 2), ((1, 0, 0), 3)):
            with self.assertRaises(ValueError): directional(mesh, indices, (0, 0, 0), 0, q, order)
        for stale in (indices[:-1], [-1]*len(indices)):
            with self.assertRaises(ValueError): directional(mesh, stale, (0, 0, 0), 0, (1, 0, 0))
        changed = dict(mesh, grid=16)
        with self.assertRaises(ValueError): directional(changed, indices, (0, 0, 0), 0, (1, 0, 0))
