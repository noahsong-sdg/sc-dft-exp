"""Owner field/state/normalization boundaries; native receipts are isolated."""
import array
import json
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_complete_p_action as owner
from temperature_inverse_inputs import derivative


class CompletePFieldOwnerTest(unittest.TestCase):
    def fixture(self, root, padding=False):
        compact = root/'compact'; compact.mkdir(); native = root/'native'; native.mkdir()
        left = 2 if padding else 3
        checkpoint = native/f'full/checkpoint-{left:06d}'; checkpoint.mkdir(parents=True)
        active = [0, 1, 3, 4, 5] if padding else list(range(6))
        beta = 1.25; n = len(active); rank = 2
        data = dict(counts=[left, 3, 3, 100, 512, 26, 32768], rank=rank, beta=beta,
                    xi=array.array('d', [0., .125, .25, -.125, .5, 0.]),
                    gap=array.array('d', [.125, .25, .125, .25, .125, .25]),
                    dk=array.array('d', [.5]*6), z=array.array('d', [.125, .25, .5, .125, .25, .5]),
                    operator_sha256='a'*64, action_context_sha256='b'*64)
        data['diagonal'] = array.array('d', (derivative(x, gap, beta) for x, gap in zip(data['xi'], data['gap'])))
        if padding:
            for key in ('xi', 'gap', 'dk', 'diagonal'):data[key][2] = 0.
        field = [owner.occupation(data['xi'][i], data['gap'][i], beta) for i in active]
        a = [[0. if (i < left) == (j < left) else ((3*i+7*j)%11-5)/32 for j in range(n)] for i in range(n)]
        image = [math.fsum(x*y for x, y in zip(row, field)) for row in a]
        saved = array.array('d', [0.]*6)
        for j, i in enumerate(active):saved[i] = -image[j]*(1+data['z'][i])
        q = [[((3*i+5*r)%7-3)/8 for r in range(rank)] for i in range(n)]
        p = [[math.fsum(q[i][r]*data['diagonal'][active[i]]*a[i][j] for i in range(n)) for j in range(n)] for r in range(rank)]
        with (compact/'compact-q.bin').open('wb') as stream:
            array.array('d', (q[i][r] for r in range(rank) for i in range(n))).tofile(stream)
        with (compact/'compact-state.bin').open('wb') as stream:
            for key in ('gap', 'xi', 'dk', 'z', 'diagonal'):
                array.array('d', (data[key][i] for i in active)).tofile(stream)
        run = root/'complete'; run.mkdir()
        with (run/'compact-p.bin').open('wb') as stream:
            array.array('d', (p[r][j] for j in range(n) for r in range(rank))).tofile(stream)
        with (checkpoint/'linear-image-checkpoint.bin').open('wb') as stream:saved.tofile(stream)
        (checkpoint/'linear-image-checkpoint.meta').write_text('isolated native checkpoint contract')
        fullmp = root/'full.json'; fullmp.write_text(json.dumps(dict(cwd=str(native))))
        fullrp = root/'full-result.json'; fullrp.write_text('{}')
        inverse = root/'inverse.json'; inverse.write_text(json.dumps(dict(cwd=str(compact), source_manifest=str(fullmp), source_result=str(fullrp))))
        build = root/'build.json'; build.write_text(json.dumps(dict(inverse_manifest=str(inverse))))
        pilot = root/'pilot.json'; pilot.write_text(json.dumps(dict(build_manifest=str(build))))
        pins = {str(p):identity(p) for p in root.rglob('*') if p.is_file()}; data['pins'] = pins
        m = dict(cwd=str(run), files=list(pins.values()), predecessor_manifest=str(pilot),
                 counts=[left, 3, 3, rank], temperature_kelvin=2)
        mp = root/'complete.json'; mp.write_text(json.dumps(m))
        replay = dict(complete_P=True, independent_full_P_action_controls_passed=False,
                      outputs={'compact-p.bin':identity(run/'compact-p.bin')})
        rp = root/'complete-result.json'; rp.write_text(json.dumps(replay))
        return mp, rp, replay, data, saved

    def test_saved_raw_image_is_once_normalized_and_matched_state_is_required(self):
        with tempfile.TemporaryDirectory() as directory:
            mp, rp, replay, data, saved = self.fixture(Path(directory), padding=True)
            with patch.object(owner, 'complete_readback', return_value=replay), \
                 patch.object(owner, 'load', return_value=data), patch.object(owner, 'checkpoint', return_value=saved):
                result = owner.analyze(mp, rp)
                self.assertTrue(result['independent_full_P_action_controls_passed'])
                self.assertEqual(result['checked_input_fields'], 1); self.assertEqual(result['controls'], 2)
                self.assertFalse(result['held_out_direction_claimed'])
                self.assertEqual(result['active_states'], 5)
                self.assertFalse(result['field_divided_by_D']); self.assertFalse(result['physical_response_verified'])
                self.assertLessEqual(result['max_error_over_bound'], 1.)
                data['diagonal'][0] += .25
                with self.assertRaisesRegex(ValueError, 'occupation/derivative state'):owner.analyze(mp, rp)

    def test_stale_result_wrong_counts_and_wrong_native_image_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            mp, rp, replay, data, saved = self.fixture(Path(directory))
            with patch.object(owner, 'complete_readback', return_value=replay), patch.object(owner, 'load', return_value=data):
                rp.write_text(json.dumps(dict(replay, complete_P=False)))
                with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.analyze(mp, rp)
                rp.write_text(json.dumps(replay)); original = mp.read_text(); m = json.loads(original)
                m['counts'][-1] = 3; mp.write_text(json.dumps(m))
                with self.assertRaisesRegex(ValueError, 'input closure'):owner.analyze(mp, rp)
                mp.write_text(original)
                with patch.object(owner, 'checkpoint', return_value=[-x for x in saved]):
                    with self.assertRaisesRegex(ValueError, 'field-action mismatch'):owner.analyze(mp, rp)
