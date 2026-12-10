"""Exact nonsymmetric term/weight controls and parent-bound owner fixture."""
import array
from fractions import Fraction as F
import json
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import compact_defect_terms as owner


class DefectTermsTest(unittest.TestCase):
    def test_exact_disjoint_terms_weight_direction_and_signed_cancellation(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory)/'c'; c = [[F(1, 2), F(-1, 4)], [F(-3, 4), F(1, 8)],
                                        [F(1, 4), F(3, 4)], [F(-1, 2), F(1, 4)]]
            with p.open('wb') as stream:array.array('d', (float(x) for row in c for x in row)).tofile(stream)
            d = [F(1, 2), F(3, 4), F(1, 4), F(1)]; h = [F(1), F(2), F(3), F(4)]
            u = [[F(1, 2), F(-1, 4)], [F(-1, 2), F(3, 4)]]
            a = [[F(-1, 2), F(1, 8)], [F(3, 4), F(-1, 2)]]
            result = owner.decompose(p, list(map(float, d)), 2, [0, 1], u, a, {'h':h}, 2)
            for i, row in enumerate(result):
                uc = [sum(x*y for x, y in zip(u[i], cj))*dj for cj, dj in zip(c, d)]
                ad = [F(0), F(0), a[i][0]*d[2], a[i][1]*d[3]]; e = [x+y for x, y in zip(uc, ad)]
                expected = dict(same_UCD=sum(map(abs, uc[:2])), cross_UCD=sum(map(abs, uc[2:])),
                    cross_AD=sum(map(abs, ad)), cross_ED=sum(map(abs, e[2:])), signed_ED=sum(e), unweighted_sum=sum(map(abs, e)))
                for name, value in expected.items():self.assertEqual(row[name], float(value))
                self.assertAlmostEqual(row['weighted_sums']['h'], float(sum(abs(x)*hj/h[i] for x, hj in zip(e, h))))
                self.assertGreater(row['same_UCD']+row['cross_UCD']+row['cross_AD'], row['unweighted_sum'])
            with self.assertRaisesRegex(ValueError, 'context'):owner.decompose(p, d, 2, [0], u[:1], a[:1], {'h':[0, 2, 3, 4]}, 2)
            with self.assertRaisesRegex(ValueError, 'context'):owner.decompose(p, d, 2, [2], u[:1], a[:1], {'h':h}, 2)
            p.write_bytes(p.read_bytes()+bytes(8))
            with self.assertRaisesRegex(ValueError, 'context'):owner.decompose(p, d, 2, [0], u[:1], a[:1], {'h':h}, 2)

    def test_parent_owner_normalization_and_stale_result_rejection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); n, rank, beta = 5, 2, 2.; p = root/'p'; p.mkdir(); compact = root/'compact'; compact.mkdir()
            (compact/'compact-state.meta').write_text('header\n3 2 3 2\n2.0\n')
            vectors = [[.25, .5, .75, .125, .25], [0., .125, -.25, .5, -.5], [.5]*n, [.125, .25, .5, .25, .125], [1., .5, .25, .75, 1.]]
            with (compact/'compact-state.bin').open('wb') as stream:
                for vector in vectors:array.array('d', vector).tofile(stream)
            u = [[.5, -.25], [-.5, .75], [.25, .5]]
            with (compact/'compact-u.bin').open('wb') as stream:
                array.array('d', (u[i][k] if i < 3 else 0. for k in range(rank) for i in range(n))).tofile(stream)
            c = [[.25, -.125], [-.5, .25], [.125, .25], [-.25, .5], [.5, -.25]]
            with (root/'compact-c.bin').open('wb') as stream:array.array('d', (x for row in c for x in row)).tofile(stream)
            kernels = [[.25, -.5], [-.125, .25], [.5, -.25]]
            with (root/'defect-kernel-left.bin').open('wb') as stream:array.array('d', (x for row in kernels for x in row)).tofile(stream)
            (p/'compact-P-control.in').write_text('header\n'+str(compact)+'\n')
            pm = root/'P.json'; pm.write_text(json.dumps(dict(cwd=str(p))))
            mp = root/'manifest'; mp.write_text(json.dumps(dict(cwd=str(root), p_manifest=str(pm), counts=[3, 2, 3, 2])))
            gap, xi, dk, z, d = vectors
            weights = [k/2*(beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)) for k, x in zip(dk, xi)]
            across = [[-x*weights[3+j]/(1+z[i]) for j, x in enumerate(row)] for i, row in enumerate(kernels)]
            expected = owner.decompose(root/'compact-c.bin', d, 3, [0, 1, 2], u, across,
                                       {'gap_thermal':[math.hypot(g, 2/beta) for g in gap]}, rank)
            checked = dict(temperature_kelvin=2, complete_coverage=False, independent_rows=[1, 2, 3],
                           independent_row_sums=[row['unweighted_sum'] for row in expected], row_bounds=[1e-14]*3)
            rp = root/'result'; rp.write_text(json.dumps(checked))
            with patch.object(owner, 'defect_readback', return_value=checked):
                result = owner.analyze(mp, rp); self.assertEqual(result['rows'], expected)
                self.assertFalse(result['full_space_norm_measured']); self.assertFalse(result['weighting_fitted_to_defect'])
                rp.write_text('{}')
                with self.assertRaisesRegex(ValueError, 'Unaccepted'):owner.analyze(mp, rp)
                rp.write_text(json.dumps(checked)); checked['independent_row_sums'][0] += .1; rp.write_text(json.dumps(checked))
                with self.assertRaisesRegex(ValueError, 'differs'):owner.analyze(mp, rp)
