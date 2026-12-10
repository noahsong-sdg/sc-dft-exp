"""Fresh source-built completion for occupation enrichment, not candidate acceptance."""
import json
from pathlib import Path
import subprocess
import sys
import time

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from temperature_completion_inputs import interruption
from temperature_completion_readback import readback
from temperature_residual_v2_run import context_record,OBJECTS

R=Path(__file__).resolve().parent
SOURCES=('temperature_completion_run.py','temperature_completion_inputs.py','temperature_completion_readback.py',
         'temperature_completion_driver.f90','temperature_completion_controls.f90','temperature_completion.mk')


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different completion owner')
    if (any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/p).exists() for p in
            ('temperature-completion.x','native.log','nonlinear-weights.bin','temperature-completion-readback.json'))):
        raise ValueError('Fresh completion root required')
    pins=check_pins(m);fm,oldpins=interruption(m)
    cm,cr,cp=accepted(m['candidate_manifest'],m['candidate_result'],'candidate','temperature-candidate-readback.json')
    zm,zr,zp=accepted(m['oracle_manifest'],m['oracle_result'],'temperatureoracle','temperature-oracle-readback.json')
    for parent in (oldpins,cp,zp):
        if any(pins.get(k)!=v for k,v in parent.items()):raise ValueError('Missing completion parent closure')
    if (cr['temperature_kelvin']!=2 or cr['reduced_candidate_verified'] is not True or zr['temperature_kelvin']!=2
            or zr['six_uncached_full_sums_bitwise_equal'] is not True or m['qe_root']!=cm['qe_root']
            or m['phase']!='completion' or m['temperature_kelvin']!=2):raise ValueError('Different completion material')
    geometry=Path(zm['geometry_root']);completed=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    candidate=Path(cm['cwd']);previous=Path(m['prefix_checkpoint']);done=m['prefix_rows']
    expected=context_record(geometry,completed,candidate,cm['context_sha256'],zm['context_sha256'])
    if (digest(root/'residual-context.json')!=m['context_sha256']
            or json.loads((root/'residual-context.json').read_text())!=expected):raise ValueError('Different completion context')
    control=f'temperature-2K-prefix-completion-v1\n{geometry}\n{completed}\n{candidate}\n{cm["context_sha256"]}\n{m["context_sha256"]}\ncompletion\n{previous}\n{done}\n'
    if ((root/'temperature-completion-control.in').read_text()!=control
            or (root/'native.in').read_bytes()!=(completed/'native.in').read_bytes()):raise ValueError('Different completion inputs')
    folder=root/'full';layout={f'checkpoint-{i:06d}' for i in range(done+1,66868) if i%8192==0 or i==66867}
    if (not folder.is_dir() or {p.name for p in folder.iterdir()}!=layout
            or any(not p.is_dir() or any(p.iterdir()) for p in folder.iterdir())):
        raise ValueError('Different/furnished completion checkpoint layout')
    require(pins,(*(R/name for name in SOURCES),root/'residual-context.json',root/'temperature-completion-control.in',root/'native.in'))
    build=['/usr/bin/make','-f',str(R/'temperature_completion.mk'),'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-completion.x']
    if m['build_command']!=build:raise ValueError('Different completion build')
    t=time.perf_counter();result=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(result.stdout+result.stderr);result.check_returncode();build_s=time.perf_counter()-t
    objects=(OBJECTS-{'temperature_residual_driver_v2'})|{'temperature_completion_driver','temperature_completion_controls'}
    if {p.stem for p in root.glob('*.o')}!=objects:raise ValueError('Different completion objects')
    t=time.perf_counter();result=subprocess.run([str(root/'temperature-completion.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(result.stdout+result.stderr);result.check_returncode();native_s=time.perf_counter()-t
    if (root/'nonlinear-weights.bin').read_bytes()!=(Path(fm['cwd'])/'nonlinear-weights.bin').read_bytes():
        raise ValueError('Imported action uses different nonlinear weights')
    result=readback(root,geometry,completed,candidate,m['context_sha256'],previous,done)
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed completion manifest')
    outputs=['build.log','native.log','temperature-completion.x','nonlinear-weights.bin','completion-controls.bin','completion-controls.meta']
    outputs.extend(str(p.relative_to(root)) for p in folder.rglob('*') if p.is_file())
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),source_build_wall_s=build_s,
                  native_setup_and_action_wall_s=native_s,fresh_custom_compile_count=17,
                  outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-completion-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
