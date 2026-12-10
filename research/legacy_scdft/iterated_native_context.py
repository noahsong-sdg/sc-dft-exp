"""Bind saved63-column diagnostic context and three trials; no operator evaluation."""
import json
from pathlib import Path
import shutil
import sys

from compact_tile_material import accepted
from compact_tile_readback import finite_file
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require

RESEARCH=Path(__file__).resolve().parent
COPIES=('compact-q.bin','compact-u.bin','compact-state.bin','compact-state.meta','compact-w.bin','compact-c.bin','trial-inputs.bin')


def concatenate_equal(target,parts):
    with Path(target).open('rb') as out:
        for path in parts:
            with Path(path).open('rb') as source:
                while block:=source.read(1024*1024):
                    if out.read(len(block))!=block:raise ValueError('Different concatenated context basis')
        if out.read(1):raise ValueError('Trailing concatenated context basis')


def compose_p(old,extra,target,n,oldr,er=9):
    old,extra,target=map(Path,(old,extra,target))
    for path,rank in ((old,oldr),(extra,er)):finite_file(path,n*rank)
    with Path(old).open('rb') as a,Path(extra).open('rb') as b,Path(target).open('xb') as out:
        for first in range(0,n,1024):
            width=min(1024,n-first);av=a.read(8*oldr*width);bv=b.read(8*er*width);merged=bytearray()
            for j in range(width):merged.extend(av[8*oldr*j:8*oldr*(j+1)]);merged.extend(bv[8*er*j:8*er*(j+1)])
            out.write(merged)
    # Replay every source record against the output; no floating point conversion.
    with Path(old).open('rb') as a,Path(extra).open('rb') as b,Path(target).open('rb') as out:
        for _ in range(n):
            if out.read(8*oldr)!=a.read(8*oldr) or out.read(8*er)!=b.read(8*er):raise ValueError('Composed projection changed')
        if out.read(1):raise ValueError('Trailing composed projection')


def stage(trial_manifest,trial_result,inverse_manifest,inverse_result,destination):
    trial,tr,tp=accepted(trial_manifest,trial_result,'analysis','trial-readback.json')
    inv,ir,ip=accepted(inverse_manifest,inverse_result,'material','inverse-readback.json')
    root=Path(destination).resolve()
    if root.exists():raise ValueError('Fresh native context required')
    counts=trial['counts'];left,right,rank=counts;oldr=inv['counts'][2]
    if min(left,right,oldr)<1 or counts[:2]!=inv['counts'][:2] or rank!=oldr+3 or rank>63 or tr['extra_columns']!=3 or tr['A_actions_available'] is not False or tr['inverse_adopted'] is not False or ir['inverse_adopted'] is not False:raise ValueError('Different diagnostic native context')
    pins=dict(tp)
    for path,item in ip.items():
        if path in pins and pins[path]!=item:raise ValueError('Conflicting native context parents')
        pins[path]=item
    spectrum=Path(trial['spectrum'])/'run-manifest.json';require(pins,(spectrum,));sm=json.loads(spectrum.read_text())
    if sm['parent_manifest']!=str(Path(inverse_manifest).resolve()) or sm['compact']!=trial['compact'] or sm['reference']!=inv['cwd']:raise ValueError('Different updated training lineage')
    view=Path(trial['compact']);original=Path(inv['compact']);oldtrials=Path(inv['trials']);full=Path(inv['full']);inverse=Path(inv['cwd'])
    copies={name:str(view/name) for name in COPIES[:4]}
    copies.update({'compact-w.bin':str(inverse/'enriched-w.bin'),'compact-c.bin':str(inverse/'enriched-c.bin'),'trial-inputs.bin':str(Path(trial['cwd'])/'trial-inputs.bin')})
    sources=[*map(Path,copies.values()),original/'compact-q.bin',original/'compact-u.bin',original/'compact-state.bin',original/'compact-state.meta',oldtrials/'trial-inputs.bin',full/'enrichment-actions.bin',Path(inv['previous'])/'compact-p.bin',full/'enrichment-p.bin']
    require(pins,sources)
    for path in (Path(__file__).resolve(),RESEARCH/'macos_native_guard_v2.py',Path(sys.executable),Path(sys.executable).resolve()):
        item=identity(path);pins[item['path']]=item
    root.mkdir();m=dict(cwd=str(root),command=[sys.executable,str(Path(__file__).resolve())],files=list(pins.values()),counts=counts,old_rank=oldr,compact=str(root),copies=copies,original=str(original),old_trials=str(oldtrials),full=str(full),old_p=str(Path(inv['previous'])/'compact-p.bin'),extra_p=str(full/'enrichment-p.bin'),guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,guard_source_sha256=digest(RESEARCH/'macos_native_guard_v2.py'),scope=__doc__,trial_manifest=str(Path(trial_manifest).resolve()),inverse_manifest=str(Path(inverse_manifest).resolve()))
    (root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different native context owner')
    if any((root/name).exists() for name in (*COPIES,'compact-p.bin','trial-readback.json')):raise ValueError('Fresh native context outputs required')
    pins=check_pins(m);sources=list(map(Path,m['copies'].values()));original=Path(m['original']);full=Path(m['full']);oldtrials=Path(m['old_trials'])
    require(pins,(*sources,original/'compact-q.bin',original/'compact-u.bin',original/'compact-state.bin',original/'compact-state.meta',oldtrials/'trial-inputs.bin',full/'enrichment-actions.bin',Path(m['old_p']),Path(m['extra_p'])))
    left,right,rank=m['counts'];n=left+right;oldr=m['old_rank']
    if min(left,right,oldr)<1 or rank!=oldr+3 or rank>63:raise ValueError('Different native context rank')
    view=Path(m['copies']['compact-q.bin']).parent
    concatenate_equal(view/'compact-q.bin',(original/'compact-q.bin',oldtrials/'trial-inputs.bin'))
    concatenate_equal(view/'compact-u.bin',(original/'compact-u.bin',full/'enrichment-actions.bin'))
    if digest(view/'compact-state.bin')!=digest(original/'compact-state.bin'):raise ValueError('Different physical state')
    meta=(view/'compact-state.meta').read_text().splitlines();prior=(original/'compact-state.meta').read_text().splitlines()
    if len(meta)!=6 or len(prior)!=6 or meta[:1]+meta[2:]!=prior[:1]+prior[2:] or list(map(int,meta[1].split()))!=[left,right,max(left,right),rank] or list(map(int,prior[1].split()))!=[left,right,max(left,right),oldr]:raise ValueError('Different native context metadata')
    sizes={'compact-q.bin':n*rank,'compact-u.bin':n*rank,'compact-state.bin':5*n,'compact-w.bin':rank*rank,'compact-c.bin':rank*n,'trial-inputs.bin':3*n}
    for name,source in m['copies'].items():
        if name in sizes:finite_file(Path(source),sizes[name])
        shutil.copy2(source,root/name)
        if digest(root/name)!=digest(Path(source)):raise ValueError('Copied native context changed')
    compose_p(m['old_p'],m['extra_p'],root/'compact-p.bin',n,oldr,er=3)
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed native context manifest')
    out=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),native_context_payload_ready=True,material_runtime_qualified=False,extra_columns=3,A_actions_available=False,inverse_adopted=False,physical_response_verified=False,merged_basis_bitwise_equal=True,physical_state_bitwise_equal=True,projection_records_bitwise_equal=n,outputs={name:identity(root/name) for name in (*COPIES,'compact-p.bin')})
    (root/'trial-readback.json').write_text(json.dumps(out,indent=2)+'\n');return out


if __name__=='__main__':run(Path.cwd())
