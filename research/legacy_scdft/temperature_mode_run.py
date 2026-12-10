"""Fresh2K Ritz computation after an accepted complete ordered-image sweep."""
import json
from pathlib import Path
import subprocess
import sys
import time

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from temperature_mode_readback import readback

R=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different fresh mode owner')
    if (any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/n).exists() for n in
            ('temperature-mode.x','basis.bin','selected.meta','temperature-mode-readback.json'))):raise ValueError('Fresh mode root required')
    pins=check_pins(m)
    im,ir,closure=accepted(m['image_manifest'],m['image_result'],'images','temperature-image-readback.json')
    if (im['phase']!='segment' or ir['temperature_kelvin']!=2 or len(ir['cases'])!=1
            or ir['cases'][0]['completed']!=66867 or ir['cases'][0]['full_images_complete'] is not True
            or ir['cases'][0]['unnormalized'] is not True or any(pins.get(k)!=v for k,v in closure.items())
            or m['context_sha256']!=im['context_sha256']):raise ValueError('Unaccepted complete2K images')
    pm=json.loads(Path(im['pilot_manifest']).read_text());om=json.loads(Path(pm['oracle_manifest']).read_text())
    geometry=Path(pm['geometry_root']);completed=Path(json.loads(Path(om['completed_manifest']).read_text())['cwd'])
    trials=Path(pm['cwd'])/'trials';checkpoint=Path(im['cwd'])/'segment'
    control=f'temperature-2K-complete-image-Ritz-v1\n{geometry}\n{completed}\n{trials}\n{checkpoint}\n{m["context_sha256"]}\n'
    if ((root/'temperature-mode-control.in').read_text()!=control
            or (root/'native.in').read_bytes()!=(completed/'native.in').read_bytes()):raise ValueError('Different fresh mode input')
    require(pins,(Path(__file__).resolve(),R/'temperature_mode_readback.py',R/'temperature_mode_driver.f90',
                  R/'temperature_mode.mk',R/'portable_gap/tc_subspace.f90',R/'saved_mode_audit.py',
                  root/'native.in',root/'temperature-mode-control.in'))
    build=['/usr/bin/make','-f',str(R/'temperature_mode.mk'),'RESEARCH='+str(R),'QE_ROOT='+om['qe_root'],'temperature-mode.x']
    if m['build_command']!=build:raise ValueError('Different fresh mode build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    objects={'temperature_mode_driver','temperature_trial_q','linear_image_checkpoint','tc_subspace','native_rotation',
             'slab_operator','cached_kel','cached_phonon','native_coefficients','streamed_coulomb','saved_coulomb',
             'native_state_io','hash_stream','hash_pipe'}
    if {p.name for p in root.glob('*.o')}!={name+'.o' for name in objects}:raise ValueError('Different fresh Ritz object closure')
    began=time.perf_counter();done=subprocess.run([str(root/'temperature-mode.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-began
    result=readback(root,checkpoint,trials,completed,geometry,m['context_sha256']);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed fresh mode manifest')
    outputs=['build.log','native.log','temperature-mode.x','basis.meta','basis.bin','ritz.meta','reduced.bin','selected.meta','next.meta','next-vectors.bin']
    if result['selected_index']:outputs.extend(['selected.bin','selected-coefficients.bin'])
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),source_build_wall_s=build_s,
                  native_setup_and_Ritz_wall_s=native_s,fresh_custom_compile_count=14,old_operator_images_imported=False,
                  old_mode_certificate_imported=False,outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-mode-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
