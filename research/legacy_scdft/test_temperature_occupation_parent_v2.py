import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from temperature_occupation_parent_v2 import preparation


class PreparationParentTests(unittest.TestCase):
    def test_changed_raw_or_unverified_publication_rejected_before_replay(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root/'occupation-preparation.json'
            raw.write_text('{}')
            from inverse_material_run import identity
            m = dict(output_root=str(root), schema='temperature-2K-streamed-occupation-preparation-v2',
                     created_after_execution=True, raw_preparation=identity(raw))
            r = dict(output_root=str(root), raw_preparation=identity(raw),
                     preparation_verified_for_candidate_trial=True, not_a_native_guard_receipt=True)
            mp, rp = root/'manifest.json', root/'result.json'
            mp.write_text(json.dumps(m))
            for mutation in ('stale', 'unverified'):
                with self.subTest(mutation=mutation), patch('temperature_occupation_parent_v2.replay') as replay:
                    if mutation == 'stale':
                        raw.write_text('{"stale":true}')
                    else:
                        raw.write_text('{}')
                        r['preparation_verified_for_candidate_trial'] = False
                    rp.write_text(json.dumps(r))
                    with self.assertRaisesRegex(ValueError, 'provenance'):
                        preparation(mp, rp)
                    replay.assert_not_called()


if __name__ == '__main__':
    unittest.main()
