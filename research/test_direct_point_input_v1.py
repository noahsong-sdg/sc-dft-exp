"""Input-owner identity checks, including stale same-size factor layouts."""
import array
import json
from pathlib import Path
import tempfile
import unittest

from direct_point_input_v1 import identity, prepare


class DirectPointInputOwnerTest(unittest.TestCase):
    def fixture(self, root):
        points = root/'points.bin'
        # direction-fast (rank2,n5), unequal entries in each direction/state.
        points.write_bytes(array.array('d', range(1, 11)).tobytes())
        state = root/'state.bin'; state.write_bytes(array.array('d', [0.]*25).tobytes())
        parent = root/'parent.json'
        result = dict(points=identity(points), counts=[2, 3], directions=2, states=5,
                      full_state_coverage=True, complete_global_point_and_error_maxima=True,
                      blocks=[dict(side=1, states=2, point_maxima=[3., 4.],
                                   formation_error_maxima=[2.**-50, 2.**-51]),
                              dict(side=2, states=3, point_maxima=[9., 10.],
                                   formation_error_maxima=[2.**-49, 2.**-50])])
        parent.write_text(json.dumps(result))
        return dict(parent=identity(parent), state=identity(state), counts=[2, 3, 3],
                    beta=1.25, identities=[c*64 for c in 'abc'], stopat=2)

    def test_fresh_protocol_preserves_all_nonzero_errors_and_pins(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); kwargs = self.fixture(root)
            run = root/'run'; run.mkdir()
            result = prepare(run, **kwargs)
            lines = (run/'direct-point-input.in').read_text().splitlines()
            self.assertEqual(lines[1:7], ['2 3 3 2', '1.25', *kwargs['identities'], result['fingerprint']])
            values = array.array('d'); values.frombytes((run/'direct-basis-bounds.bin').read_bytes())
            self.assertEqual(values.tolist(), [3., 4., 9., 10., 2.**-50, 2.**-51, 2.**-49, 2.**-50])
            for pin in result['pins']:
                self.assertEqual(identity(pin['path']), pin)
            self.assertFalse(result['material_run_admitted'])
            with self.assertRaises(ValueError):
                prepare(run, **kwargs)

    def test_same_size_reordered_points_changed_state_or_parent_rejected_before_output(self):
        for target in ('points.bin', 'state.bin', 'parent.json'):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as directory:
                root = Path(directory); kwargs = self.fixture(root)
                path = root/target; data = path.read_bytes()
                if target == 'points.bin':
                    values = array.array('d'); values.frombytes(data)
                    path.write_bytes(array.array('d', values[::2]+values[1::2]).tobytes())
                elif target == 'state.bin':
                    path.write_bytes(array.array('d', [1.]+[0.]*24).tobytes())
                else:
                    path.write_bytes(data.replace(b'1,', b'2,', 1))
                self.assertEqual(path.stat().st_size, len(data))
                run = root/'run'; run.mkdir()
                with self.assertRaises(ValueError):
                    prepare(run, **kwargs)
                self.assertEqual(list(run.iterdir()), [])

    def test_missing_errors_partial_parent_stale_counts_and_invalid_context_rejected(self):
        changes = [lambda r: r.pop('complete_global_point_and_error_maxima'),
                   lambda r: r.__setitem__('full_state_coverage', False),
                   lambda r: r.__setitem__('counts', [3, 2]),
                   lambda r: r.__setitem__('directions', 65),
                   lambda r: r['blocks'][0].pop('formation_error_maxima'),
                   lambda r: r['blocks'][1]['formation_error_maxima'].__setitem__(0, -1.),
                   lambda r: r['blocks'][1]['point_maxima'].__setitem__(0, float('nan'))]
        for change in changes:
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory); kwargs = self.fixture(root)
                p = root/'parent.json'; result = json.loads(p.read_text()); change(result)
                p.write_text(json.dumps(result)); kwargs['parent'] = identity(p)
                run = root/'run'; run.mkdir()
                with self.assertRaises(ValueError):
                    prepare(run, **kwargs)
                self.assertEqual(list(run.iterdir()), [])
        for key, value in [('counts', [True, 3, 3]), ('stopat', True), ('beta', False),
                           ('beta', float('inf')), ('identities', ['a'*64]*2)]:
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory); kwargs = self.fixture(root); kwargs[key] = value
                run = root/'run'; run.mkdir()
                with self.assertRaises(ValueError):
                    prepare(run, **kwargs)
                self.assertEqual(list(run.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
