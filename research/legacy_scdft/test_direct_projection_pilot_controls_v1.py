"""Exercise streaming material controls against the actual native pass fixture."""
import array
import unittest

from direct_projection_pilot_controls_v1 import check
import test_direct_projection_native_v1 as native


class PilotControlsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        native.NativeDirectProjectionTest.setUpClass()

    @classmethod
    def tearDownClass(cls):
        native.NativeDirectProjectionTest.tearDownClass()

    def case(self, name):
        root, done = native.NativeDirectProjectionTest().case(name, stop=64, owned=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return root

    def check(self, root):
        return check(root, state=root/'state.bin', points=root/'points.bin',
                     left=65, right=67, rank=3)

    def mutate(self, path, index, value):
        with path.open('r+b') as stream:
            stream.seek(8*index)
            stream.write(array.array('d', [value]).tobytes())

    def test_native_partial_controls(self):
        report = self.check(self.case('stream-controls'))
        self.assertEqual(report['selected_g_controls'], 18)
        self.assertFalse(report['right_input_columns_complete'])
        self.assertFalse(report['full_space_norm_certified'])
        self.assertFalse(report['provenance_and_guard_checked'])

    def test_stale_and_unobserved_corruption(self):
        cases = [('direct-g.bin', 64*3, 1.),
                 ('direct-g.bin', 66*3+1, float('nan')),
                 ('direct-amax.bin', 20, 123.),
                 ('direct-column-square.bin', 70, 123.),
                 ('direct-summary.bin', 0, 123.),
                 ('direct-right-kernels.bin', 64, 1.),
                 ('direct-kernel-1.bin', 0, 123.),
                 ('direct-g.bin', 0, 123.)]
        for index, (name, offset, value) in enumerate(cases):
            with self.subTest(name=name, offset=offset):
                root = self.case(f'corrupt-{index}')
                self.mutate(root/name, offset, value)
                with self.assertRaises(ValueError):
                    self.check(root)
        root = self.case('stale-shape')
        with (root/'direct-g.bin').open('ab') as stream:
            stream.write(b'12345678')
        with self.assertRaises(ValueError):
            self.check(root)
