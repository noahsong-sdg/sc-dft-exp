"""Independent contraction readback of actual qualification control files."""
import array
from pathlib import Path
import shutil
import tempfile
import unittest

from compact_p_readback import qualification
from compact_tile_readback import controls
from fetch_public_response_inputs import digest
import test_compact_p_native_pass as first
import test_compact_derivative_tail_v2 as native


class CompactPControlsTest(unittest.TestCase):
    def compile(self, base, source, name):
        native.CompactDerivativeTailTest().compile(base, source, name)
        replacement = base/(name+'.replacement')
        shutil.copy2(base/name, replacement); replacement.replace(base/'pass.x')

    def check_case(self, base, compact, result):
        self.compile(base, 'compact_p_native_pass_v2.f90', 'baseline.x')
        prior, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'baseline', 0, 64, mode='qualify')
        self.assertEqual(done.returncode, 0, done.stderr)
        self.compile(base, 'compact_p_native_pass_v3.f90', 'controlled.x')
        root, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'controlled', 0, 64, mode='qualify')
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual((root/'compact-p.bin').read_bytes(), (prior/'compact-p.bin').read_bytes())
        self.assertEqual((root/'compact-partial-p.bin').read_bytes(), (root/'compact-p.bin').read_bytes())
        self.assertEqual({p.name for p in root.glob('compact-kernel-*.bin')},
                         {'compact-kernel-1.bin', 'compact-kernel-2.bin'})
        parsed = qualification(root, [65, 67], 3, 'c'*64, digest(prior/'compact-p.bin'))
        self.assertFalse(parsed['complete_P'])
        report = controls(root, compact, 65, 67, 3, result['beta'])
        self.assertEqual(report['independent_controls'], 21)
        self.assertLessEqual(report['max_error_over_bound'], 1.)
        final, done = first.CompactPNativePassTest().run_pass(base, compact, result, 'segment', 64, 65, root)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertFalse(list(final.glob('compact-kernel-*.bin')))
        self.assertFalse((final/'compact-partial-p.bin').exists())
        path = root/'compact-partial-p.bin'
        with path.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
        with self.assertRaisesRegex(ValueError, 'Independent selected left P mismatch'):
            controls(root, compact, 65, 67, 3, result['beta'])

    def test_ordinary_fixture_saves_controls_without_changing_P_or_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            compact, result, _, _ = first.CompactPNativePassTest().fixture(base)
            self.check_case(base, compact, result)

    def test_2K_thermal_tail_fixture_also_passes_independent_controls(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            compact, result = native.CompactDerivativeTailTest().prepare(base)
            self.check_case(base, compact, result)
