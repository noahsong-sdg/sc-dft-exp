import json
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from offgrid_row_registration import register, select


class OffgridRowRegistrationTest(unittest.TestCase):
    def test_metadata_only_signed_energy_and_boundary_selection(self):
        xi=[-1.2,-.01,.8,.02,-.03,0.,.001]
        weights=[1.,2.,3.,1.,1.,1.,0.]
        cells=[1,1,1,8,8,8,8];bands=[7]*7
        self.assertEqual(select(xi,weights,cells,bands,1.),[0,1,2,3])
        # Scale energy and temperature inversely: same dimensionless controls.
        self.assertEqual(select([2*x for x in xi],weights,cells,bands,.5),[0,1,2,3])
        # Invalid negative integration weights cannot become reproduction rows.
        weights[1]=-1
        self.assertEqual(select(xi,weights,cells,bands,1.),[0,3,2,4])

    def test_missing_support_nonfinite_and_misaligned_metadata_reject(self):
        cases=[([],[],[],[],1.),([1.],[1.],[1],[7],1.),
               ([float('nan')],[1.],[1],[7],1.),([1.],[1.],[1],[7],0.),
               ([1.,2.],[1.],[1,1],[7,7],1.),([1.,2.],[1.,1.],[1,1],[6,6],1.)]
        for args in cases:
            with self.assertRaises(ValueError):select(*args)

    def test_stale_record_or_changed_saved_reference_cannot_register(self):
        dims=[4,4,4,100,10,50]
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);record=root/'record.json';dest=root/'new.json'
            (root/'run-manifest.json').write_text('{"files":[]}')
            (root/'proof.bin').write_bytes(b'changed persisted output')
            base=dict(terminal_guard_pass=True,complete_left_row_coverage=True,
                      manifest_sha256=hashlib.sha256((root/'run-manifest.json').read_bytes()).hexdigest(),
                      checkpoint=dict(dimensions=dims[:3],beta=1.,sha256={'proof.bin':'0'*64}),
                      full_candidate=dict(full_readback=dict(sha256={})))
            for extra in ({'complete_left_row_coverage':False},{},
                          {'checkpoint':dict(dimensions=[3,4,4],beta=1.)}):
                record.write_text(json.dumps(dict(base,**extra)))
                with patch('offgrid_row_registration.seed_context',return_value=(dims,1.,'context',[])):
                    with self.assertRaises(ValueError):register(root,record,dest)
                self.assertFalse(dest.exists())


if __name__=='__main__':unittest.main()
