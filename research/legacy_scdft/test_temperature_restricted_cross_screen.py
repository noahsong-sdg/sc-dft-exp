"""Persisted-parent and layout boundaries; numerical formula tested independently."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import temperature_restricted_cross_screen as owner


class RestrictedCrossOwnerTest(unittest.TestCase):
    def test_unaccepted_parent_stops_before_factors(self):
        m=dict(counts=[66867,67940],rank=58,stopat=64,temperature_kelvin=2)
        with patch.object(owner,'accepted',return_value=(m,{},{})),patch.object(owner,'combined_parents') as parent:
            with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.analyze('m','r')
            parent.assert_not_called()

    def test_different_persisted_context_stops_before_factor_readback(self):
        m=dict(counts=[66867,67940],rank=58,stopat=64,temperature_kelvin=2,parent_manifest='pm',parent_result='pr',upath='original-u',source_commit='source',source_ci=dict(headSha='source',conclusion='success'))
        measured=dict(complete_H=False,complete_G=False,weighted_square_controls=4,
                      projections={k:dict(independent_coefficients=18,all_coefficients_compared=58*(66867+67940)) for k in ('h','g')})
        recorded=dict(independent_persisted_recheck=True,measured=measured,source_ci=m['source_ci'])
        with patch.object(owner,'accepted',return_value=(m,recorded,{})),patch.object(owner,'combined_parents',return_value=dict(upath='changed-u',pins={})),patch.object(owner,'vector') as read:
            with self.assertRaisesRegex(ValueError,'closure'):owner.analyze('m','r')
            read.assert_not_called()

    def test_fortran_layout_and_prefix(self):
        import array
        self.assertEqual(owner.matrix([1.,2.,3.,4.,5.,6.],2,3),[[1.,3.,5.],[2.,4.,6.]])
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'values';path.write_bytes(array.array('d',[1.,2.,3.,4.]).tobytes())
            self.assertEqual(owner.prefix(path,2).tolist(),[1.,2.])


if __name__=='__main__':unittest.main()
