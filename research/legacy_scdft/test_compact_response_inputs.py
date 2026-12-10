import math
from pathlib import Path
import struct
import tempfile
import unittest

from compact_defect_state import HEADER
from compact_response_inputs import load


class CompactResponseInputsTest(unittest.TestCase):
    def fixture(self, root):
        prepare=root/'prepare';prepare.mkdir()
        (prepare/'native-init.meta').write_text(
            'native-init-v1; arrays are native binary64/int32, Fortran order\n'
            '2 3 3 2 1 1 1\n0 1 1 1 1 1 1\nT\n')
        xi=[-.1,.1,0.,-.2,0.,.2];dk=[1.,2.,0.,3.,4.,5.]
        (prepare/'native-init.bin').write_bytes(struct.pack('<34d12i',
            *([-.1,.1,1.,1.]+xi+[0.]*6+dk+[0.]*12),*([1]*12)))
        state=root/'compact-state.bin'
        values=[.01,.02,.03,.04,.05]+[-.1,.1,-.2,0.,.2]+[1.,2.,3.,4.,5.]+[0.]*5+[1.]*5
        state.write_bytes(struct.pack('<25d',*values))
        meta=root/'compact-state.meta'
        meta.write_text(HEADER+'\n2 3 3 2\n78943.75\n'+('a'*64+'\n')*3)
        return state,prepare,values,meta

    def test_exact_active_mapping_and_padding_without_temperature_substitution(self):
        with tempfile.TemporaryDirectory() as folder:
            state,prepare,_,_=self.fixture(Path(folder));gap,report=load(state,prepare)
            self.assertEqual(list(gap),[.01,.02,0.,.03,.04,.05])
            self.assertEqual(report['beta'],78943.75)
            self.assertEqual(report['matched_active_states'],5)
            self.assertFalse(report['gap_interpolated'])
            self.assertTrue(report['accepted_provenance_required'])

    def test_changed_energy_or_weight_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            state,prepare,values,_=self.fixture(Path(folder))
            for index in (5,10):
                changed=values.copy();changed[index]=math.nextafter(changed[index],math.inf)
                state.write_bytes(struct.pack('<25d',*changed))
                with self.assertRaisesRegex(ValueError,'energy or quadrature'):load(state,prepare)

    def test_truncated_and_nonfinite_state_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            state,prepare,values,_=self.fixture(Path(folder))
            state.write_bytes(b'old')
            with self.assertRaises(ValueError):load(state,prepare)
            for index in (0,19,24):
                changed=values.copy();changed[index]=math.nan
                state.write_bytes(struct.pack('<25d',*changed))
                with self.assertRaises(ValueError):load(state,prepare)

    def test_stale_metadata_and_temperature_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            state,prepare,_,meta=self.fixture(Path(folder));original=meta.read_text()
            for text in (original.replace(HEADER,'old'),original.replace('78943.75','nan'),
                         original.replace('2 3 3 2','3 3 3 2'),original.replace('a'*64,'none')):
                meta.write_text(text)
                with self.assertRaises(ValueError):load(state,prepare)
