import array
import math
import shlex
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import test_compact_p_native_pass as old_fixture
from compact_defect_state import compact as pack

R = Path(__file__).resolve().parent


class NativeCrossPassTest(unittest.TestCase):
    def fixture(self, base):
        compact, result, q, vectors = old_fixture.CompactPNativePassTest().fixture(base)
        main = base/'main.f90'
        main.write_text(main.read_text().replace(' call run_full_map(delta)', " if(mode=='rounding')call ieee_set_rounding_mode(ieee_up)\n call run_full_map(delta)"))
        sources = ('reduced_nonlinear_core.f90', 'compact_defect_io.f90',
                   'cross_projection_summary.f90', 'cross_projection_native_pass.f90')
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', 'stubs.f90', *(str(R/x) for x in sources),
                        'main.f90', '-llapack', '-lblas', '-o', 'cross.x'],
                       cwd=base, check=True, capture_output=True)
        c = [[x/2 for x in pack(row, [65, 67, 67], True)] for row in q]
        cp = base/'c.bin'
        with cp.open('wb') as stream:
            array.array('d', (c[k][j] for j in range(132) for k in range(3))).tofile(stream)
        return compact, result, c, vectors, cp

    def run_pass(self, base, compact, result, cp, name, stopat, edit=None, mode=''):
        root = base/name; root.mkdir()
        lines = ['ordered-cross-projection-pass-v1', str(compact), str(cp), '3', 'a'*64,
                 result['padded_candidate_sha256'], 'b'*64, 'c'*64, str(stopat)]
        if edit: edit(lines, root)
        (root/'seed-control.in').write_text('/unused\n'+'a'*64+'\n')
        (root/'cross-projection-control.in').write_text('\n'.join(lines)+'\n')
        done = subprocess.run([str(base/'cross.x'), mode], cwd=root, capture_output=True, text=True)
        return root, done

    def test_full_ordered_pass_outputs_and_maxima_against_independent_sums(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result, c, vectors, cp = self.fixture(base)
            root, done = self.run_pass(base, compact, result, cp, 'full', 65)
            self.assertEqual(done.returncode, 0, done.stderr)
            state = [pack(row, [65, 67, 67], False) for row in vectors]
            xi, dk, z, d = state[1:]
            w = [k/2*(1.25/2 if x == 0 else math.tanh(1.25*abs(x)/2)/abs(x)) for x, k in zip(xi, dk)]
            u = [[2*x for x in row] for row in c]
            h = [[0.]*132 for _ in range(3)]; g = [[0.]*132 for _ in range(3)]
            maxima = [0.]*132; vmax = [0., 0.]; raw = [0., 0.]
            for j in range(65):
                for i in range(67):
                    a01 = -((13*(i+1)+7*(j+1))%23-11)/32*w[65+i]/(1+z[j])
                    a10 = -((17*(i+1)+5*(j+1))%29-14)/32*w[j]/(1+z[65+i])
                    maxima[65+i] = max(maxima[65+i], abs(a01)); maxima[j] = max(maxima[j], abs(a10))
                    for side, v in enumerate((a01*d[65+i], a10*d[j])):
                        raw[side] += v*v; vmax[side] = max(vmax[side], abs(v))
                    for k in range(3):
                        h[k][65+i] += (c[k][j]*d[j])*a01
                        h[k][j] += (c[k][65+i]*d[65+i])*a10
                        g[k][65+i] += u[k][j]*a01; g[k][j] += u[k][65+i]*a10
            def read(name):
                values = array.array('d'); values.frombytes((root/name).read_bytes()); return values.tolist()
            for name, expected in (('cross-h.bin', [h[k][j] for j in range(132) for k in range(3)]),
                                   ('cross-g.bin', [g[k][j] for j in range(132) for k in range(3)]),
                                   ('cross-amax.bin', maxima), ('cross-summary.bin', raw+vmax)):
                actual = read(name)
                for a, b in zip(actual, expected): self.assertLessEqual(abs(a-b), 2e-14*(1+abs(b)))
                self.assertEqual(len(actual), len(expected)+(2 if name == 'cross-summary.bin' else 0))
            meta = (root/'cross-checkpoint.meta').read_text().splitlines()
            self.assertEqual(list(map(int, meta[2].split())), [65, 67, 3, 65])
            self.assertEqual(meta[1], 'c'*64)
            self.assertEqual(len((root/'cross-progress.txt').read_text().splitlines()), 2)
            self.assertNotIn('PARTIAL CROSS', done.stdout)
            rerun = subprocess.run([str(base/'cross.x')], cwd=root, capture_output=True)
            self.assertNotEqual(rerun.returncode, 0)

    def test_partial_pilot_keeps_explicit_coverage_and_saved_kernel_controls(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result, _, _, cp = self.fixture(base)
            root, done = self.run_pass(base, compact, result, cp, 'pilot', 64)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn('opposite orientation incomplete', done.stdout)
            self.assertEqual((root/'cross-kernel-1.bin').stat().st_size, 8*67*32*2)
            self.assertEqual((root/'cross-kernel-2.bin').stat().st_size, 8*67*32*2)
            self.assertEqual(list(map(int, (root/'cross-checkpoint.meta').read_text().splitlines()[2].split()))[-1], 64)

    def test_make_plan_uses_only_new_driver_and_summary_with_explicit_dependencies(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); qe = base/'qe'; qe.mkdir()
            (qe/'make.inc').write_text('MPIF90 = /usr/bin/false\nLD = /usr/bin/false\nF90FLAGS = -O2\n')
            plan = subprocess.check_output(['make', '-n', '-f', str(R/'temperature_cross_projection_native.mk'),
                                            'RESEARCH='+str(R), 'QE_ROOT='+str(qe),
                                            'temperature-cross-projection.x', 'cache-qualification.x'],
                                           cwd=base, text=True)
            sources = []; links = {}
            for line in plan.splitlines():
                tokens = shlex.split(line)
                if '-c' in tokens: sources.append(Path(tokens[tokens.index('-c')+1]).name)
                elif '-o' in tokens: links[tokens[tokens.index('-o')+1]] = tokens
            self.assertIn('cross_projection_native_pass.f90', sources)
            self.assertIn('cross_projection_summary.f90', sources)
            self.assertLess(sources.index('cross_projection_summary.f90'), sources.index('cross_projection_native_pass.f90'))
            self.assertLess(sources.index('cross_projection_native_pass.f90'), sources.index('temperature_compact_driver.f90'))
            self.assertNotIn('streamed_defect_core.o', links['temperature-cross-projection.x'])
            self.assertNotIn('compact_p_checkpoint.o', links['temperature-cross-projection.x'])
            self.assertFalse(any('compact_p_native_pass' in x for x in sources))
            self.assertNotIn('Accelerate', plan)
            self.assertIn('-ffp-contract=off', plan)

    def test_bad_control_native_state_and_truncated_c_never_commit_checkpoint(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result, _, _, cp = self.fixture(base)
            edits = [('protocol', lambda x, r: x.__setitem__(0, 'stale')),
                     ('rank', lambda x, r: x.__setitem__(3, '3 extra')),
                     ('candidate', lambda x, r: x.__setitem__(5, 'd'*64)),
                     ('seed', lambda x, r: x.__setitem__(4, 'd'*64)),
                     ('boundary', lambda x, r: x.__setitem__(8, '63')),
                     ('trailing', lambda x, r: x.append('extra'))]
            for name, edit in edits:
                root, done = self.run_pass(base, compact, result, cp, name, 64, edit)
                self.assertNotEqual(done.returncode, 0)
                self.assertFalse((root/'cross-checkpoint.meta').exists())
            root, done = self.run_pass(base, compact, result, cp, 'state', 64, mode='state')
            self.assertNotEqual(done.returncode, 0); self.assertFalse((root/'cross-checkpoint.meta').exists())
            root, done = self.run_pass(base, compact, result, cp, 'rounding', 64, mode='rounding')
            self.assertNotEqual(done.returncode, 0); self.assertFalse((root/'cross-checkpoint.meta').exists())
            cp.write_bytes(cp.read_bytes()[:-8])
            root, done = self.run_pass(base, compact, result, cp, 'short-c', 64)
            self.assertNotEqual(done.returncode, 0); self.assertFalse((root/'cross-checkpoint.meta').exists())


if __name__ == '__main__': unittest.main()
