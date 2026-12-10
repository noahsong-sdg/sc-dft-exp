"""Complete matched 2 K P from the accepted64-row pilot; no norm certificate."""
import json
import math
from pathlib import Path
import re
import shutil

from compact_p_readback import checkpoint
from compact_p_segment import progress
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from temperature_compact_p_material import analyze as pilot_readback

R = Path(__file__).resolve().parent
COPIED = ('native.in', 'compact-P-native.x', 'temperature-compact-start.in', 'compact-P-context.json')
SOURCES = ('temperature_compact_p_complete.py', 'temperature_compact_p_material.py',
           'compact_p_segment.py', 'compact_p_readback.py', 'macos_native_guard_v2.py')


def predecessor(manifest, result):
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    m = json.loads(mp.read_text()); recorded = json.loads(rp.read_text()); replayed = pilot_readback(mp)
    extras = {'source_ci', 'source_gate', 'independent_persisted_recheck', 'post_guard_recheck_cost',
              'guarded_native_total_before_s', 'guarded_native_total_after_s', 'guarded_native_cap_s'}
    if (any(recorded.get(k) != v for k, v in replayed.items()) or set(recorded)-set(replayed)-extras
            or replayed['material_restart_qualified'] is not True
            or replayed['continuous_checkpoint']['completed_left_rows'] != 64
            or m['counts'] != [66867, 67940, 67940, 58] or m['temperature_kelvin'] != 2
            or replayed['fingerprint'] != m['fingerprint'] or digest(mp) != replayed['manifest_sha256']
            or recorded['source_ci'] != m['source_ci'] or recorded['source_gate'] != m['source_gate']
            or recorded['independent_persisted_recheck'] is not True
            or recorded['guarded_native_total_before_s'] != m['new_native_total_before_s']
            or recorded['guarded_native_total_after_s'] != m['new_native_total_before_s']+replayed['receipt']['wall_s']
            or recorded['guarded_native_cap_s'] != m['admitted_native_cap_s']):
        raise ValueError('Unaccepted matched P completion predecessor')
    pins = {item['path']:item for item in m['files']}; root = Path(m['cwd'])
    for name, item in replayed['outputs'].items():
        if identity(root/name) != item:raise ValueError('Changed matched P predecessor output')
        if item['path'] in pins and pins[item['path']] != item:raise ValueError('Conflicting matched P predecessor output')
        pins[item['path']] = item
    for path in (mp, rp, root/'run-manifest.json', root/'results/material/receipt.json',
                 root/'results/material/console.log', root/'campaign_launch_watch.json', *(R/name for name in SOURCES)):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting matched P completion source')
        pins[str(path)] = item
    return m, replayed, pins


def controls(root, prior):
    source = Path(prior['cwd'])
    lines = (source/'compact-P-control.in').read_text().splitlines()
    # The predecessor owner already checks the exact ten-line qualification control.
    return {'seed-control.in':str(root)+'\n'+lines[3]+'\n',
            'compact-P-control.in':'\n'.join((*lines[:7], str(source), f"64 {prior['counts'][0]}", 'segment'))+'\n'}


def stage(manifest, result, destination):
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh matched complete P root required')
    prior, recorded, pins = predecessor(manifest, result)
    if prior['counts'][0] <= 64:raise ValueError('No remaining matched P rows')
    source = Path(prior['cwd']); root.mkdir(parents=True)
    for name in COPIED:shutil.copy2(source/name, root/name)
    for name, text in controls(root, prior).items():(root/name).write_text(text)
    for name in (*COPIED, *controls(root, prior)):pins[str(root/name)] = identity(root/name)
    m = dict(cwd=str(root), command=[str(root/'compact-P-native.x'), '-in', str(root/'native.in')],
             files=list(pins.values()), predecessor_manifest=str(Path(manifest).absolute()),
             predecessor_result=str(Path(result).absolute()), fingerprint=prior['fingerprint'],
             counts=prior['counts'], temperature_kelvin=2, completed_before=64, stop_at=prior['counts'][0],
             guard_seconds=1200, launch_normal_seconds=120, group_rss_cap_bytes=3221225472,
             guard_source_sha256=digest(R/'macos_native_guard_v2.py'), scope=__doc__)
    check_pins(m)
    (root/'run-manifest.json').write_text(json.dumps(m, indent=2, allow_nan=False)+'\n')
    return m


def analyze(manifest):
    mp = Path(manifest).absolute(); m = json.loads(mp.read_text()); root = Path(m['cwd']); pins = check_pins(m)
    prior, recorded, closure = predecessor(m['predecessor_manifest'], m['predecessor_result'])
    counts = prior['counts']; rank = counts[3]; fp = prior['fingerprint']
    if (any(pins.get(k) != v for k, v in closure.items())
            or mp.read_bytes() != (root/'run-manifest.json').read_bytes()
            or m['fingerprint'] != fp or m['counts'] != counts or m['temperature_kelvin'] != 2
            or m['command'] != [str(root/'compact-P-native.x'), '-in', str(root/'native.in')]
            or m['completed_before'] != 64 or m['stop_at'] != counts[0]
            or m['guard_seconds'] != 1200 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):
        raise ValueError('Different matched complete P owner/context/limits')
    for name, text in controls(root, prior).items():
        if (root/name).read_text() != text:raise ValueError('Different matched complete P control')
    for name in COPIED:
        if digest(root/name) != digest(Path(prior['cwd'])/name):raise ValueError('Different matched complete P native input')
    require(pins, (root/name for name in (*COPIED, *controls(root, prior))))
    receipt = json.loads((root/'results/material/receipt.json').read_text())
    if (receipt['status'] != 'PASS' or receipt['exit'] != 0 or receipt['error'] is not None
            or receipt['command'] != m['command'] or receipt['cwd'] != m['cwd']
            or receipt['guard_source_sha256'] != m['guard_source_sha256'] or receipt['continuous_deadline_s'] != 1200
            or not math.isfinite(receipt['wall_s']) or not 0 < receipt['wall_s'] < 1200
            or any(not 0 <= receipt[k] <= m['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes', 'sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase'] != 'completed'):
        raise ValueError('Unaccepted matched complete P receipt')
    console = (root/'results/material/console.log').read_text()
    marker = rf'COMPACT_P_PASS_COMPLETE rows=\s*{counts[0]}\s+left=\s*{counts[0]}\s+mode=segment'
    if (len(re.findall(marker, console)) != 1 or console.count('COMPACT_P_PASS_COMPLETE') != 1
            or console.count('TEMPERATURE_2K_COMPACT_START_PASS') != 1 or 'INCOMPLETE P;' in console):
        raise ValueError('Incomplete matched complete P console')
    checked = checkpoint(root, counts[:2], rank, counts[0], fp)
    with (root/'compact-p.bin').open('rb') as new, (Path(prior['cwd'])/'compact-p.bin').open('rb') as old:
        if new.read(8*64*rank) != old.read(8*64*rank):raise ValueError('Changed completed matched LEFT P columns')
    samples = progress(root/'compact-P-progress.txt', counts[0], recorded['continuous_checkpoint']['cpu_s'], checked['cpu_s'])
    outputs = {name:identity(root/name) for name in ('compact-p.meta', 'compact-p.bin', 'compact-P-progress.txt')}
    check_pins(m)
    return dict(terminal_guard_pass=True, inputs_unchanged=True, manifest_sha256=digest(mp), receipt=receipt,
                verified_input_count=len(pins), fingerprint=fp, temperature_kelvin=2, rank=rank,
                checkpoint=checked, progress_records=samples, completed_left_prefix_bitwise_equal=True,
                outputs=outputs, complete_P=True, independent_full_P_action_controls_passed=False,
                full_space_norm_measured=False, conditioned_gap_error_bounded=False, physical_response_verified=False)
