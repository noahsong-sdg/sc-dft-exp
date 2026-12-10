"""Own one matched 2 K 64-row P qualification, never a full norm proof."""
import hashlib
import json
import math
from pathlib import Path
import shutil

from compact_defect_state import HEADER
from compact_p_readback import qualification
from compact_tile_material import accepted
from compact_tile_readback import controls as coefficient_controls
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
import temperature_compact_controls_build as build
from temperature_z_run import expected_beta

R = Path(__file__).resolve().parent
SOURCES = ('temperature_compact_p_material.py', 'compact_p_readback.py',
           'compact_tile_readback.py', 'macos_native_guard_v2.py')
OUTPUTS = ('compact-p.meta', 'compact-p.bin', 'split/compact-p.meta',
           'split/compact-p.bin', 'compact-P-qualification.txt', 'compact-P-progress.txt',
           'compact-partial-p.bin', 'compact-kernel-1.bin', 'compact-kernel-2.bin')


def parents(manifest, result):
    bm, br, pins = accepted(manifest, result, 'build', 'temperature-compact-build-result.json')
    if (bm['phase'] != 'P' or br['phase'] != 'P' or br['fresh_compile_count'] != 20
            or br['build_plan_matches_console'] is not True or br['cache_checks'] != 902
            or br['cache_all_bitwise_equal'] is not True
            or br['historical_custom_objects_used'] is not False
            or br['material_runtime_qualified'] is not False):
        raise ValueError('Unqualified matched P control build')
    qe, closure = build.parent(bm['inverse_manifest'], bm['inverse_result'])
    if str(qe) != bm['qe_root'] or any(pins.get(k) != v for k, v in closure.items()):
        raise ValueError('Incomplete matched P inverse closure')
    root = Path(bm['cwd'])
    require(pins, (R/'temperature_compact_controls_build.py', R/'temperature_compact_controls.mk',
                   *build.sources('P').values(), root/'build-plan.txt', root/'temperature-compact.x'))
    plan = (root/'build-plan.txt').read_text()
    build.plan_check(plan, pins, 'P', qe)
    if (root/'prospective-build-plan.txt').read_bytes() != (root/'build-plan.txt').read_bytes():
        raise ValueError('Different prospective P control build plan')
    im, ir, inverse_pins = accepted(bm['inverse_manifest'], bm['inverse_result'],
                                  'inverse', 'temperature-inverse-readback.json')
    if any(pins.get(k) != v for k, v in inverse_pins.items()):
        raise ValueError('Incomplete matched P state closure')
    compact = Path(im['cwd']); fullpath = Path(im['source_manifest'])
    full = json.loads(fullpath.read_text()); native = Path(full['cwd'])/'native.in'
    startup = (Path(full['cwd'])/'temperature-residual-control.in').read_text().splitlines()
    meta = (compact/'compact-state.meta').read_text().splitlines()
    counts = [66867, 67940, 67940, 58]; beta = expected_beta(2)
    if (len(meta) != 6 or meta[0] != HEADER or list(map(int, meta[1].split())) != counts
            or float(meta[2]) != beta or ir['beta'] != beta
            or meta[3] != im['operator_sha256'] or meta[5] != digest(fullpath)
            or len(startup) != 7 or startup[0] != 'temperature-2K-full-residual-v1'
            or startup[4] != meta[3] or startup[5] != im['action_context_sha256']
            or startup[6] != 'full'):
        raise ValueError('Different matched 2 K compact startup/state')
    candidate = Path(startup[3]); completed = Path(startup[2]); geometry = Path(startup[1])
    libraries = [qe.parent/'lapack-build/lib'/name for name in ('liblapack.a', 'libblas.a')]
    bindings = {name:compact/name for name in ('compact-state.meta', 'compact-q.bin',
                'compact-u.bin', 'compact-state.bin', 'compact-w.bin')}
    bindings.update(native_input=native, executable=root/'temperature-compact.x',
                    candidate_metadata=candidate/'temperature-candidate.meta',
                    candidate_payload=candidate/'temperature-candidate.bin',
                    Z_metadata=completed/'full-z.meta', Z_payload=completed/'full-z.bin')
    require(pins, (fullpath, Path(full['cwd'])/'temperature-residual-control.in',
                   *bindings.values(), *libraries))
    description = dict(schema='temperature-2K-compact-P-dependencies-v1', counts=counts,
                       beta_binary64_hex=beta.hex(), native_grid=[100, 10, 50],
                       operator_sha256=meta[3], padded_candidate_sha256=meta[4],
                       source_manifest_sha256=meta[5], build_result=identity(Path(result).absolute()),
                       files={k:identity(v) for k, v in bindings.items()},
                       reference_libraries=[identity(p) for p in libraries],
                       geometry_root=str(geometry), completed_Z_root=str(completed),
                       candidate_root=str(candidate), native_tile_width=32,
                       normalization='P=Q^T D A; normalized occupation derivative; finite-T native weights')
    fp = hashlib.sha256(json.dumps(description, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    start = '\n'.join(('temperature-2K-compact-start-v1', *startup[1:5]))+'\n'
    return dict(compact=str(compact), executable=str(bindings['executable']), native=str(native),
                meta=meta, counts=counts, beta=beta, fingerprint=fp, dependencies=description,
                startup=start, pins=pins)


def controls(data, root):
    return {'temperature-compact-start.in':data['startup'],
            'seed-control.in':str(root)+'\n'+data['meta'][3]+'\n',
            'compact-P-control.in':'\n'.join(('ordered-compact-P-pass-v1', data['compact'],
                str(data['counts'][3]), *data['meta'][3:], data['fingerprint'], '-', '0 64', 'qualify'))+'\n',
            'compact-P-context.json':json.dumps(data['dependencies'], indent=2, allow_nan=False)+'\n'}


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh matched P pilot root required')
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    data = parents(mp, rp); pins = dict(data['pins'])
    for path in (mp, rp, *(R/name for name in SOURCES)):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting matched P pilot source')
        pins[str(path)] = item
    root.mkdir(parents=True); (root/'split').mkdir()
    for source, name in ((data['executable'], 'compact-P-native.x'), (data['native'], 'native.in')):
        shutil.copy2(source, root/name)
    for name, text in controls(data, root).items():(root/name).write_text(text)
    for name in ('compact-P-native.x', 'native.in', *controls(data, root)):
        pins[str(root/name)] = identity(root/name)
    m = dict(cwd=str(root), command=[str(root/'compact-P-native.x'), '-in', str(root/'native.in')],
             build_manifest=str(mp), build_result=str(rp), files=list(pins.values()),
             fingerprint=data['fingerprint'], counts=data['counts'], beta=data['beta'], temperature_kelvin=2,
             guard_seconds=90, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m)
    (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def analyze(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd'])
    pins = check_pins(m); data = parents(m['build_manifest'], m['build_result'])
    if (any(pins.get(k) != v for k, v in data['pins'].items())
            or mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or m['fingerprint'] != data['fingerprint'] or m['counts'] != data['counts']
            or m['beta'] != data['beta'] or m['temperature_kelvin'] != 2
            or m['command'] != [str(root/'compact-P-native.x'), '-in', str(root/'native.in')]
            or m['guard_seconds'] != 90 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different matched P pilot owner/context/limits')
    require(pins, (Path(m['build_manifest']), Path(m['build_result']), *(R/name for name in SOURCES),
                   *(root/name for name in ('compact-P-native.x', 'native.in', *controls(data, root)))))
    for name, text in controls(data, root).items():
        if (root/name).read_text() != text:raise ValueError('Different matched P pilot control')
    for source, name in ((data['executable'], 'compact-P-native.x'), (data['native'], 'native.in')):
        if digest(Path(source)) != digest(root/name):raise ValueError('Different matched P native input/executable')
    receipt = json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status'] != 'PASS' or receipt['exit'] != 0 or receipt['error'] is not None
            or receipt['command'] != m['command'] or receipt['cwd'] != m['cwd']
            or receipt['guard_source_sha256'] != m['guard_source_sha256']
            or receipt['continuous_deadline_s'] != 90
            or not math.isfinite(receipt['wall_s']) or not 0 < receipt['wall_s'] < 90
            or any(not 0 <= receipt[k] <= m['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes', 'sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase'] != 'completed'):
        raise ValueError('Unaccepted matched P pilot receipt')
    console = (root/'results/material/console.log').read_text()
    if (console.count('COMPACT_P_PASS_COMPLETE') != 1
            or console.count('TEMPERATURE_2K_COMPACT_START_PASS') != 1
            or 'INCOMPLETE P; no coefficient or norm acceptance' not in console):
        raise ValueError('Incomplete matched P pilot console')
    coefficients = coefficient_controls(root, data['compact'], *data['counts'][:2],
                                        data['counts'][3], data['beta'])
    checked = qualification(root, data['counts'][:2], data['counts'][3], data['fingerprint'],
                            digest(root/'compact-partial-p.bin'))
    # This is a duplicate checked with selected coefficients, not an independently
    # accepted complete material P. Do not inherit the historical helper's label.
    checked['controlled_partial_P_bitwise_equal'] = checked.pop('accepted_partial_P_bitwise_equal')
    outputs = {name:identity(root/name) for name in OUTPUTS}
    check_pins(m)
    return dict(terminal_guard_pass=True, inputs_unchanged=True, manifest_sha256=digest(mp),
                receipt=receipt, verified_input_count=len(pins), fingerprint=data['fingerprint'],
                temperature_kelvin=2, rank=data['counts'][3], material_restart_qualified=True,
                **coefficients, **checked, outputs=outputs, independent_kernel_evaluation=False,
                full_space_conditioning_verified=False, conditioned_gap_error_bounded=False,
                physical_response_verified=False)
