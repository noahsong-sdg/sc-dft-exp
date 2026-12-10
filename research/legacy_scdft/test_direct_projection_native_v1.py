"""Native direct owner: independent sums, error premises and stale inputs."""
import array
from fractions import Fraction as F
import math
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import unittest

from test_compact_native_tile_probe import STUBS, MAIN
from direct_point_input_v1 import identity, prepare
from joint_summary_tile_enclosure import coefficients
from stored_kernel_normalization_error import entry_error

R = Path(__file__).resolve().parent


def doubles(path):
    values = array.array('d')
    values.frombytes(path.read_bytes())
    return values.tolist()


def binary(path, values):
    path.write_bytes(array.array('d', values).tobytes())


class NativeDirectProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.temp.name)
        (cls.base/'stubs.f90').write_text(STUBS)
        main = MAIN.replace('use full_nonlinear_probe', 'use full_nonlinear_probe,only:run_full_map\n use ieee_arithmetic')
        main = main.replace(' call run_full_map(delta)',
                            " if(mode=='rounding')call ieee_set_rounding_mode(ieee_up)\n call run_full_map(delta)")
        (cls.base/'main.f90').write_text(main)
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off',
                        '-fcheck=all', '-ffree-line-length-none', 'stubs.f90',
                        *(str(R/name) for name in ('reduced_nonlinear_core.f90',
                          'direct_point_input_v1.f90', 'direct_projection_v1.f90',
                          'direct_projection_native_pass_v1.f90')),
                        'main.f90', '-llapack', '-lblas', '-o', 'direct.x'],
                       cwd=cls.base, check=True, capture_output=True)
        cls.exe = cls.base/'direct.x'
        subprocess.run([str(cls.exe), 'export'], cwd=cls.base, check=True, capture_output=True)
        d = doubles(cls.base/'derivative.bin')
        cls.state = [[] for _ in range(5)]
        for side, count in enumerate((65, 67)):
            for i in range(1, count+1):
                values = [0. if i == 2 else .125, 0. if i <= 2 else i/128,
                          (1+i%5)/16, (i%7)/16, d[side*67+i-1]]
                for row, value in zip(cls.state, values):
                    row.append(value)
        cls.points = [[((7*i+3*k) % 17-8)/13 for i in range(1, 133)] for k in range(1, 4)]
        cls.maxima = [[max(map(abs, row[lo:hi])) for row in cls.points]
                      for lo, hi in ((0, 65), (65, 132))]
        cls.errors = [[2.**(-48-k-side) for k in range(3)] for side in range(2)]

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def case(self, name, stop=65, edit=None, mutate=None, mode='', owned=False):
        root = self.base/name
        root.mkdir()
        paths = [root/'state.bin', root/'points.bin', root/'bounds.bin']
        binary(paths[0], (x for row in self.state for x in row))
        binary(paths[1], (self.points[k][j] for j in range(132) for k in range(3)))
        binary(paths[2], (v for group in (self.maxima, self.errors) for row in group for v in row))
        lines = ['direct-point-input-v1; little-endian binary64 direction-fast',
                 '65 67 67 3', '1.25', *[c*64 for c in 'abcd'], *map(str, paths), str(stop)]
        (root/'seed-control.in').write_text('/unused\n'+'a'*64+'\n')
        if edit:
            edit(lines)
        if mutate:
            mutate(paths, root)
        if owned:
            parent = root/'point-result.json'
            parent.write_text(json.dumps(dict(points=identity(paths[1]), counts=[65, 67],
                states=132, directions=3, full_state_coverage=True,
                complete_global_point_and_error_maxima=True,
                blocks=[dict(side=side+1, states=count, point_maxima=self.maxima[side],
                             formation_error_maxima=self.errors[side])
                        for side, count in enumerate((65, 67))])))
            prepare(root, parent=identity(parent), state=identity(paths[0]), counts=[65, 67, 67],
                    beta=1.25, identities=[c*64 for c in 'abc'], stopat=stop)
        else:
            (root/'direct-point-input.in').write_text('\n'.join(lines)+'\n')
        done = subprocess.run([str(self.exe), mode], cwd=root, capture_output=True, text=True)
        return root, done

    def oracle(self, stop):
        w = [dk/2*(1.25/2 if x == 0 else math.tanh(1.25*abs(x)/2)/abs(x))
             for x, dk in zip(self.state[1], self.state[2])]
        g = [[0.]*132 for _ in range(3)]
        amax, squares, raw, vmax = [0.]*132, [0.]*132, [0., 0.], [0., 0.]
        for j in range(stop):
            for i in range(67):
                a01 = -((13*(i+1)+7*(j+1)) % 23-11)/32*w[65+i]/(1+self.state[3][j])
                a10 = -((17*(i+1)+5*(j+1)) % 29-14)/32*w[j]/(1+self.state[3][65+i])
                for column, side, a in ((65+i, 0, a01), (j, 1, a10)):
                    squares[column] += a*a
                    amax[column] = max(amax[column], abs(a))
                    v = a*self.state[4][column]
                    raw[side] += v*v
                    vmax[side] = max(vmax[side], abs(v))
                for k in range(3):
                    g[k][65+i] += self.points[k][j]*a01
                    g[k][j] += self.points[k][65+i]*a10
        return w, g, amax, squares, raw, vmax

    def test_complete_ordered_projection_summaries_controls_and_error_premises(self):
        root, done = self.case('complete')
        self.assertEqual(done.returncode, 0, done.stderr)
        w, g, amax, squares, raw, vmax = self.oracle(65)
        for name, expected in [('direct-weights.bin', w), ('direct-g.bin',
                [g[k][j] for j in range(132) for k in range(3)]),
                ('direct-amax.bin', amax), ('direct-column-square.bin', squares)]:
            self.assertEqual(doubles(root/name), expected)
        self.assertEqual(doubles(root/'direct-summary.bin')[:4], raw+vmax)
        meta = (root/'direct-checkpoint.meta').read_text().splitlines()
        self.assertEqual(list(map(int, meta[2].split())), [65, 67, 3, 65])
        self.assertEqual(meta[1], 'd'*64)
        self.assertEqual(meta[3:6], [c*64 for c in 'abc'])
        self.assertEqual(float(meta[6]), 1.25)
        self.assertEqual([list(map(float, line.split())) for line in meta[7:]],
                         [[m, e] for ms, es in zip(self.maxima, self.errors) for m, e in zip(ms, es)])
        controls = doubles(root/'direct-right-kernels.bin')
        expected = [(( (13*i+7*j) % 23-11) if side == 0 else ((17*i+5*j) % 29-14))/32
                    for side in range(2) for i in (1, 34, 67) for j in range(1, 66)]
        self.assertEqual(controls, expected)
        self.assertEqual((root/'direct-kernel-1.bin').stat().st_size, 8*67*32*2)
        self.assertEqual((root/'direct-kernel-2.bin').stat().st_size, 8*67*32*2)
        self.assertEqual(len((root/'direct-progress.txt').read_text().splitlines()), 2)
        rerun = subprocess.run([str(self.exe)], cwd=root, capture_output=True)
        self.assertNotEqual(rerun.returncode, 0)

    def test_python_owner_to_native_reader_preserves_outputs_and_fingerprint(self):
        root, done = self.case('owned', owned=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        expected = self.oracle(65)[1]
        self.assertEqual(doubles(root/'direct-g.bin'),
                         [expected[k][j] for j in range(132) for k in range(3)])
        lines = (root/'direct-point-input.in').read_text().splitlines()
        meta = (root/'direct-checkpoint.meta').read_text().splitlines()
        self.assertEqual(meta[1], lines[6])
        self.assertEqual([list(map(float, line.split())) for line in meta[7:]],
                         [[m, e] for ms, es in zip(self.maxima, self.errors) for m, e in zip(ms, es)])

    def test_native_centers_enclose_exact_perturbed_factors_and_normalization(self):
        root, done = self.case('enclosure')
        self.assertEqual(done.returncode, 0, done.stderr)
        w, g, amax, _, _, _ = self.oracle(65)
        for input_side, columns, count in ((0, range(65), 67), (1, range(65, 132), 65)):
            output_side = 1-input_side
            factors = coefficients(count, self.maxima[output_side], self.errors[output_side])
            output_indices = range(65, 132) if input_side == 0 else range(65)
            denominator_min = min(1+self.state[3][i] for i in output_indices)
            for j in columns:
                ae = F(entry_error(amax[j], denominator_min, 0.))
                for k, (alpha, beta, constant) in enumerate(factors):
                    exact = F(0)
                    for i in output_indices:
                        left, right = (j+1, i-64) if input_side == 0 else (i+1, j-64)
                        kernel = (F((17*right+5*left) % 29-14, 32) if input_side == 0
                                  else F((13*right+7*left) % 23-11, 32))
                        factor = F(self.points[k][i])+F(self.errors[output_side][k])*(1 if i%2 else -1)
                        exact += factor*(-kernel*F(w[j])/(1+F(self.state[3][i])))
                    radius = alpha*F(amax[j])+beta*ae+constant
                    self.assertLessEqual(abs(F(g[k][j])-exact), radius)

    def test_partial_is_explicit_and_incomplete_columns_keep_prefix_only(self):
        root, done = self.case('partial', stop=64)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('PARTIAL DIRECT; RIGHT input columns incomplete', done.stdout)
        expected = self.oracle(64)[1]
        self.assertEqual(doubles(root/'direct-g.bin'),
                         [expected[k][j] for j in range(132) for k in range(3)])
        self.assertEqual(list(map(int, (root/'direct-checkpoint.meta').read_text().splitlines()[2].split()))[-1], 64)

    def test_stale_metadata_binary_layouts_and_native_contexts_rejected(self):
        edits = [('protocol', 0, 'compact-defect-state-v1'), ('dimensions', 1, '64 67 67 3'),
                 ('rank0', 1, '65 67 67 0'), ('rank65', 1, '65 67 67 65'),
                 ('dimensions-extra', 1, '65 67 67 3 extra'), ('beta', 2, '2.5'),
                 ('beta-extra', 2, '1.25 extra'), ('beta-nan', 2, 'NaN'),
                 ('seed', 3, 'e'*64), ('identity-short', 4, 'b'*63),
                 ('identity-long', 5, 'c'*64+' '*4096+'hidden'),
                 ('boundary', 10, '63'), ('stop-extra', 10, '65 extra'),
                 ('overlong-path', 7, 'x'*4096)]
        for name, index, value in edits:
            root, done = self.case(name, edit=lambda lines, i=index, v=value: lines.__setitem__(i, v))
            self.assertNotEqual(done.returncode, 0, name)
            self.assertFalse((root/'direct-checkpoint.meta').exists(), name)
        root, done = self.case('trailing', edit=lambda lines: lines.append('extra'))
        self.assertNotEqual(done.returncode, 0)
        for mode in ('state', 'geometry', 'rounding'):
            root, done = self.case('native-'+mode, mode=mode)
            self.assertNotEqual(done.returncode, 0, mode)
            self.assertFalse((root/'direct-checkpoint.meta').exists())
        def change(index, at, value):
            def mutate(paths, root):
                values = doubles(paths[index]); values[at] = value
                binary(paths[index], values)
            return mutate
        mutations = [('nan-point', change(1, 0, float('nan'))),
                     ('nan-state', change(0, 0, float('nan'))),
                     ('derivative', change(0, 4*132, 1.25)),
                     ('normalization', change(0, 3*132, -1.)),
                     ('negative-error', change(2, 6, -1.)),
                     ('nan-error', change(2, 6, float('nan'))),
                     ('max-too-small', change(2, 0, 0.)),
                     ('max-too-large', change(2, 0, 1.)),
                     ('short-point', lambda paths, root: paths[1].write_bytes(paths[1].read_bytes()[:-8])),
                     ('short-state', lambda paths, root: paths[0].write_bytes(paths[0].read_bytes()[:-8])),
                     ('short-bounds', lambda paths, root: paths[2].write_bytes(paths[2].read_bytes()[:-8])),
                     ('stale-output', lambda paths, root: (root/'direct-g.bin').write_bytes(b''))]
        for name, mutate in mutations:
            root, done = self.case(name, mutate=mutate)
            self.assertNotEqual(done.returncode, 0, name)
            self.assertFalse((root/'direct-checkpoint.meta').exists(), name)

    def test_equal_size_and_maxima_alone_do_not_authenticate_point_layout(self):
        root, done = self.case('same-maxima-layout', mutate=lambda paths, root:
                               binary(paths[1], (x for row in self.points for x in row)))
        self.assertEqual(done.returncode, 0, done.stderr)
        original = self.oracle(65)[1]
        self.assertNotEqual(doubles(root/'direct-g.bin'),
                            [original[k][j] for j in range(132) for k in range(3)])
        # The pinned Python owner must reject this input before native execution.

    def test_make_plan_links_only_new_direct_path_and_reference_libraries(self):
        qe = self.base/'qe'; qe.mkdir()
        (qe/'make.inc').write_text('MPIF90 = /usr/bin/false\nLD = /usr/bin/false\nF90FLAGS = -O2\n')
        plan = subprocess.check_output(['make', '-n', '-f', str(R/'temperature_direct_projection_native_v1.mk'),
                'RESEARCH='+str(R), 'QE_ROOT='+str(qe), 'temperature-direct-projection.x'],
                cwd=self.base, text=True)
        sources = [Path(tokens[tokens.index('-c')+1]).name for line in plan.splitlines()
                   if '-c' in (tokens := shlex.split(line))]
        for name in ('direct_point_input_v1.f90', 'direct_projection_v1.f90',
                     'direct_projection_native_pass_v1.f90', 'temperature_compact_driver.f90'):
            self.assertIn(name, sources)
        self.assertLess(sources.index('direct_point_input_v1.f90'), sources.index('direct_projection_native_pass_v1.f90'))
        self.assertNotIn('compact_defect_io.f90', sources)
        self.assertNotIn('cross_projection_joint.f90', sources)
        self.assertNotIn('Accelerate', plan)
        self.assertIn('-ffp-contract=off', plan)


if __name__ == '__main__':
    unittest.main()
