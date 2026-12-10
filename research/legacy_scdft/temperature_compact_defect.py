"""Own matched 2 K selected full-row defect diagnostics, not a norm certificate."""
import json
import math
from pathlib import Path
import shutil

from compact_defect_readback import controls as row_controls
from compact_p_readback import integers, records, timings
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from temperature_complete_p_action import analyze as action_readback
import temperature_compact_controls_build as build

R = Path(__file__).resolve().parent
SOURCES = ('temperature_compact_defect.py', 'temperature_complete_p_action.py',
           'compact_p_field_action.py', 'compact_defect_readback.py', 'macos_native_guard_v2.py')
COPIED = ('native.in', 'temperature-compact-start.in')
OUTPUTS = ('compact-c.bin', 'compact-defect-rows.bin', 'defect-kernel-left.bin',
           'defect-kernel-right.bin', 'compact-defect.meta', 'compact-defect-progress.txt')


def parents(p_manifest, p_result, action_result, build_manifest, build_result):
    mp, rp, ap, bmp, brp = [Path(p).absolute() for p in
                           (p_manifest, p_result, action_result, build_manifest, build_result)]
    checked = action_readback(mp, rp); action = json.loads(ap.read_text())
    if (any(action.get(k) != v for k, v in checked.items())
            or set(action)-set(checked) != {'postprocessing_cost'}
            or checked['independent_full_P_action_controls_passed'] is not True
            or checked['checked_input_fields'] != 1 or checked['held_out_direction_claimed'] is not False):
        raise ValueError('Unaccepted matched P saved-field controls')
    p = json.loads(mp.read_text()); recorded = json.loads(rp.read_text()); pins = check_pins(p)
    bm, br, bp = accepted(bmp, brp, 'build', 'temperature-compact-build-result.json')
    if (p['counts'] != [66867, 67940, 67940, 58] or p['temperature_kelvin'] != 2
            or bm['phase'] != 'defect' or br['phase'] != 'defect' or br['fresh_compile_count'] != 20
            or br['build_plan_matches_console'] is not True or br['cache_checks'] != 902
            or br['cache_all_bitwise_equal'] is not True or br['historical_custom_objects_used'] is not False
            or br['material_runtime_qualified'] is not False):
        raise ValueError('Unqualified matched 2 K defect build/state')
    def bound(path):
        path = Path(path); require(pins, (path,)); return json.loads(path.read_text())
    pilot = bound(p['predecessor_manifest']); pbuild = bound(pilot['build_manifest'])
    if any(bm[k] != pbuild[k] for k in ('inverse_manifest', 'inverse_result', 'qe_root')):
        raise ValueError('Different defect inverse/build parent')
    for path, item in bp.items():
        if path in pins and pins[path] != item:raise ValueError('Conflicting matched defect closure')
        pins[path] = item
    qe, closure = build.parent(bm['inverse_manifest'], bm['inverse_result'])
    if str(qe) != bm['qe_root'] or any(pins.get(k) != v for k, v in closure.items()):
        raise ValueError('Incomplete matched defect inverse closure')
    buildroot = Path(bm['cwd'])
    require(pins, (R/'temperature_compact_controls_build.py', R/'temperature_compact_controls.mk',
                   *build.sources('defect').values(), buildroot/'temperature-compact.x',
                   buildroot/'build-plan.txt', buildroot/'prospective-build-plan.txt'))
    plan = (buildroot/'build-plan.txt').read_text()
    build.plan_check(plan, pins, 'defect', qe)
    if plan != (buildroot/'prospective-build-plan.txt').read_text():
        raise ValueError('Different prospective defect build plan')
    source = Path(p['cwd']); require(pins, (source/'compact-P-control.in',))
    compact = Path((source/'compact-P-control.in').read_text().splitlines()[1])
    require(pins, (compact/name for name in ('compact-state.meta', 'compact-state.bin',
                                          'compact-q.bin', 'compact-u.bin', 'compact-w.bin')))
    paths = (mp, rp, ap, bmp, brp, source/'run-manifest.json', source/'campaign_launch_watch.json',
             source/'results/material/receipt.json', source/'results/material/console.log',
             *(source/name for name in recorded['outputs']), *(Path(p) for p in checked['bindings']),
             *(R/name for name in SOURCES))
    for path in paths:
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Changed matched defect parent')
        pins[str(path)] = item
    return p, dict(cwd=str(compact)), bm, pins


def controls(root, p, prep):
    meta = (Path(prep['cwd'])/'compact-state.meta').read_text().splitlines()
    return {'seed-control.in':str(root)+'\n'+meta[3]+'\n',
            'compact-defect-control.in':'\n'.join(('compact-full-defect-v1', prep['cwd'],
                str(p['counts'][3]), *meta[3:], p['fingerprint'], p['cwd'], '64 64'))+'\n'}


def stage(p_manifest, p_result, action_result, build_manifest, build_result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh matched defect root required')
    args = [str(Path(p).absolute()) for p in (p_manifest, p_result, action_result, build_manifest, build_result)]
    p, prep, bm, pins = parents(*args); pins = dict(pins); root.mkdir(parents=True)
    for name in COPIED:shutil.copy2(Path(p['cwd'])/name, root/name)
    shutil.copy2(Path(bm['cwd'])/'temperature-compact.x', root/'compact-defect-native.x')
    for name, text in controls(root, p, prep).items():(root/name).write_text(text)
    for name in (*COPIED, 'compact-defect-native.x', *controls(root, p, prep)):
        pins[str(root/name)] = identity(root/name)
    m = dict(zip(('p_manifest', 'p_result', 'action_result', 'build_manifest', 'build_result'), args))
    m.update(cwd=str(root), command=[str(root/'compact-defect-native.x'), '-in', str(root/'native.in')],
             files=list(pins.values()), counts=p['counts'], fingerprint=p['fingerprint'],
             temperature_kelvin=2, stops=[64, 64], guard_seconds=90, launch_normal_seconds=120,
             group_rss_cap_bytes=3221225472, guard_source_sha256=digest(R/'macos_native_guard_v2.py'),
             scope=__doc__)
    check_pins(m); (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def analyze(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd']); pins = check_pins(m)
    p, prep, bm, closure = parents(*(m[k] for k in
                                   ('p_manifest', 'p_result', 'action_result', 'build_manifest', 'build_result')))
    if (any(pins.get(k) != v for k, v in closure.items()) or m['temperature_kelvin'] != 2
            or mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or m['counts'] != p['counts'] or m['fingerprint'] != p['fingerprint'] or m['stops'] != [64, 64]
            or m['command'] != [str(root/'compact-defect-native.x'), '-in', str(root/'native.in')]
            or m['guard_seconds'] != 90 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different matched defect owner/context/limits')
    require(pins, (*(R/name for name in SOURCES),
                   *(root/name for name in (*COPIED, 'compact-defect-native.x', *controls(root, p, prep)))))
    for name, text in controls(root, p, prep).items():
        if (root/name).read_text() != text:raise ValueError('Different matched defect control')
    copies = [(Path(p['cwd'])/name, name) for name in COPIED]
    copies.append((Path(bm['cwd'])/'temperature-compact.x', 'compact-defect-native.x'))
    for source, name in copies:
        if digest(source) != digest(root/name):raise ValueError('Different matched defect copied input')
    receipt = json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status'] != 'PASS' or receipt['exit'] != 0 or receipt['error'] is not None
            or receipt['command'] != m['command'] or receipt['cwd'] != m['cwd']
            or receipt['guard_source_sha256'] != m['guard_source_sha256'] or receipt['continuous_deadline_s'] != 90
            or not math.isfinite(receipt['wall_s']) or not 0 < receipt['wall_s'] < 90
            or any(not 0 <= receipt[k] <= 3221225472 for k in
                   ('max_individual_descendant_rss_bytes', 'sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase'] != 'completed'):
        raise ValueError('Unaccepted matched defect receipt')
    console = (root/'results/material/console.log').read_text()
    if (console.count('COMPACT_DEFECT_PARTIAL; NOT a full-space norm') != 1
            or console.count('TEMPERATURE_2K_COMPACT_START_PASS') != 1 or 'COMPACT_DEFECT_COMPLETE;' in console):
        raise ValueError('Different matched defect startup/coverage marker')
    checked = row_controls(root, prep['cwd'], p['cwd'], m['counts'][:2], m['counts'][3], [64, 64])
    if (root/'compact-defect.meta').read_text().splitlines()[3] != m['fingerprint']:
        raise ValueError('Different matched defect fingerprint')
    progress = records(root/'compact-defect-progress.txt', 4); previous = [0.]*4
    for line, (phase, last) in zip(progress, ((1, 32), (1, 64), (2, 32), (2, 64))):
        fields = line.split()
        if len(fields) != 7 or integers(' '.join(fields[:3]), 3) != [phase, last, 64]:
            raise ValueError('Different matched defect progress coverage')
        cpu = timings(' '.join(fields[3:]), 4)
        if any(a > b for a, b in zip(previous, cpu)):raise ValueError('Decreasing matched defect CPU')
        previous = cpu
    if previous != checked['cpu_s']:raise ValueError('Different final matched defect CPU')
    outputs = {name:identity(root/name) for name in OUTPUTS}; check_pins(m)
    return dict(terminal_guard_pass=True, inputs_unchanged=True, manifest_sha256=digest(mp),
                verified_input_count=len(pins), temperature_kelvin=2, receipt=receipt,
                **checked, outputs=outputs, full_space_norm_measured=False)
