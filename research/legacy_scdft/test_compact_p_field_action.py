"""Exact nonsymmetric saved-field controls, zero derivatives and stale matrices."""
import array
from fractions import Fraction as F
from pathlib import Path
import tempfile
import unittest

from compact_p_field_action import compare


class FieldActionTest(unittest.TestCase):
    def fixture(self, root):
        a = [[F(0), F(1, 4), F(-1, 5)], [F(1, 7), F(0), F(1, 9)],
             [F(-1, 3), F(1, 6), F(0)]]
        q = [[F(1), F(1, 3)], [F(1, 4), F(-1, 5)], [F(-1, 7), F(1)]]
        d = [F(0), F(1, 10**25), F(3, 5)]; field = [F(1, 8), F(-1, 6), F(1, 3)]
        image = [sum(x*y for x, y in zip(row, field)) for row in a]
        p = [[sum(q[i][r]*d[i]*a[i][j] for i in range(3)) for j in range(3)] for r in range(2)]
        qp = root/'q.bin'; pp = root/'p.bin'
        with qp.open('wb') as stream:array.array('d', (float(q[i][r]) for r in range(2) for i in range(3))).tofile(stream)
        with pp.open('wb') as stream:array.array('d', (float(p[r][j]) for j in range(3) for r in range(2))).tofile(stream)
        return qp, pp, list(map(float, d)), list(map(float, field)), list(map(float, image)), p

    def test_exact_action_survives_zero_and_tiny_D_without_division(self):
        with tempfile.TemporaryDirectory() as directory:
            qp, pp, d, field, image, p = self.fixture(Path(directory))
            result = compare(qp, pp, d, field, image, 2)
            self.assertEqual(result['controls'], 2); self.assertFalse(result['field_divided_by_D'])
            self.assertLessEqual(result['max_error_over_bound'], 1.)
            for actual, row in zip(result['left_P_field'], p):
                exact = sum(x*F(y) for x, y in zip(row, field))
                self.assertAlmostEqual(actual, float(exact), delta=1e-17)
            self.assertFalse(result['full_space_norm_measured'])

    def test_wrong_shape_corrupted_P_wrong_image_and_vacuous_input_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            qp, pp, d, field, image, _ = self.fixture(Path(directory)); original = pp.read_bytes()
            with pp.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError, 'mismatch'):compare(qp, pp, d, field, image, 2)
            pp.write_bytes(original)
            with self.assertRaisesRegex(ValueError, 'mismatch'):compare(qp, pp, d, field, [-x for x in image], 2)
            with self.assertRaisesRegex(ValueError, 'nontrivial'):compare(qp, pp, d, [0.]*3, image, 2)
            pp.write_bytes(original[:-1])
            with self.assertRaisesRegex(ValueError, 'Stale'):compare(qp, pp, d, field, image, 2)
