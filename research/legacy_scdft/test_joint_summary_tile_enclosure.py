"""Factored exact formula must match the established scalar oracle endpoints."""
import math
import random
import unittest

from contraction_summary_enclosure import dot_interval,square_sum_interval
from stored_kernel_normalization_error import entry_error
from joint_summary_tile_enclosure import coefficients,enclose,LABELS


class SummaryTileTest(unittest.TestCase):
    def test_factored_formula_matches_scalar_oracle_all_endpoints(self):
        rng=random.Random(58)
        for count in (1,7,67940):
            rank,width=3,5
            centers={k:[[rng.uniform(-1,1) for _ in range(width)] for _ in range(rank)] for k in LABELS}
            maxima=[rng.random() for _ in range(width)];squares=[count*x*x/2 for x in maxima]
            fm={k:[rng.random() for _ in range(rank)] for k in LABELS}
            fe={k:[0. if k=='g' else rng.random()*1e-15 for _ in range(rank)] for k in LABELS}
            result=enclose(*(centers[k] for k in LABELS),maxima,squares,count=count,denominator_min=.5,
                weight_relative_error=4e-16,factor_maxima=fm,factor_errors=fe)
            for j in range(width):
                error=entry_error(maxima[j],.5,4e-16)
                self.assertEqual(result['column_square_intervals'][j],square_sum_interval(squares[j],count,maxima[j],error))
                for label in LABELS:
                    for i in range(rank):
                        self.assertEqual(result['projections'][label][i][j],
                            dot_interval(centers[label][i][j],count,fm[label][i],maxima[j],fe[label][i],error))
            self.assertTrue(result['raw_P_without_W0']);self.assertFalse(result['physical_response_verified'])

    def test_zero_subnormal_and_signed_centers(self):
        tiny=math.ulp(0.);a=[[0.,-tiny,tiny]];fm={k:[tiny] for k in LABELS};fe={k:[0.] for k in LABELS}
        result=enclose(a,a,a,[0.,tiny,tiny],[0.,0.,0.],count=2,denominator_min=1.,
            weight_relative_error=0.,factor_maxima=fm,factor_errors=fe)
        for j,value in enumerate(a[0]):
            error=result['A_formation_errors'][j]
            self.assertEqual(result['projections']['h'][0][j],dot_interval(value,2,tiny,[0.,tiny,tiny][j],0.,error))

    def test_missing_error_wrong_shape_and_invalid_premises(self):
        a=[[1.]];fm={k:[1.] for k in LABELS};fe={k:[0.] for k in LABELS}
        args=dict(count=2,denominator_min=1.,weight_relative_error=0.,factor_maxima=fm,factor_errors=fe)
        for key,value in (('count',True),('count',0),('denominator_min',0.),('weight_relative_error',1.),
                          ('factor_errors',{}),('factor_maxima',{'h':[1.]})):
            with self.assertRaises(ValueError):enclose(a,a,a,[1.],[1.],**{**args,key:value})
        for value in ([],[[1.,2.]],[[math.nan]]):
            with self.assertRaises(ValueError):enclose(value,a,a,[1.],[1.],**args)
        for error in (-1.,math.inf,True):
            with self.assertRaises(ValueError):coefficients(2,[1.],[error])


if __name__=='__main__':unittest.main()
