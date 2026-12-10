"""Independently inspect failed-run saved inverse data; never adopt its inverse."""
import json
import math
from pathlib import Path
import sys

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from iterated_inverse_readback import check
from iterated_inverse_run import OUTPUTS

RESEARCH=Path(__file__).resolve().parent


def stage(failed_manifest,action_manifest,action_result,destination):
    fm=Path(failed_manifest).resolve();m=json.loads(fm.read_text());source=Path(m['cwd'])
    full,recorded,pins=accepted(action_manifest,action_result,'material','iterated-action-readback.json')
    if recorded['complete_A_and_P'] is not True or m['full']!=full['cwd'] or m['counts']!=full['counts'] or m['compact']!=full['compact'] or m['trials']!=full['trials']:raise ValueError('Different failed inverse action ancestry')
    receipt=source/'results/material/receipt.json';r=json.loads(receipt.read_text());watch=source/'campaign_launch_watch.json'
    if (fm.read_bytes()!=(source/'run-manifest.json').read_bytes() or r['status']!='FAIL'
            or r['error']!='TimeoutError: Native continuous deadline' or r['exit']!=-15
            or r['command']!=m['command'] or r['cwd']!=m['cwd']
            or r['guard_source_sha256']!=m['guard_source_sha256'] or r['continuous_deadline_s']!=m['guard_seconds']
            or not math.isfinite(r['wall_s']) or r['wall_s']<m['guard_seconds']
            or json.loads(watch.read_text())['phase']!='failed' or (source/'inverse-readback.json').exists()):raise ValueError('Different failed inverse boundary')
    for path,item in check_pins(m).items():
        if path in pins and pins[path]!=item:raise ValueError('Conflicting failed inverse ancestry')
        pins[path]=item
    paths=(fm,source/'run-manifest.json',receipt,watch,*(source/name for name in OUTPUTS),
           Path(__file__).resolve(),RESEARCH/'iterated_inverse_readback.py',RESEARCH/'macos_native_guard_v2.py',
           Path(sys.executable),Path(sys.executable).resolve())
    for p in paths:
        item=identity(p)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Changed failed inverse source')
        pins[item['path']]=item
    root=Path(destination).resolve()
    if root.exists():raise ValueError('Fresh failed-data diagnosis required')
    root.mkdir();out=dict(cwd=str(root),command=[sys.executable,str(Path(__file__).resolve())],files=list(pins.values()),
        failed_manifest=str(fm),guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
        guard_source_sha256=digest(RESEARCH/'macos_native_guard_v2.py'),scope=__doc__)
    (root/'run-manifest.json').write_text(json.dumps(out,indent=2)+'\n');return out


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different failed-data diagnosis owner')
    if (root/'failed-inverse-readback.json').exists():raise ValueError('Stale failed-data diagnosis')
    pins=check_pins(m);fm=Path(m['failed_manifest']);require(pins,(fm,));old=json.loads(fm.read_text())
    result=check(Path(old['cwd']),*(old[k] for k in ('compact','trials','full','previous','oldc','counts','reference')))
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed failed-data diagnosis manifest')
    out=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),**result,
             original_native_run_accepted=False,diagnosis_only=True,outputs={})
    (root/'failed-inverse-readback.json').write_text(json.dumps(out,indent=2)+'\n');return out


if __name__=='__main__':run(Path.cwd())
