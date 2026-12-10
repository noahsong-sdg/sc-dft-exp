"""Matched provenance boundaries and native saved-output readback of the 2 K pilot."""
import array
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from compact_defect_state import HEADER
from fetch_public_response_inputs import digest
from inverse_material_run import identity
import temperature_compact_p_material as owner
import test_compact_derivative_tail_v2 as native


class TemperaturePMaterialTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)

    def parent_fixture(self):
        build = self.base/'build'; build.mkdir(); qe = build/'qe'; qe.mkdir()
        compact = self.base/'compact'; compact.mkdir(); full = self.base/'full'; full.mkdir()
        candidate = self.base/'candidate'; candidate.mkdir(); z = self.base/'z'; z.mkdir()
        fullpath = self.base/'full.json'; fullpath.write_text(json.dumps(dict(cwd=str(full))))
        mp = self.base/'build.json'; mp.write_text('{}')
        rp = self.base/'build-result.json'; rp.write_text('{}')
        im = dict(cwd=str(compact), source_manifest=str(fullpath), operator_sha256='a'*64,
                  action_context_sha256='c'*64)
        ir = dict(beta=owner.expected_beta(2))
        bm = dict(cwd=str(build), phase='P', qe_root=str(qe), inverse_manifest=str(self.base/'inverse.json'),
                  inverse_result=str(self.base/'inverse-result.json'))
        br = dict(phase='P', fresh_compile_count=20, build_plan_matches_console=True, cache_checks=902,
                  cache_all_bitwise_equal=True, historical_custom_objects_used=False, material_runtime_qualified=False)
        (compact/'compact-state.meta').write_text(f'{HEADER}\n66867 67940 67940 58\n{ir["beta"]}\n'+
                                                  'a'*64+'\n'+'b'*64+'\n'+digest(fullpath)+'\n')
        startup = ['temperature-2K-full-residual-v1', str(self.base/'geometry'), str(z), str(candidate),
                   'a'*64, 'c'*64, 'full']
        (full/'temperature-residual-control.in').write_text('\n'.join(startup)+'\n')
        for path in (full/'native.in', build/'temperature-compact.x',
                     *(compact/name for name in ('compact-q.bin', 'compact-u.bin', 'compact-state.bin', 'compact-w.bin')),
                     *(candidate/name for name in ('temperature-candidate.meta', 'temperature-candidate.bin')),
                     z/'full-z.meta', z/'full-z.bin'):
            path.write_bytes(b'pinned parent fixture')
        archives = [build/'lapack-build/lib'/name for name in ('liblapack.a', 'libblas.a')]
        archives[0].parent.mkdir(parents=True)
        for path in archives:path.write_bytes(b'reference fixture')
        sources = owner.build.sources('P')
        lines = [f'/usr/bin/true -c {source} -o {obj}' for obj, source in sources.items()]
        for exe, objects in (('temperature-compact.x', sorted(set(sources)-{'cache_qualification.o'})),
                             ('cache-qualification.x', ['cached_kel.o', 'cached_phonon.o', 'cache_qualification.o'])):
            lines.append(f'/usr/bin/true -o {exe} '+' '.join(objects)+' '+' '.join(map(str, archives)))
        for name in ('build-plan.txt', 'prospective-build-plan.txt'):(build/name).write_text('\n'.join(lines)+'\n')
        paths = [*self.base.rglob('*'), *sources.values(), *archives, Path('/usr/bin/true'),
                 owner.R/'temperature_compact_controls_build.py', owner.R/'temperature_compact_controls.mk']
        pins = {str(p):identity(p) for p in paths if p.is_file()}
        return mp, rp, bm, br, im, ir, pins, qe

    def test_parent_context_binds_reference_libraries_state_and_both_startup_contexts(self):
        mp, rp, bm, br, im, ir, pins, qe = self.parent_fixture()
        def read():
            with patch.object(owner, 'accepted', side_effect=[(bm, br, pins), (im, ir, pins)]), \
                 patch.object(owner.build, 'parent', return_value=(qe, pins)):
                return owner.parents(mp, rp)
        data = read()
        self.assertEqual(data['counts'], [66867, 67940, 67940, 58])
        self.assertEqual(len(data['dependencies']['reference_libraries']), 2)
        self.assertNotIn('blas_sdk', data['dependencies'])
        self.assertEqual(data['startup'].splitlines()[-1], 'a'*64)
        br['phase'] = 'defect'
        with self.assertRaisesRegex(ValueError, 'Unqualified'):read()
        br['phase'] = 'P'
        source = owner.R/'compact_p_native_pass_v3.f90'; saved = pins.pop(str(source))
        with self.assertRaisesRegex(ValueError, 'provenance'):read()
        pins[str(source)] = saved
        path = Path(bm['cwd'])/'build-plan.txt'; original = path.read_text()
        path.write_text(original.replace('compact_p_native_pass_v3.f90', 'compact_p_native_pass_v2.f90'))
        pins[str(path)] = identity(path)
        with self.assertRaisesRegex(ValueError, 'provenance|source/object'):read()
        path.write_text(original); pins[str(path)] = identity(path)
        control = Path(json.loads(Path(im['source_manifest']).read_text())['cwd'])/'temperature-residual-control.in'
        control.write_text(control.read_text().replace('c'*64, 'd'*64)); pins[str(control)] = identity(control)
        with self.assertRaisesRegex(ValueError, 'startup/state'):read()

    def native_data(self):
        compact, result = native.CompactDerivativeTailTest().prepare(self.base)
        native.CompactDerivativeTailTest().compile(self.base, 'compact_p_native_pass_v3.f90', 'controlled.x')
        native_input = self.base/'native.in'; native_input.write_text('fixture input')
        mp = self.base/'build.json'; mp.write_text('{}'); rp = self.base/'build-result.json'; rp.write_text('{}')
        data = dict(compact=str(compact), executable=str(self.base/'controlled.x'), native=str(native_input),
                    meta=(compact/'compact-state.meta').read_text().splitlines(), counts=[65, 67, 67, 3],
                    beta=result['beta'], fingerprint='c'*64, dependencies=dict(schema='isolated native fixture'),
                    startup='temperature-2K-compact-start-v1\nfixture-geometry\nfixture-Z\nfixture-candidate\n'+'a'*64+'\n')
        data['pins'] = {str(p):identity(p) for p in (mp, rp, native_input, self.base/'controlled.x',
                       *(compact/name for name in ('compact-state.meta', 'compact-q.bin', 'compact-state.bin')))}
        return mp, rp, data

    def test_native_payloads_stage_readback_and_stale_receipt_control_and_coefficients(self):
        mp, rp, data = self.native_data(); root = self.base/'pilot'
        with patch.object(owner, 'parents', return_value=data):m = owner.stage(mp, rp, root)
        self.assertEqual(m['guard_seconds'], 90)
        self.assertEqual(m['launch_normal_seconds'], 120)
        with patch.object(owner, 'parents', return_value=data):
            with self.assertRaisesRegex(ValueError, 'Fresh'):owner.stage(mp, rp, root)
        done = subprocess.run(m['command'], cwd=root, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        # The actual v3 pass runs against synthetic kernel/state modules. The
        # separate startup lifecycle fixture covers the real launcher's marker.
        out = root/'results/material'; out.mkdir(parents=True)
        (out/'console.log').write_text(done.stdout+'\nTEMPERATURE_2K_COMPACT_START_PASS\n')
        receipt = dict(status='PASS', exit=0, error=None, command=m['command'], cwd=m['cwd'], wall_s=1.,
                       guard_source_sha256=m['guard_source_sha256'], continuous_deadline_s=90,
                       max_individual_descendant_rss_bytes=1024, sampled_peak_group_rss_bytes=1024)
        receipt_path = out/'receipt.json'; receipt_path.write_text(json.dumps(receipt))
        (root/'campaign_launch_watch.json').write_text('{"phase":"completed"}')
        manifest = root/'run-manifest.json'
        def read():
            with patch.object(owner, 'parents', return_value=data):return owner.analyze(manifest)
        result = read()
        self.assertTrue(result['material_restart_qualified'])
        self.assertTrue(result['controlled_partial_P_bitwise_equal'])
        self.assertEqual(result['independent_controls'], 21)
        self.assertNotIn('accepted_partial_P_bitwise_equal', result)
        self.assertFalse(result['complete_P']); self.assertFalse(result['physical_response_verified'])
        self.assertFalse(result['independent_kernel_evaluation'])
        receipt['wall_s'] = 91; receipt_path.write_text(json.dumps(receipt))
        with self.assertRaisesRegex(ValueError, 'receipt'):read()
        receipt['wall_s'] = 1; receipt_path.write_text(json.dumps(receipt))
        changed = dict(m, guard_seconds=91); manifest.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError, 'owner/context/limits'):read()
        manifest.write_text(json.dumps(m))
        context = root/'compact-P-context.json'; text = context.read_text(); context.write_text('{}')
        with self.assertRaisesRegex(ValueError, 'changed inverse input'):read()
        context.write_text(text)
        path = root/'compact-partial-p.bin'
        with path.open('r+b') as stream:array.array('d', [123.]).tofile(stream)
        with self.assertRaisesRegex(ValueError, 'Independent selected left P mismatch'):read()
