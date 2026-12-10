"""Stage one prospective interrupted-action completion after source CI passes."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity
from temperature_completion_inputs import interruption
from temperature_completion_run import SOURCES
from temperature_residual_v2_run import context_record

R=Path(__file__).resolve().parent


def stage(source,ci):
    observed=json.loads(subprocess.check_output(['gh','run','view',str(ci),'--json','headSha,status,conclusion,url'],text=True))
    if observed['headSha']!=source or observed['status']!='completed' or observed['conclusion']!='success':
        raise ValueError('Completion source CI not passed')
    observed['run']=ci
    fullpath=R/'temperature_residual_full001_manifest.json';stopfile=R/'temperature_residual_witness001_result.json'
    fm=json.loads(fullpath.read_text());stop=json.loads(stopfile.read_text())
    fields=('candidate_manifest','candidate_result','oracle_manifest','oracle_result','qualification_manifest','qualification_result','qe_root','context_sha256')
    m={key:fm[key] for key in fields}
    m.update(interrupted_manifest=str(fullpath),stop_result=str(stopfile),prefix_rows=16384,
             prefix_checkpoint=str(Path(fm['cwd'])/'full/checkpoint-016384'))
    _,pins=interruption(m)
    before=stop['stopped_full_run']['guarded_native_total_after_s']
    if before!=fm['new_native_total_before_s']+stop['stopped_full_run']['receipt']['wall_s'] or before+900>30300:
        raise ValueError('Inconsistent or exhausted native ledger')
    gatefile=R/'temperature_completion_source_gate001.json';gate=json.loads(gatefile.read_text())
    for item in gate['source_files']:
        if identity(item['path'])!=item:raise ValueError('Changed qualified completion source')
    cm=json.loads(Path(m['candidate_manifest']).read_text());zm=json.loads(Path(m['oracle_manifest']).read_text())
    geometry=Path(zm['geometry_root']);completed=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    candidate=Path(cm['cwd']);root=R/'raw/temperature-completion-2k-001';root.mkdir()
    context=context_record(geometry,completed,candidate,cm['context_sha256'],zm['context_sha256'])
    (root/'residual-context.json').write_text(json.dumps(context,indent=2)+'\n')
    if digest(root/'residual-context.json')!=m['context_sha256']:raise ValueError('Different completion context digest')
    (root/'native.in').write_bytes((completed/'native.in').read_bytes())
    (root/'temperature-completion-control.in').write_text(
        f'temperature-2K-prefix-completion-v1\n{geometry}\n{completed}\n{candidate}\n{cm["context_sha256"]}\n{m["context_sha256"]}\ncompletion\n{m["prefix_checkpoint"]}\n16384\n')
    for done in (*range(24576,66868,8192),66867):(root/'full'/f'checkpoint-{done:06d}').mkdir(parents=True)
    for path in (*(R/name for name in SOURCES),Path(__file__),gatefile,R/'TEMPERATURE_COMPLETION_ADMISSION001.md',
                 root/'native.in',root/'residual-context.json',root/'temperature-completion-control.in'):
        item=identity(path)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Conflicting completion pin')
        pins[item['path']]=item
    m.update(cwd=str(root),command=[sys.executable,str(R/'temperature_completion_run.py')],phase='completion',temperature_kelvin=2,
             guard_seconds=900,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,
             guard_source_sha256=fm['guard_source_sha256'],admitted_native_cap_s=30300,new_native_total_before_s=before,
             ledger_parent_manifest=str(fullpath),ledger_parent_result=str(stopfile),source_commit=source,source_ci=observed,
             source_gate=gate,build_command=['/usr/bin/make','-f',str(R/'temperature_completion.mk'),
                'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-completion.x'],
             acceptance='Complete action for one occupation enrichment; unchanged candidate remains rejected; all terminal/pin/occupation/prefix/uncached-full-control gates',
             files=list(pins.values()))
    check_pins(m);text=json.dumps(m,indent=2)+'\n'
    (root/'run-manifest.json').write_text(text);(R/'temperature_completion001_manifest.json').write_text(text)
    return dict(root=str(root),pins=len(pins),before_s=before,guard_s=900,cap_s=30300)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('source');parser.add_argument('ci',type=int)
    args=parser.parse_args();print(json.dumps(stage(args.source,args.ci)))
