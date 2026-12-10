"""Own one fresh matched2K native64-row cross pilot; never a full norm proof."""
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from native_cross_pilot_readback import check
import temperature_cross_projection_build as build
from temperature_cross_projection_combined import parents as combined_parents
from temperature_compact_p_material import parents as startup_parent

R = Path(__file__).resolve().parent
SOURCES = ('temperature_native_cross_pilot.py', 'native_cross_pilot_readback.py', 'macos_native_guard_v2.py')
OUTPUTS = ('cross-h.bin', 'cross-g.bin', 'cross-amax.bin', 'cross-summary.bin',
           'cross-checkpoint.meta', 'cross-progress.txt', 'cross-kernel-1.bin', 'cross-kernel-2.bin')


def parents(build_manifest, build_result, reference_manifest, reference_result):
    bm, br, pins = accepted(build_manifest, build_result, 'build', 'native-cross-build-result.json')
    if (bm['phase'] != 'cross' or br['phase'] != 'cross' or br['fresh_compile_count'] != 19
            or br['cache_checks'] != 902 or br['build_plan_matches_console'] is not True
            or br['historical_custom_objects_used'] is not False or br['material_runtime_qualified'] is not False
            or br.get('independent_persisted_recheck') is not True or br.get('source_ci') != bm.get('source_ci')
            or bm.get('source_ci', {}).get('conclusion') != 'success'):
        raise ValueError('Unaccepted native cross source build')
    qe, closure = build.parent(bm['inverse_manifest'], bm['inverse_result'])
    if str(qe) != bm['qe_root'] or any(pins.get(k) != v for k, v in closure.items()):
        raise ValueError('Different native cross build parent')
    build.plan_check((Path(bm['cwd'])/'build-plan.txt').read_text(), pins, 'cross', qe)
    cm, cr, prior = accepted(reference_manifest, reference_result, 'projection', 'combined-projection-readback.json')
    data = combined_parents(cm['parent_manifest'], cm['parent_result'])
    measured = cr.get('measured', {})
    if (cm['counts'] != [66867, 67940] or cm['rank'] != 58 or cm['stopat'] != 64
            or cr.get('independent_persisted_recheck') is not True or cr.get('source_ci') != cm.get('source_ci')
            or cr.get('native_kernels_evaluated') is not False or measured.get('weighted_square_controls') != 4
            or any(measured.get('projections', {}).get(k, {}).get('independent_coefficients') != 18
                   or measured.get('projections', {}).get(k, {}).get('all_coefficients_compared') != 58*sum(cm['counts'])
                   for k in ('h', 'g'))
            or cm.get('source_ci', {}).get('conclusion') != 'success'
            or any(cm[k] != v for k, v in data.items() if k != 'pins')
            or any(prior.get(k) != v for k, v in data['pins'].items())):
        raise ValueError('Unaccepted native cross comparison parent')
    for k, v in prior.items():
        if k in pins and pins[k] != v:raise ValueError('Conflicting native cross parent identities')
        pins[k] = v
    pilot_path = R/'temperature_compact_P_pilot001_manifest.json'; require(pins, (pilot_path,))
    pilot = json.loads(pilot_path.read_text())
    old_build = Path(pilot['build_manifest']); require(pins, (old_build,))
    if json.loads(old_build.read_text())['inverse_manifest'] != bm['inverse_manifest']:
        raise ValueError('Different native cross inverse context')
    startup = startup_parent(pilot['build_manifest'], pilot['build_result'])
    if (Path(cm['upath']).parent != Path(startup['compact'])
            or cm['statepath'] != str(Path(startup['compact'])/'compact-state.bin')
            or cm['beta'] != startup['beta'] or cm['counts'] != startup['counts'][:2]
            or any(Path(p).parent != Path(pilot['cwd']) for p in cm['kernels'])
            or any(pins.get(k) != v for k, v in startup['pins'].items())):
        raise ValueError('Different native cross startup/factor context')
    exe = Path(bm['cwd'])/'temperature-cross-projection.x'
    require(pins, (exe, Path(cm['cpath']), Path(cm['cwd'])/'combined-h.bin',
                   Path(cm['cwd'])/'combined-g.bin', Path(cm['cwd'])/'combined-raw.bin'))
    dependencies = dict(schema='native-cross-pilot-dependencies-v1', startup=startup['dependencies'],
        build_result=identity(Path(build_result).absolute()), reference_result=identity(Path(reference_result).absolute()),
        executable=identity(exe), C=identity(Path(cm['cpath'])), stopat=64)
    fingerprint = hashlib.sha256(json.dumps(dependencies, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return dict(compact=startup['compact'], executable=str(exe), native=startup['native'], startup=startup['startup'],
                meta=startup['meta'], counts=cm['counts'], rank=58, beta=cm['beta'], cpath=cm['cpath'],
                statepath=cm['statepath'], reference=cm['cwd'], kernels=cm['kernels'],
                fingerprint=fingerprint, dependencies=dependencies, pins=pins)


def controls(data, root):
    return {'temperature-compact-start.in': data['startup'],
            'seed-control.in': str(root)+'\n'+data['meta'][3]+'\n',
            'cross-projection-control.in': '\n'.join(('ordered-cross-projection-pass-v1', data['compact'],
                data['cpath'], str(data['rank']), *data['meta'][3:], data['fingerprint'], '64'))+'\n',
            'cross-context.json': json.dumps(data['dependencies'], indent=2, allow_nan=False)+'\n'}


def stage(build_manifest, build_result, reference_manifest, reference_result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh native cross pilot root required')
    paths = [Path(p).absolute() for p in (build_manifest, build_result, reference_manifest, reference_result)]
    data = parents(*paths); pins = dict(data['pins'])
    for path in (*paths, *(R/name for name in SOURCES)):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting native cross pilot source')
        pins[str(path)] = item
    root.mkdir(parents=True)
    for source, name in ((data['executable'], 'cross-native.x'), (data['native'], 'native.in')):
        shutil.copy2(source, root/name)
    for name, text in controls(data, root).items():(root/name).write_text(text)
    for name in ('cross-native.x', 'native.in', *controls(data, root)):pins[str(root/name)] = identity(root/name)
    m = {k:v for k, v in data.items() if k != 'pins'}
    m.update(cwd=str(root), command=[str(root/'cross-native.x'), '-in', str(root/'native.in')],
        build_manifest=str(paths[0]), build_result=str(paths[1]), reference_manifest=str(paths[2]), reference_result=str(paths[3]),
        files=list(pins.values()), temperature_kelvin=2, guard_seconds=60, launch_normal_seconds=120,
        group_rss_cap_bytes=3221225472, guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m); (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def analyze(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd']); pins = check_pins(m)
    data = parents(*(m[k] for k in ('build_manifest', 'build_result', 'reference_manifest', 'reference_result')))
    if (mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or any(pins.get(k) != v for k, v in data['pins'].items())
            or any(m[k] != v for k, v in data.items() if k != 'pins')
            or m['command'] != [str(root/'cross-native.x'), '-in', str(root/'native.in')]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 60 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different native cross pilot context/limits')
    require(pins, (*(R/name for name in SOURCES), *(root/name for name in ('cross-native.x', 'native.in', *controls(data, root)))))
    for name, text in controls(data, root).items():
        if (root/name).read_text() != text:raise ValueError('Different native cross pilot control')
    for source, name in ((data['executable'], 'cross-native.x'), (data['native'], 'native.in')):
        if digest(Path(source)) != digest(root/name):raise ValueError('Different native cross executable/input')
    receipt = json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status'] != 'PASS' or receipt['exit'] != 0 or receipt['error'] is not None
            or receipt['command'] != m['command'] or receipt['cwd'] != m['cwd']
            or receipt['guard_source_sha256'] != m['guard_source_sha256'] or receipt['continuous_deadline_s'] != 60
            or not math.isfinite(receipt['wall_s']) or not 0 < receipt['wall_s'] < 60
            or any(not 0 <= receipt[k] <= m['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes', 'sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase'] != 'completed'):
        raise ValueError('Unaccepted native cross pilot receipt')
    console = (root/'results/material/console.log').read_text()
    if (console.count('NATIVE_CROSS_SUMMARY_COMPLETE') != 1 or console.count('TEMPERATURE_2K_COMPACT_START_PASS') != 1
            or not re.search(r'NATIVE_CROSS_SUMMARY_COMPLETE rows=\s*64\s+left=\s*'+str(data['counts'][0]), console)
            or 'opposite orientation incomplete' not in console):raise ValueError('Incomplete native cross pilot console')
    measured = check(root, data['reference'], data['statepath'], data['kernels'], data['counts'], data['rank'],
                     data['beta'], data['fingerprint'], data['meta'][3:])
    check_pins(m)
    return dict(terminal_guard_pass=True, inputs_unchanged=True, manifest_sha256=digest(mp), receipt=receipt,
        fingerprint=data['fingerprint'], verified_input_count=len(pins), measured=measured,
        outputs={name:identity(root/name) for name in OUTPUTS}, independent_kernel_evaluation=False,
        material_restart_qualified=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
