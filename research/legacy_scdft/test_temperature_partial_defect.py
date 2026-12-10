"""Exact nonsymmetric identity and native saved-column orientation controls."""
import array
from fractions import Fraction as F
import math
from pathlib import Path
import shutil
import tempfile
import unittest

import temperature_partial_defect as diagnostic
import test_compact_derivative_tail_v2 as native
import test_compact_p_native_pass as first


def product(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


class PartialDefectTest(unittest.TestCase):
    def test_streamed_envelope_selects_largest_rows_on_both_sides_and_rejects_nonfinite(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'u.bin'
            with path.open('wb') as stream:array.array('d', range(1, 21)).tofile(stream)
            self.assertEqual(diagnostic.envelope_rows(path, 20, 10, [[2.]], [.5]),
                             list(range(2, 10))+list(range(12, 20)))
            with path.open('r+b') as stream:array.array('d', [math.nan]).tofile(stream)
            with self.assertRaisesRegex(ValueError, 'Nonfinite'):diagnostic.envelope_rows(path, 20, 10, [[2.]], [.5])

    def test_exact_full_identity_including_same_side_blocks_and_nonsymmetric_W(self):
        a = [[F(0), F(0), F(1, 5), F(-1, 10)], [F(0), F(0), F(1, 7), F(1, 6)],
             [F(1, 4), F(1, 8), F(0), F(0)], [F(-1, 9), F(1, 10), F(0), F(0)]]
        q = [[F(1), F(0)], [F(0), F(0)], [F(0), F(1)], [F(0), F(0)]]
        u = product(a, q); d = [F(4, 5), F(7, 10), F(3, 5), F(1, 2)]
        # Chosen W need not be an exact inverse. Nonsymmetry detects transpose errors.
        w = [[F(3, 2), F(1, 8)], [F(-1, 7), F(5, 4)]]
        qtd = [[q[j][k]*d[j] for j in range(4)] for k in range(2)]
        p = product(qtd, a)
        b = product(product(u, w), qtd)
        b = [[b[i][j]+F(i == j) for j in range(4)] for i in range(4)]
        jacobian = [[F(i == j)-a[i][j]*d[j] for j in range(4)] for i in range(4)]
        bj = product(b, jacobian)
        exact = [[F(i == j)-bj[i][j] for j in range(2)] for i in range(4)]
        observed = diagnostic.evaluate([[float(x) for x in q[j]] for j in range(2)],
            [[float(p[k][j]) for k in range(2)] for j in range(2)],
            [[float(x) for x in row] for row in w], list(map(float, d[:2])),
            [[float(x) for x in row] for row in u], [[float(x) for x in row[:2]] for row in a])
        for row, expected in zip(observed['entries'], exact):
            for x, y in zip(row, expected):self.assertAlmostEqual(x, float(y), delta=3e-16)
        self.assertNotEqual(exact[0][0], 0)
        self.assertLessEqual(observed['max_partial_absolute_row_sum'],
            max(float(sum(abs(F(i == j)-bj[i][j]) for j in range(4))) for i in range(4))+1e-15)
        with self.assertRaisesRegex(ValueError, 'dimensions/values'):
            diagnostic.evaluate([[0.]], [[0.]], [[1.]], [-1.], [[1.]], [[0.]])

    def test_native_complete_columns_and_kernel_orientation_ignore_partial_RIGHT_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result = native.CompactDerivativeTailTest().prepare(base)
            native.CompactDerivativeTailTest().compile(base, 'compact_p_native_pass_v3.f90', 'controlled.x')
            replacement = base/'replacement.x'; shutil.copy2(base/'controlled.x', replacement); replacement.replace(base/'pass.x')
            root, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'pilot', 0, 64, mode='qualify')
            self.assertEqual(done.returncode, 0, done.stderr)
            observed = diagnostic.selected(compact, root, [65, 67, 67, 3], result['beta'])
            def read(name, count):
                with (compact/name).open('rb') as stream:
                    values = array.array('d'); values.fromfile(stream, count); return values
            fields = read('compact-state.bin', 132*5); q = read('compact-q.bin', 132*3)
            u = read('compact-u.bin', 132*3)
            d, z, xi, dk = fields[528:660], fields[396:528], fields[132:264], fields[264:396]
            weights = [k/2*(result['beta']/2 if x == 0 else math.tanh(result['beta']*abs(x)/2)/abs(x)) for x, k in zip(xi, dk)]
            for index, entries in zip(observed['selected_row_indices_1based'], observed['entries']):
                i = index-1
                for j, entry in enumerate(entries):
                    # Known synthetic A10, independently indexed instead of reading saved tiles.
                    pj = [math.fsum(q[r*132+65+t]*d[65+t]*
                          (-((17*(t+1)+5*(j+1))%29-14)/32*weights[j]/(1+z[65+t]))
                          for t in range(67)) for r in range(3)]
                    aij = 0. if i < 65 else -((17*(i-64)+5*(j+1))%29-14)/32*weights[j]/(1+z[i])
                    expected = (aij+math.fsum(u[r*132+i]*(pj[r]-q[r*132+j]) for r in range(3)))*d[j]
                    self.assertAlmostEqual(entry, expected, delta=1e-13)
            self.assertFalse(observed['partial_RIGHT_columns_used'])
            with (root/'compact-p.bin').open('r+b') as stream:
                stream.seek(65*3*8); array.array('d', [123.]*(67*3)).tofile(stream)
            self.assertEqual(observed, diagnostic.selected(compact, root, [65, 67, 67, 3], result['beta']))
            (root/'compact-kernel-2.bin').write_bytes(b'preexisting truncated payload')
            with self.assertRaisesRegex(ValueError, 'Stale'):diagnostic.selected(compact, root, [65, 67, 67, 3], result['beta'])
