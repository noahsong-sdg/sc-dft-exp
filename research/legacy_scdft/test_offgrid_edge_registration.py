import unittest
from offgrid_edge_registration import neighbor,select_edge


class EdgeTests(unittest.TestCase):
    def test_axis_order_and_periodic_boundary(self):
        self.assertEqual([neighbor(1,a) for a in range(3)],[65,9,2])
        self.assertEqual([neighbor(512,a) for a in range(3)],[64,456,505])
        with self.assertRaises(ValueError):neighbor(0,0)

    def test_leverage_contrast_and_deterministic_tie(self):
        samples={1:(2.,1.,90),2:(4.,1.,91),9:(4.,1.,92)}
        chosen=select_edge(samples,0.)
        self.assertEqual(chosen[1:4],(1,1,9))
        self.assertEqual(select_edge(dict(reversed(list(samples.items()))),0.),chosen)
        samples[2]=(8.,2.,91)
        self.assertEqual(select_edge(samples,0.)[1:4],(1,2,2))

    def test_missing_adjacent_or_nonfinite_support_reject(self):
        for samples in ({1:(1.,1.,1)}, {1:(float('nan'),1.,1)}, {513:(1.,1.,1)}):
            with self.assertRaises(ValueError):select_edge(samples,0.)


if __name__=='__main__':unittest.main()
