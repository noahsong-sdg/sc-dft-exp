"""Validate the complete residual of a rank58 gap with no sampled rejection."""
import json
from pathlib import Path
import subprocess
import sys
import time

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from temperature_residual_readback import readback
from temperature_occupation_parent_v7 import preparation
from temperature_occupation_validation_inputs import nonrejection

R=Path(__file__).resolve().parent
OBJECTS={'temperature_residual_driver_v2','temperature_residual_candidate','temperature_residual_apply','linear_image_checkpoint',
         'native_rotation','slab_operator','cached_kel','cached_phonon','tiled_operator','tc_native_oracle','native_coefficients',
         'streamed_coulomb','saved_coulomb','native_state_io','hash_stream','hash_pipe'}


def context_record(geometry,completed,candidate,candidate_context,z_context):
    return dict(schema='temperature-2K-full-residual-v1',temperature_kelvin=2,tile_width=64,rank=1,
                checkpoint_stride=8192,candidate_start=1,candidate_context=candidate_context,z_context=z_context,
                files={str(Path(folder)/name):digest(Path(folder)/name) for folder,names in
                       ((geometry,('native-init.meta','native-init.bin')),(completed,('full-z.meta','full-z.bin')),
                        (candidate,('temperature-candidate.meta','temperature-candidate.bin'))) for name in names})


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different residual owner')
    if (any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/p).exists() for p in
            ('temperature-residual.x','native.log','nonlinear-weights.bin','temperature-residual-readback.json'))):
        raise ValueError('Fresh residual root required')
    pins=check_pins(m)
    cm,cr,closure=accepted(m['candidate_manifest'],m['candidate_result'],'candidate','temperature-candidate-readback.json')
    zm,zr,zclosure=accepted(m['oracle_manifest'],m['oracle_result'],'temperatureoracle','temperature-oracle-readback.json')
    if any(k in closure and closure[k]!=v for k,v in zclosure.items()):raise ValueError('Conflicting candidate/Z closure')
    if (cr['temperature_kelvin']!=2 or cr['reduced_candidate_verified'] is not True or zr['temperature_kelvin']!=2
            or zr['six_uncached_full_sums_bitwise_equal'] is not True or m['qe_root']!=cm['qe_root']
            or any(pins.get(k)!=v for k,v in {**closure,**zclosure}.items())):
        raise ValueError('Unaccepted2K candidate/Z closure')
    geometry=Path(zm['geometry_root']);completed=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    candidate=Path(cm['cwd'])
    prep,replayed,prepclosure=preparation(cm['preparation_manifest'],cm['preparation_result'])
    action=json.loads(Path(prep['action_manifest']).read_text())
    if (action['oracle_manifest']!=m['oracle_manifest'] or Path(prep['geometry_root'])!=geometry
            or prep['context_sha256']!=cm['context_sha256'] or cr['dimensions'][4]!=58
            or any(pins.get(k)!=v for k,v in prepclosure.items())):
        raise ValueError('Different candidate/Z microscopic lineage')
    if (digest(root/'residual-context.json')!=m['context_sha256'] or
            json.loads((root/'residual-context.json').read_text())!=context_record(geometry,completed,candidate,cm['context_sha256'],zm['context_sha256'])):
        raise ValueError('Different residual context')
    phase=m['phase']
    if phase!='full':raise ValueError('Validation requires one full action')
    qualification,witness=nonrejection(m,pins)
    cases=[('full',66867)]
    control=f'temperature-2K-full-residual-v1\n{geometry}\n{completed}\n{candidate}\n{cm["context_sha256"]}\n{m["context_sha256"]}\n{phase}\n'
    if ((root/'temperature-residual-control.in').read_text()!=control
            or (root/'native.in').read_bytes()!=(completed/'native.in').read_bytes()):raise ValueError('Different residual input')
    for name,last in cases:
        folder=root/name
        if not folder.is_dir() or any(folder.rglob('*.bin')) or any(folder.rglob('*.meta')):raise ValueError('Fresh residual case required')
        expected={f'checkpoint-{i:06d}' for i in range(1,last+1) if i%8192==0 or i==last}
        if {p.name for p in folder.iterdir()}!=expected or any(any(p.iterdir()) for p in folder.iterdir()):
            raise ValueError('Different residual checkpoint layout')
    require(pins,(Path(__file__).resolve(),R/'temperature_residual_readback.py',R/'temperature_residual_driver_v2.f90',
                  R/'temperature_residual_candidate.f90',R/'temperature_residual_apply.f90',R/'temperature_residual_v2.mk',
                  R/'compare_legacy_gap.py',R/'temperature_candidate_readback.py',R/'temperature_z_run.py',
                  R/'temperature_occupation_parent.py',R/'temperature_occupation_parent_v2.py',R/'temperature_occupation_parent_v3.py',R/'temperature_occupation_parent_v4.py',R/'temperature_occupation_parent_v5.py',R/'temperature_occupation_parent_v6.py',R/'temperature_occupation_parent_v7.py',R/'replay_temperature_occupation.py',
                  R/'temperature_occupation_validation_inputs.py',R/'temperature_residual_witness.py',
                  root/'residual-context.json',root/'temperature-residual-control.in',root/'native.in'))
    build=['/usr/bin/make','-f',str(R/'temperature_residual_v2.mk'),'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-residual.x']
    if m['build_command']!=build:raise ValueError('Different residual build')
    t=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-t
    if {p.name for p in root.glob('*.o')}!={p+'.o' for p in OBJECTS}:raise ValueError('Different residual object closure')
    t=time.perf_counter();done=subprocess.run([str(root/'temperature-residual.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-t
    result=readback(root,geometry,completed,candidate,m['context_sha256'],phase)
    prefix=Path(qualification['cwd'])/'direct/checkpoint-000128/linear-image-checkpoint.bin'
    with prefix.open('rb') as source:expected=source.read(128*8)
    with (root/'full/checkpoint-066867/linear-image-checkpoint.bin').open('rb') as source:actual=source.read(128*8)
    if len(expected)!=128*8 or expected!=actual:raise ValueError('Different completed qualification LEFT rows')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed residual manifest')
    outputs=['build.log','native.log','temperature-residual.x','nonlinear-weights.bin']
    for name,last in cases:outputs.extend(str(p.relative_to(root)) for p in (root/name).rglob('*') if p.is_file())
    result.update(terminal_guard_pass=False,inputs_unchanged=True,occupation_preparation_replay=replayed,validation_nonrejection=witness,
                  qualification_left_prefix_preserved=True,purpose='Complete residual validation; sampled non-rejection is not acceptance',
                  manifest_sha256=digest(mp),source_build_wall_s=build_s,
                  native_setup_and_action_wall_s=native_s,fresh_custom_compile_count=16,
                  outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-residual-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
