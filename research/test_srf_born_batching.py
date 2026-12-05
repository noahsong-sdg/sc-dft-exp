"""Streaming angular characteristics preserves the common conserving vertex."""
from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0, str(Path(__file__).parent/'srf'))
from born_cell import frequency


class BornBatchingTests(unittest.TestCase):
    def test_batches_match_full_angles_with_impurity_feedback_and_phase(self):
        for gamma in [0., 3.]:
            for wave in [0., .5]:
                args = ([.8,.9,.95], [1.1,.7,.2], [.1,.3,.7], .31, gamma, wave, 8, 16)
                full = frequency(*args, angular_batch=64)
                for batch in [1, 8]:
                    with self.subTest(gamma=gamma, wave=wave, batch=batch):
                        streamed = frequency(*args, angular_batch=batch)
                        for key in ['mean','sigma','response','phase','jx','jy','current']:
                            np.testing.assert_allclose(streamed[key], full[key], atol=3e-11, rtol=3e-10)
                        self.assertAlmostEqual(streamed['flux_jump'], full['flux_jump'], delta=3e-12)

    def test_single_cell_empty_jump_array_and_invalid_batch(self):
        self.assertEqual(frequency([.8], [0.], [.1], .31, 1., angular_batch=1)['flux_jump'], 0.)
        for batch in [0, -1, 1.5]:
            with self.assertRaises(ValueError):
                frequency([.8], [0.], [.1], .31, 1., angular_batch=batch)


if __name__ == '__main__':
    unittest.main()
