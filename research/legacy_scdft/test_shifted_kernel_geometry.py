import array
from pathlib import Path
import tempfile
import unittest

from shifted_kernel_geometry import compare, reference, source

I=((1,0,0),(0,1,0),(0,0,1))
INV=((-1,0,0),(0,-1,0),(0,0,-1))


class ShiftedKernelGeometryTest(unittest.TestCase):
    def test_literal_two_grid_indices_and_periodic_transfers(self):
        c,v,p=reference(2,[I,INV],[(1,1,1)],False)
        self.assertEqual(list(c),[2]*8)
        # At left cell0, identity maps right0; inversion maps right(1,1,1).
        self.assertEqual(list(v[:4]),[1,1,8,1])
        self.assertEqual(sum(p),16)
        self.assertEqual(p.count(0),48)
        self.assertEqual(reference(2,[I,INV],[(5,-3,9)],False),(c,v,p))
        ct,_,pt=reference(2,[I,INV],[(1,1,1)],True)
        self.assertEqual(list(ct),[4]*8)
        self.assertEqual(list(pt),[2*x for x in p])

    def test_shift_boundary_and_invalid_context(self):
        shear=((1,1,0),(0,1,0),(0,0,1))
        c,_,_=reference(2,[I,shear],[(1,1,1)],False)
        self.assertEqual(list(c),[1]*8)  # Shear does not preserve odd endpoints.
        for n,r,q,tr in ((1,[I],[(1,1,1)],False),(2,[I],[(0,1,1)],False),
                         (2,[I],[(1.,1,1)],False),(2,[I],[(1,1,1)],1)):
            with self.assertRaises(ValueError):reference(n,r,q,tr)
        with self.assertRaises(ValueError):source(b'changed native source')

    def test_replay_detects_truncation_and_wrong_partner(self):
        c,v,_=reference(2,[I,INV],[(1,1,1)],False)
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'geometry.bin';p.write_bytes((c+v).tobytes())
            self.assertTrue(compare(p,2,[I,INV],[(1,1,1)],False)['native_indices_exact'])
            v[0]=2;p.write_bytes((c+v).tobytes())
            with self.assertRaises(ValueError):compare(p,2,[I,INV],[(1,1,1)],False)
            p.write_bytes(array.array('i',[1]).tobytes())
            with self.assertRaises(ValueError):compare(p,2,[I,INV],[(1,1,1)],False)


if __name__=='__main__':unittest.main()
