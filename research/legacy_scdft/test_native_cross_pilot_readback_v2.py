import array
import shutil
from pathlib import Path
import tempfile
import unittest
import test_cross_projection_native_pass_v2 as fixture
from native_cross_pilot_readback_v2 import check
from block_factor_readback import vector
from thermal_weight_enclosure import weight_interval


class NativeCrossReadbackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name)
        f = fixture.NativeCrossWeightsTest()
        compact, result, _, _, cp = f.fixture(cls.base)
        cls.native, done = f.run_pass(cls.base, compact, result, cp, 'native', 64)
        if done.returncode:raise AssertionError(done.stderr)
        cls.state = compact/'compact-state.bin'; cls.identities = ['a'*64, result['padded_candidate_sha256'], 'b'*64]
        state=vector(cls.state,660);cls.weights=cls.base/'weights.bin'
        pairs=array.array('d',(v for j in range(132) for v in weight_interval(state[132+j],state[264+j],1.25)))
        cls.weights.write_bytes(pairs.tobytes())
        cls.reference = cls.base/'reference'; cls.reference.mkdir()
        for label in ('h', 'g'):shutil.copy2(cls.native/f'cross-{label}.bin', cls.reference/f'combined-{label}.bin')
        (cls.reference/'combined-raw.bin').write_bytes((cls.native/'cross-summary.bin').read_bytes()[:16])
        cls.kernels = []
        for i in (1, 2):
            p = cls.reference/f'kernel-{i}.bin'; shutil.copy2(cls.native/f'cross-kernel-{i}.bin', p); cls.kernels.append(p)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def setUp(self):
        self.root = self.base/self._testMethodName; shutil.copytree(self.native, self.root)

    def read(self):
        return check(self.root, self.reference, self.state, self.kernels, [65, 67], 3, 1.25, 'c'*64, self.identities, self.weights)

    def test_actual_native_pilot_streamed_maxima_and_all_coefficient_checks(self):
        r = self.read()
        self.assertEqual(r['native_weight_error_bound']['all_native_weights_compared'],132)
        self.assertEqual(r['all_h_coefficients_bitwise_equal'], 396)
        self.assertEqual(r['all_g_coefficients_bitwise_equal'], 396)
        self.assertEqual(r['all_input_maxima_reconstructed'], 132)
        self.assertLessEqual(r['weighted_square_max_error_over_bound'], 1.)
        self.assertFalse(r['complete_H']); self.assertFalse(r['complete_G']); self.assertFalse(r['outward_certified'])

    def test_changed_payload_shape_kernel_summary_and_old_metadata_rejected(self):
        for name in ('cross-h.bin', 'cross-g.bin', 'cross-amax.bin', 'cross-summary.bin', 'cross-kernel-1.bin'):
            path = self.root/name; before = path.read_bytes()
            path.write_bytes(bytes([before[0]^1])+before[1:])
            with self.subTest(name=name), self.assertRaises(ValueError):self.read()
            path.write_bytes(before)
        path = self.root/'cross-g.bin'; before = path.read_bytes(); path.write_bytes(before[:-8])
        with self.assertRaises(ValueError):self.read()
        path.write_bytes(before)
        path = self.root/'cross-checkpoint.meta'; before = path.read_text(); lines = before.splitlines(); lines[2] = '65 67 3 32'; path.write_text('\n'.join(lines)+'\n')
        with self.assertRaises(ValueError):self.read()
        path.write_text(before)
        path = self.root/'cross-progress.txt'; path.write_text('32 65 0 0\n64 65 -1 0\n')
        with self.assertRaises(ValueError):self.read()

    def test_changed_or_old_weight_payload_and_v1_checkpoint_rejected(self):
        path=self.root/'cross-weights.bin';before=path.read_bytes()
        path.write_bytes(array.array('d',[-1.]).tobytes()+before[8:])
        with self.assertRaises(ValueError):self.read()
        path.write_bytes(before[:-8])
        with self.assertRaises(ValueError):self.read()
        path.write_bytes(before)
        meta=self.root/'cross-checkpoint.meta'
        meta.write_text(meta.read_text().replace('checkpoint-v2','checkpoint-v1'))
        with self.assertRaises(ValueError):self.read()


if __name__ == '__main__':unittest.main()
