"""Independent characteristic/Born response checks for discrete dispersion."""
from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0, str(Path(__file__).parent/'srf'))
from born_cell import frequency
from cell_bloch_reference import gradient
from fourier_born_reference import response


class CellBlochReferenceTests(unittest.TestCase):
    def test_matches_full_specular_cell_response_clean_and_scattered(self):
        h = np.full(8, .125)
        wave = np.pi/sum(h)
        v = np.cos(wave*(np.cumsum(h)-h/2))
        for gamma in [0., 1.57]:
            r = frequency(np.full(8, .8), np.zeros(8), h, .31, gamma, 0., 8, 16)
            jac = -r['response'][0, :, :8].real
            local = np.dot(h, jac@np.ones(8))/sum(h)
            measured = np.dot(h*v, jac@v-local*v)/(wave**2*np.dot(h*v, v))
            self.assertAlmostEqual(gradient(.8, gamma, [.31], [1.], wave, .125),
                                   measured, delta=2e-12)

    def test_fine_cells_approach_independent_continuum_without_cancellation(self):
        gap, gamma, wave = .8, 1.57, .2
        zero = response(gap, 0., gamma, [.31], [1.], gap, 0., 0., 48, 48)[0, 0]
        continuum = (response(gap, 0., gamma, [.31], [1.], gap, wave, 0., 48, 48)[0, 0]-zero)/wave**2
        errors = [abs(gradient(gap, gamma, [.31], [1.], wave, h)-continuum)
                  for h in [.5, .125, .03125, 1e-7]]
        self.assertTrue(all(b < a for a, b in zip(errors, errors[1:])))
        self.assertLess(errors[-1], 2e-11)


if __name__ == '__main__':
    unittest.main()
