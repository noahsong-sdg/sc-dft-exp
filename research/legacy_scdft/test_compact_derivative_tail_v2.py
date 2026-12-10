"""Native low-temperature derivative cancellation in both streamed passes."""
import array
from pathlib import Path
import shutil
import shlex
import subprocess
import tempfile
import unittest

from compact_defect_state import write
import test_compact_native_tile_probe as fixture
import test_compact_p_native_pass as first
import test_compact_defect_native_pass as second


class CompactDerivativeTailTest(unittest.TestCase):
    def test_versioned_make_plans_compile_shared_core_before_new_drivers(self):
        r = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); qe = base/'qe'; qe.mkdir()
            (qe/'make.inc').write_text('MPIF90=gfortran\nLD=gfortran\nF90FLAGS=-O2\nMOD_FLAG=-I\n')
            for stem, source in (('compact_p_pass_link', 'compact_p_native_pass_v2.f90'),
                                 ('compact_defect_pass_link', 'compact_defect_native_pass_v2.f90')):
                makefile = r/'portable_gap'/(stem+'_v2.mk')
                objects = next(line for line in makefile.read_text().splitlines()
                               if line.startswith('full-gap-check.x:')).split()[1:]
                command = ['make', '-n', '-f', str(makefile), f'RESEARCH={r}', f'QE_ROOT={qe}']
                for obj in objects:
                    if obj not in ('reduced_nonlinear_core.o', 'full_nonlinear_probe.o'):
                        command.extend(['-o', obj])
                plan = subprocess.check_output([*command, 'full-gap-check.x'], cwd=base, text=True)
                lines = [shlex.split(line) for line in plan.splitlines()]
                self.assertEqual(len(lines), 3)
                self.assertEqual(lines[0][lines[0].index('-c')+1], str(r/'reduced_nonlinear_core.f90'))
                self.assertEqual(lines[1][lines[1].index('-c')+1], str(r/source))
                self.assertEqual(lines[1][-1], 'full_nonlinear_probe.o')
                self.assertEqual(lines[2].count('reduced_nonlinear_core.o'), 1)

    def compile(self, base, source, executable):
        r = Path(__file__).resolve().parent
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all',
                        '-ffree-line-length-none', 'stubs.f90',
                        *(str(r/name) for name in ('compact_defect_io.f90', 'streamed_defect_core.f90',
                          'compact_p_checkpoint.f90', 'reduced_nonlinear_core.f90', source)),
                        'main.f90', '-llapack', '-lblas', '-o', executable],
                       cwd=base, check=True, capture_output=True)

    def prepare(self, base):
        beta = 78943.75620101669
        (base/'stubs.f90').write_text(fixture.STUBS.replace('beta=1.25_dp', f'beta={beta}_dp'))
        (base/'main.f90').write_text(fixture.MAIN.replace(
            " if(mode=='export')then", " delta(1,:)=40._dp/beta\n if(mode=='export')then"))
        self.compile(base, 'compact_p_native_pass.f90', 'pass.x')
        subprocess.run([str(base/'pass.x'), 'export'], cwd=base, check=True, capture_output=True)
        vectors = [[0.]*134 for _ in range(5)]
        for side, count in enumerate((65, 67)):
            for i in range(1, count+1):
                gap = 40/beta if i == 1 else (0. if i == 2 else .125)
                xi = 0. if i <= 2 else i/128
                for values, value in zip(vectors, (gap, xi, (1+i%5)/16, (i%7)/16, 0.)):
                    values[side*67+i-1] = value
        with (base/'derivative.bin').open('rb') as stream:
            vectors[4] = array.array('d'); vectors[4].fromfile(stream, 134)
        self.assertGreater(vectors[4][0], 0.)
        self.assertLess(vectors[4][0], 1e-15)
        q = [[((7*i+3*k)%17-8)/64 for i in range(1, 135)] for k in range(1, 4)]
        for values in q:values[65:67] = [0., 0.]
        basis = base/'basis.bin'
        with basis.open('wb') as stream:
            for values in q+q:array.array('d', values).tofile(stream)
        compact = base/'compact'; compact.mkdir()
        result = write(compact, basis, vectors, [float(i == j) for j in range(3) for i in range(3)],
                       [65, 67, 67], 3, beta, 'a'*64, 'b'*64)
        return compact, result

    def test_frozen_first_pass_rejects_a_valid_positive_thermal_tail(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result = self.prepare(base)
            root, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'old-P', 0, 65)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('Different compact native derivative', done.stderr)
            self.assertFalse((root/'compact-p.bin').exists())

    def test_versioned_passes_keep_tail_and_reject_changed_persisted_derivative(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); compact, result = self.prepare(base)
            self.compile(base, 'compact_p_native_pass_v2.f90', 'stable-P.x')
            # Use a fresh executable inode for the existing fixture entry point.
            replacement = base/'replacement.x'; shutil.copy2(base/'stable-P.x', replacement)
            replacement.replace(base/'pass.x')
            prior, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'new-P', 0, 65)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.compile(base, 'compact_defect_native_pass.f90', 'defect.x')
            root, done = second.CompactDefectNativePassTest().run_pass(base, compact, result, prior, 'old-defect')
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('Different compact native derivative', done.stderr)

            self.assertFalse((root/'compact-c.bin').exists())
            self.compile(base, 'compact_defect_native_pass_v2.f90', 'stable-defect.x')
            replacement = base/'replacement-defect.x'; shutil.copy2(base/'stable-defect.x', replacement)
            replacement.replace(base/'defect.x')
            root, done = second.CompactDefectNativePassTest().run_pass(base, compact, result, prior, 'new-defect')
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn('COMPACT_DEFECT_COMPLETE', done.stdout)
            # The stable calculation must still reject genuinely stale D.
            with (compact/'compact-state.bin').open('r+b') as stream:
                stream.seek(32*132); array.array('d', [0.]).tofile(stream)
            root, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'stale-P', 0, 65)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('Different compact native derivative', done.stderr)
            root, done = second.CompactDefectNativePassTest().run_pass(base, compact, result, prior, 'stale-defect')
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('Different compact native derivative', done.stderr)

    def test_ordinary_fixture_retains_bitwise_P_and_defect_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            compact, result, _, _ = first.CompactPNativePassTest().fixture(base)
            old_p, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'ordinary-old-P', 0, 65)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.compile(base, 'compact_p_native_pass_v2.f90', 'ordinary-P.x')
            replacement = base/'ordinary-replacement.x'; shutil.copy2(base/'ordinary-P.x', replacement)
            replacement.replace(base/'pass.x')
            new_p, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'ordinary-new-P', 0, 65)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual((old_p/'compact-p.bin').read_bytes(), (new_p/'compact-p.bin').read_bytes())
            self.compile(base, 'compact_defect_native_pass.f90', 'defect.x')
            old, done = second.CompactDefectNativePassTest().run_pass(base, compact, result, old_p, 'ordinary-old-defect')
            self.assertEqual(done.returncode, 0, done.stderr)
            self.compile(base, 'compact_defect_native_pass_v2.f90', 'ordinary-defect.x')
            replacement = base/'ordinary-defect-replacement.x'; shutil.copy2(base/'ordinary-defect.x', replacement)
            replacement.replace(base/'defect.x')
            new, done = second.CompactDefectNativePassTest().run_pass(base, compact, result, old_p, 'ordinary-new-defect')
            self.assertEqual(done.returncode, 0, done.stderr)
            for name in ('compact-c.bin', 'compact-defect-rows.bin', 'defect-kernel-left.bin', 'defect-kernel-right.bin'):
                self.assertEqual((old/name).read_bytes(), (new/name).read_bytes())
