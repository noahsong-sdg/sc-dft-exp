"""Own a separately registered nonlinear2K candidate; never promote a linear seed."""
import json
from pathlib import Path
import subprocess
import sys
import time

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from temperature_candidate_readback import readback
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different nonlinear candidate owner')
    if (any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/name).exists() for name in
            ('temperature-candidate.x','temperature-candidate.meta','temperature-candidate.bin','temperature-candidate-readback.json'))):
        raise ValueError('Fresh nonlinear candidate root required')
    pins=check_pins(m)
    mm,mr,closure=accepted(m['mode_manifest'],m['mode_result'],'mode','temperature-mode-readback.json')
    if (mr['temperature_kelvin']!=2 or mr['fresh_Ritz_computation_verified'] is not True
            or mr['full_basis_built'] is not True or mr['all_images_once_normalized_bitwise'] is not True
            or m['context_sha256']!=mm['context_sha256'] or any(pins.get(k)!=v for k,v in closure.items())
            or m['qe_root']!=mm['qe_root']):raise ValueError('Unaccepted fresh2K nonlinear operator')
    im=json.loads(Path(mm['image_manifest']).read_text());pm=json.loads(Path(im['pilot_manifest']).read_text())
    geometry=Path(pm['geometry_root']);basis=Path(mm['cwd'])
    oldmp,oldrp=map(Path,(m['old_gap_manifest'],m['old_gap_result']))
    require(pins,(oldmp,oldrp));oldm=json.loads(oldmp.read_text());oldr=json.loads(oldrp.read_text())
    oldroot=Path(oldm['cwd']);oldgap=oldroot/'reduced-gap.bin';require(pins,(oldgap,oldroot/'reduced-result.txt'))
    receipt=oldr['terminal_receipt']
    if (oldm['temperature_kelvin']!=8.05 or oldr['beta']!=expected_beta(8.05)
            or oldr['manifest_sha256']!=digest(oldmp) or oldr['inputs_unchanged'] is not True
            or receipt['status']!='PASS' or receipt['exit']!=0 or receipt['error'] is not None
            or receipt['command']!=oldm['command'] or receipt['cwd']!=oldm['cwd']
            or oldr['dimensions'][:4]!=[66867,67940,67940,100]
            or oldr['sha256']['reduced-gap.bin']!=digest(oldgap)
            or oldr['sha256']['reduced-result.txt']!=digest(oldroot/'reduced-result.txt')
            or any(oldr['sha256'][name]!=digest(geometry/name) for name in ('native-init.meta','native-init.bin'))):
        raise ValueError('Stale old-gap initial iterate provenance')
    oldpins=check_pins(oldm)
    if any(pins.get(k)!=v for k,v in oldpins.items()):raise ValueError('Missing old-gap initial closure')
    control=f'temperature-2K-nonlinear-warm-start-v1\n{basis}\n{geometry}\n{oldgap}\n{m["context_sha256"]}\n{expected_beta(2):.17g} {expected_beta(8.05):.17g}\n'
    if (root/'temperature-candidate-control.in').read_text()!=control:raise ValueError('Different nonlinear candidate control')
    require(pins,(R/'temperature_candidate_driver_v2.f90',R/'temperature_candidate_v2.mk',Path(__file__).resolve(),
                  R/'temperature_candidate_readback.py',R/'reduced_nonlinear_core.f90',root/'temperature-candidate-control.in'))
    build=['/usr/bin/make','-f',str(R/'temperature_candidate_v2.mk'),'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-candidate.x']
    if m['build_command']!=build:raise ValueError('Different nonlinear candidate build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    if {p.name for p in root.glob('*.o')}!={'reduced_nonlinear_core.o','temperature_candidate_driver_v2.o'}:
        raise ValueError('Different nonlinear candidate object closure')
    began=time.perf_counter();done=subprocess.run([str(root/'temperature-candidate.x')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-began
    result=readback(root,basis,geometry,oldgap,m['context_sha256']);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed nonlinear candidate manifest')
    outputs=('build.log','native.log','temperature-candidate.x','temperature-candidate.meta','temperature-candidate.bin','start-coefficients.bin')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),source_build_wall_s=build_s,
                  native_candidate_wall_s=native_s,fresh_custom_compile_count=2,
                  outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-candidate-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
