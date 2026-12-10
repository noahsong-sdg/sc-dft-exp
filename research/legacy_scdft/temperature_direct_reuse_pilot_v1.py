"""Own one paired workspace/locality direct64LEFT pilot; no norm or response adoption."""
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

from compact_tile_material import accepted
from direct_point_input_v1 import prepare, identity as direct_identity
from direct_projection_pilot_controls_v1 import check
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from native_weight_readback import check as weight_check
import temperature_direct_reuse_build_v1 as build

R = Path(__file__).resolve().parent
SOURCES = ('temperature_direct_reuse_pilot_v1.py', 'direct_projection_pilot_controls_v1.py',
           'direct_point_input_v1.py', 'native_weight_readback.py', 'macos_native_guard_v2.py')
OUTPUTS = ('direct-g.bin', 'direct-amax.bin', 'direct-summary.bin', 'direct-checkpoint.meta',
           'direct-progress.txt', 'direct-weights.bin', 'direct-column-square.bin',
           'direct-kernel-1.bin', 'direct-kernel-2.bin', 'direct-right-kernels.bin')
PARENTS = ('build_manifest', 'build_result', 'full_manifest', 'full_result',
           'point_manifest', 'point_result', 'point_validation')


def merge(pins, records):
    for path, item in records.items():
        if path in pins and pins[path] != item:
            raise ValueError('Conflicting direct pilot identity')
        pins[path] = item


def parents(build_manifest, build_result, full_manifest, full_result,
            point_manifest, point_result, point_validation):
    bm, br, pins = accepted(build_manifest, build_result, 'build', 'native-direct-build-result.json')
    if (bm['phase'] != 'direct-reuse-v1' or br['phase'] != 'direct-reuse-v1'
            or br['fresh_compile_count'] != 19 or br['cache_checks'] != 902
            or br['build_plan_matches_console'] is not True
            or br['historical_custom_objects_used'] is not False
            or br.get('cache_all_bitwise_equal') is not True
            or br.get('material_runtime_qualified') is not False
            or br.get('independent_persisted_recheck') is not True
            or br.get('source_ci') != bm.get('source_ci')
            or bm.get('source_ci', {}).get('conclusion') != 'success'):
        raise ValueError('Unqualified direct source build')
    qe, closure = build.parent(bm['inverse_manifest'], bm['inverse_result'])
    if str(qe) != bm['qe_root'] or any(pins.get(k) != v for k, v in closure.items()):
        raise ValueError('Different direct build inverse closure')
    build.plan_check((Path(bm['cwd'])/'build-plan.txt').read_text(), pins, 'direct-reuse-v1', qe)
    fm, fr, prior = accepted(full_manifest, full_result, 'material', 'native-joint-full-readback.json')
    measured = fr.get('measured', {})
    if (fm['counts'] != [66867, 67940] or fm['rank'] != 58 or fm['temperature_kelvin'] != 2
            or fm['stopat'] != fm['counts'][0] or measured.get('complete_summaries') is not True
            or measured.get('completed_left_rows') != fm['stopat']
            or measured.get('native_weight_error_bound', {}).get('all_native_weights_compared') != sum(fm['counts'])
            or fr.get('independent_persisted_recheck') is not True
            or fr.get('source_ci') != fm.get('source_ci')
            or fm.get('source_ci', {}).get('conclusion') != 'success'):
        raise ValueError('Unqualified full material comparison parent')
    merge(pins, prior)
    old_build = Path(fm['build_manifest']); require(pins, (old_build,))
    if json.loads(old_build.read_text())['inverse_manifest'] != bm['inverse_manifest']:
        raise ValueError('Different direct and retained material inverse context')
    pm = json.loads(Path(point_manifest).read_text())
    pr = json.loads(Path(point_result).read_text())
    pv = json.loads(Path(point_validation).read_text())
    merge(pins, check_pins(pm))
    gm_path, gr_path = Path(pm['parent_manifest']), Path(pm['parent_result'])
    gm, gr = json.loads(gm_path.read_text()), json.loads(gr_path.read_text())
    merge(pins, check_pins(gm))
    if (pr['manifest'] != identity(Path(point_manifest)) or pr['parent'] != identity(gr_path)
            or gr['manifest'] != identity(gm_path) or gm['upath'] != fm['upath']
            or gm['counts'] != fm['counts'] or gm['rank'] != fm['rank']
            or pr['counts'] != fm['counts'] or pr['directions'] != fm['rank']
            or pv['parent'] != identity(Path(point_result)) or pv['points'] != pr['points']
            or pv['all_entries_checked'] != fm['rank']*sum(fm['counts'])
            or pv.get('full_state_coverage') is not True
            or pv.get('serialization_midpoints_global_maxima_and_minimal_outward_errors_pass') is not True
            or pv.get('source_helper_not_called') is not True
            or pv['blocks'] != [dict(side=i+1, states=count, point_maxima_match=True,
                minimal_outward_formation_errors_match=True) for i, count in enumerate(fm['counts'])]):
        raise ValueError('Unqualified point-factor lineage or full serialization validation')
    # Inherit original interval formation scope; do not claim to repeat all U*S.
    if identity(Path(pr['points']['path'])) != pr['points']:
        raise ValueError('Changed direction-fast point factors')
    paths = [Path(p).absolute() for p in (build_manifest, build_result, full_manifest, full_result,
              point_manifest, point_result, point_validation)]
    baseline_m, baseline_r, baseline_pins = accepted(R/'direct_projection_pilot001_manifest.json',
        R/'direct_projection_pilot001_result.json', 'material', 'native-direct-pilot-readback.json')
    if (baseline_r.get('independent_persisted_recheck') is not True
            or baseline_r.get('source_ci') != baseline_m.get('source_ci')
            or baseline_m.get('source_ci', {}).get('conclusion') != 'success'
            or any(baseline_m[k] != fm[k] for k in ('counts', 'rank', 'beta', 'statepath', 'meta'))
            or baseline_m['point_result'] != str(paths[5])
            or baseline_r.get('measured', {}).get('all_summary_entries_checked') is not True
            or baseline_r.get('measured', {}).get('right_input_columns_complete') is not False):
        raise ValueError('Unqualified paired direct baseline')
    merge(pins, baseline_pins)
    baseline_g = Path(baseline_m['cwd'])/'direct-g.bin'; require(pins, (baseline_g,))
    exe = Path(bm['cwd'])/'temperature-direct-projection.x'
    fullroot = Path(fm['cwd'])
    references = [fullroot/name for name in ('cross-kernel-1.bin', 'cross-kernel-2.bin', 'cross-weights.bin')]
    require(pins, (exe, Path(fm['native']), Path(fm['statepath']), Path(fm['weight_reference']), *references))
    merge(pins, {str(p): identity(p) for p in (*paths, gm_path, gr_path, Path(pr['points']['path']))})
    return dict(executable=str(exe), native=fm['native'], startup=fm['startup'], meta=fm['meta'],
                counts=fm['counts'], rank=fm['rank'], beta=fm['beta'], statepath=fm['statepath'],
                point_result=str(paths[5]), points=pr['points'], weight_reference=fm['weight_reference'],
                reference=[str(p) for p in references], baseline_g=str(baseline_g), pins=pins)


def inputs(data, root):
    return prepare(root, parent=direct_identity(Path(data['point_result'])),
                   state=direct_identity(Path(data['statepath'])),
                   counts=[*data['counts'], max(data['counts'])], beta=data['beta'],
                   identities=data['meta'][3:], stopat=64)


def controls(data, root):
    return {'temperature-compact-start.in': data['startup'],
            'seed-control.in': str(root)+'\n'+data['meta'][3]+'\n'}


def stage(build_manifest, build_result, full_manifest, full_result, point_manifest,
          point_result, point_validation, destination, *, native_total_before_s, native_cap_s):
    if (any(type(x) not in (int, float) or not math.isfinite(x) or x < 0
            for x in (native_total_before_s, native_cap_s))
            or native_total_before_s+60 > native_cap_s):
        raise ValueError('Pilot requires an accounted 60-second reservation')
    paths = [str(Path(p).absolute()) for p in (build_manifest, build_result, full_manifest,
             full_result, point_manifest, point_result, point_validation)]
    data = parents(*paths); pins = dict(data['pins']); root = Path(destination).resolve()
    if root.exists():
        raise ValueError('Fresh direct material pilot root required')
    merge(pins, {str(R/name): identity(R/name) for name in SOURCES})
    root.mkdir(parents=True)
    prepared = inputs(data, root)
    merge(pins, {v['path']: v for v in prepared['pins']})
    for source, name in ((data['executable'], 'direct-native.x'), (data['native'], 'native.in')):
        shutil.copy2(source, root/name)
    for name, text in controls(data, root).items():
        (root/name).write_text(text)
    merge(pins, {str(root/name): identity(root/name) for name in
                ('direct-native.x', 'native.in', *controls(data, root))})
    m = {k: v for k, v in data.items() if k != 'pins'}
    m.update(dict(zip(PARENTS, paths)))
    m.update(cwd=str(root), command=[str(root/'direct-native.x'), '-in', str(root/'native.in')],
             files=list(pins.values()), fingerprint=prepared['fingerprint'], temperature_kelvin=2,
             guard_seconds=60, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__,
             new_native_total_before_s=native_total_before_s, admitted_native_cap_s=native_cap_s)
    check_pins(m)
    (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def checkpoint(root, data, fingerprint):
    lines = (root/'direct-checkpoint.meta').read_text().splitlines()
    pr = json.loads(Path(data['point_result']).read_text())
    expected_bounds = [list(pair) for block in pr['blocks']
                       for pair in zip(block['point_maxima'], block['formation_error_maxima'])]
    if (len(lines) != 7+2*data['rank']
            or lines[0] != 'ordered-direct-projection-checkpoint-v1; no resume or norm adoption'
            or lines[1] != fingerprint
            or list(map(int, lines[2].split())) != [*data['counts'], data['rank'], 64]
            or lines[3:6] != data['meta'][3:] or float(lines[6]) != data['beta']
            or [list(map(float, line.split())) for line in lines[7:]] != expected_bounds):
        raise ValueError('Different direct checkpoint coverage or bounds')
    rows = [list(map(float, line.split())) for line in (root/'direct-progress.txt').read_text().splitlines()]
    if (len(rows) != 2 or any(len(row) != 4 or not all(map(math.isfinite, row))
            or row[:2] != [completed, data['counts'][0]] or min(row[2:]) < 0
            for row, completed in zip(rows, (32, 64)))
            or any(rows[1][k] < rows[0][k] for k in (2, 3))):
        raise ValueError('Different direct progress coverage or CPU times')
    return rows[-1][2:]


def analyze(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd'])
    pins = check_pins(m); data = parents(*(m[k] for k in PARENTS))
    if (mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or any(pins.get(k) != v for k, v in data['pins'].items())
            or any(m[k] != v for k, v in data.items() if k != 'pins')
            or m['command'] != [str(root/'direct-native.x'), '-in', str(root/'native.in')]
            or m['temperature_kelvin'] != 2 or m['guard_seconds'] != 60 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')
            or not 0 <= m['new_native_total_before_s'] <= m['admitted_native_cap_s']-60):
        raise ValueError('Different direct pilot context or limits')
    require(pins, (*(R/name for name in SOURCES), *(root/name for name in
            ('direct-native.x', 'native.in', 'direct-point-input.in', 'direct-basis-bounds.bin', *controls(data, root)))))
    with tempfile.TemporaryDirectory() as temporary:
        temp = Path(temporary).resolve(); prepared = inputs(data, temp)
        control = (temp/'direct-point-input.in').read_text().replace(str(temp/'direct-basis-bounds.bin'), str(root/'direct-basis-bounds.bin'))
        if (prepared['fingerprint'] != m['fingerprint'] or (root/'direct-point-input.in').read_text() != control
                or (root/'direct-basis-bounds.bin').read_bytes() != (temp/'direct-basis-bounds.bin').read_bytes()):
            raise ValueError('Different authenticated direct inputs')
    for name, text in controls(data, root).items():
        if (root/name).read_text() != text:
            raise ValueError('Different direct startup control')
    for source, name in ((data['executable'], 'direct-native.x'), (data['native'], 'native.in')):
        if digest(Path(source)) != digest(root/name):
            raise ValueError('Different direct executable or input')
    receipt = json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status'] != 'PASS' or receipt['exit'] != 0 or receipt['error'] is not None
            or receipt['command'] != m['command'] or receipt['cwd'] != m['cwd']
            or receipt['guard_source_sha256'] != m['guard_source_sha256'] or receipt['continuous_deadline_s'] != 60
            or not math.isfinite(receipt['wall_s']) or not 0 < receipt['wall_s'] < 60
            or any(not 0 <= receipt[k] <= m['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes', 'sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase'] != 'completed'):
        raise ValueError('Unaccepted direct pilot receipt')
    console = (root/'results/material/console.log').read_text()
    if (console.count('NATIVE_DIRECT_CROSS_COMPLETE') != 1 or console.count('TEMPERATURE_2K_COMPACT_START_PASS') != 1
            or not re.search(r'NATIVE_DIRECT_CROSS_COMPLETE rows=\s*64\s+left=\s*'+str(data['counts'][0])+r'\s*$', console, re.M)
            or console.count('PARTIAL DIRECT; RIGHT input columns incomplete; no norm acceptance') != 1):
        raise ValueError('Incomplete direct pilot console')
    times = checkpoint(root, data, m['fingerprint'])
    for name, reference in zip(('direct-kernel-1.bin', 'direct-kernel-2.bin', 'direct-weights.bin'), data['reference']):
        if digest(root/name) != digest(Path(reference)):
            raise ValueError('Different regenerated direct kernel or weights')
    if digest(root/'direct-g.bin') != digest(Path(data['baseline_g'])):
        raise ValueError('Paired projection bytes differ')
    measured = check(root, state=data['statepath'], points=data['points']['path'],
                     left=data['counts'][0], right=data['counts'][1], rank=data['rank'])
    if times != [measured['kernel_cpu_s'], measured['direct_and_summary_cpu_s']]:
        raise ValueError('Different progress and summary CPU times')
    _, weights = weight_check(root/'direct-weights.bin', Path(data['weight_reference']), sum(data['counts']))
    measured['native_weight_error_bound'] = weights
    measured['all_paired_projection_entries_bitwise_equal'] = data['rank']*sum(data['counts'])
    check_pins(m)
    return dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp),
                receipt=receipt, fingerprint=m['fingerprint'], verified_input_count=len(pins), measured=measured,
                outputs={name: identity(root/name) for name in OUTPUTS},
                independent_kernel_evaluation=False, full_space_norm_certified=False,
                conditioned_gap_error_bounded=False, physical_response_verified=False)
