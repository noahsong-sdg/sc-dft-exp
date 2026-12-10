import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from temperature_occupation_parent_v7 import preparation


class PreparationParentTests(unittest.TestCase):
    def test_changed_raw_or_unverified_publication_rejected_before_replay(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root/'occupation-preparation.json'
            raw.write_text('{}')
            from inverse_material_run import identity
            m = dict(output_root=str(root), schema='temperature-2K-streamed-occupation-preparation-v7',
                     created_after_execution=True, raw_preparation=identity(raw))
            r = dict(output_root=str(root), raw_preparation=identity(raw),
                     preparation_verified_for_candidate_trial=True, not_a_native_guard_receipt=True)
            mp, rp = root/'manifest.json', root/'result.json'
            mp.write_text(json.dumps(m))
            for mutation in ('stale', 'unverified'):
                with self.subTest(mutation=mutation), patch('temperature_occupation_parent_v7.replay') as replay:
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
                    ('temperature-2K-streamed-occupation-preparation-v6',57,58,'provenance'),
                    ('temperature-2K-streamed-occupation-preparation-v7',56,57,'Unregistered')):
                data=dict(temperature_kelvin=2,old_rank=oldrank,new_rank=newrank,guarded_native_seconds=0)
                raw.write_text(json.dumps(data))
                m=dict(data,output_root=str(root),schema=schema,created_after_execution=True,
                       raw_preparation=identity(raw))
                result=dict(data,output_root=str(root),raw_preparation=identity(raw),
                            preparation_verified_for_candidate_trial=True,not_a_native_guard_receipt=True)
                mp.write_text(json.dumps(m));rp.write_text(json.dumps(result))
                with self.subTest(schema=schema,rank=newrank),patch('temperature_occupation_parent_v7.check_pins') as pins:
                    with self.assertRaisesRegex(ValueError,error):preparation(mp,rp)
                    pins.assert_not_called()


    def test_complete_validation_parent_requires_full_rejection_and_sampled_nonrejection(self):
        from inverse_material_run import identity
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);raw=root/'occupation-preparation.json'
            data=dict(temperature_kelvin=2,old_rank=57,new_rank=58,guarded_native_seconds=0,
                      action_manifest='am',action_result='ar',candidate_manifest='cm',candidate_result='cr',qe_root='/qe')
            raw.write_text(json.dumps(data))
            m=dict(data,output_root=str(root),schema='temperature-2K-streamed-occupation-preparation-v7',
                   created_after_execution=True,raw_preparation=identity(raw))
            r=dict(data,output_root=str(root),raw_preparation=identity(raw),
                   preparation_verified_for_candidate_trial=True,not_a_native_guard_receipt=True)
            mp,rp=root/'manifest.json',root/'result.json'
            mp.write_text(json.dumps(m));rp.write_text(json.dumps(r))
            am=dict(candidate_manifest='cm',candidate_result='cr',qe_root='/qe')
            ar=dict(full_native_action_computed=True,qualification_left_prefix_preserved=True,
                    full_native_residual_verified=False,phase='full',validation_nonrejection=dict(candidate_rejected=False))
            for key,value in (('validation_nonrejection',{}),('validation_nonrejection',dict(candidate_rejected=True)),
                              ('full_native_residual_verified',True),('full_native_action_computed',False)):
                changed=dict(ar);changed[key]=value
                with self.subTest(key=key,value=value),patch('temperature_occupation_parent_v7.check_pins',return_value={}), \
                     patch('temperature_occupation_parent_v7.accepted',return_value=(am,changed,{})), \
                     patch('temperature_occupation_parent_v7.prior_preparation') as prior:
                    with self.assertRaisesRegex(ValueError,'accepted occupation action'):preparation(mp,rp)
                    prior.assert_not_called()

if __name__ == '__main__':
    unittest.main()
