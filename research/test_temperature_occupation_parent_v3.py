import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from temperature_occupation_parent_v3 import preparation


class PreparationParentTests(unittest.TestCase):
    def test_changed_raw_or_unverified_publication_rejected_before_replay(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root/'occupation-preparation.json'
            raw.write_text('{}')
            from inverse_material_run import identity
            m = dict(output_root=str(root), schema='temperature-2K-streamed-occupation-preparation-v3',
                     created_after_execution=True, raw_preparation=identity(raw))
            r = dict(output_root=str(root), raw_preparation=identity(raw),
                     preparation_verified_for_candidate_trial=True, not_a_native_guard_receipt=True)
            mp, rp = root/'manifest.json', root/'result.json'
            mp.write_text(json.dumps(m))
            for mutation in ('stale', 'unverified'):
                with self.subTest(mutation=mutation), patch('temperature_occupation_parent_v3.replay') as replay:
                    if mutation == 'stale':
                        raw.write_text('{"stale":true}')
                    else:
                        raw.write_text('{}')
                        r['preparation_verified_for_candidate_trial'] = False
                    rp.write_text(json.dumps(r))
                    with self.assertRaisesRegex(ValueError, 'provenance'):
                        preparation(mp, rp)
                    replay.assert_not_called()


    def test_old_generation_or_rank_rejected_before_pin_replay(self):
        from inverse_material_run import identity
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);raw=root/'occupation-preparation.json'
            mp,rp=root/'manifest.json',root/'result.json'
            for schema,oldrank,newrank,error in (
                    ('temperature-2K-streamed-occupation-preparation-v2',53,54,'provenance'),
                    ('temperature-2K-streamed-occupation-preparation-v3',52,53,'Unregistered')):
                data=dict(temperature_kelvin=2,old_rank=oldrank,new_rank=newrank,guarded_native_seconds=0)
                raw.write_text(json.dumps(data))
                m=dict(data,output_root=str(root),schema=schema,created_after_execution=True,
                       raw_preparation=identity(raw))
                result=dict(data,output_root=str(root),raw_preparation=identity(raw),
                            preparation_verified_for_candidate_trial=True,not_a_native_guard_receipt=True)
                mp.write_text(json.dumps(m));rp.write_text(json.dumps(result))
                with self.subTest(schema=schema,rank=newrank),patch('temperature_occupation_parent_v3.check_pins') as pins:
                    with self.assertRaisesRegex(ValueError,error):preparation(mp,rp)
                    pins.assert_not_called()


if __name__ == '__main__':
    unittest.main()
