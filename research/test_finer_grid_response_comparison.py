import unittest
import array
from finer_grid_response_comparison import interpolate, curves, transfer


class GapTransferTest(unittest.TestCase):
    def test_exact_nodes_linear_affine_field_and_nearest(self):
        nodes=([-2.,0.,2.],[-3.,1.,5.])
        for x,g in zip(*nodes):
            for method in ('linear','nearest'):
                self.assertEqual(interpolate(nodes,x,method),(g,'exact'))
        self.assertEqual(interpolate(nodes,1.,'linear'),(3.,'interior'))
        self.assertEqual(interpolate(nodes,1.,'nearest'),(1.,'interior'))
        self.assertEqual(interpolate(nodes,1.5,'nearest'),(5.,'interior'))

    def test_extension_and_single_anchor_are_explicit(self):
        self.assertEqual(interpolate(([0.,1.],[2.,4.]),-1.,'linear'),(2.,'endpoint-extension'))
        self.assertEqual(interpolate(([0.,1.],[2.,4.]),2.,'linear'),(4.,'endpoint-extension'))
        self.assertEqual(interpolate(([0.],[3.]),1.,'linear'),(3.,'single-anchor-extension'))

    def test_cell_band_shift_mapping_and_padding(self):
        state=dict(xi=[0.,1.,0.,0.],kindx=[1,1,2,0],bindx=[6,6,7,0])
        field=curves([2,1,2],state,[2.,4.,8.,0.])
        self.assertTrue(all(isinstance(values,array.array) for pair in field.values() for values in pair))
        gap,flags=transfer(field,[2,1,2],state,'linear')
        self.assertEqual(list(gap),[2.,4.,8.,0.])
        self.assertEqual(flags,['exact','exact','exact','padding'])
        state['bindx'][2]=6
        with self.assertRaisesRegex(ValueError,'no gap curve'):
            transfer(field,[2,1,2],state,'linear')
