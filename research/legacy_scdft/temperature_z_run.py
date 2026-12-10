"""Fresh registered-temperature Z pilot; partial sums are not a completed Z."""
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import time

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from portable_z_sweep import checkpoint

R=Path(__file__).resolve().parent


def expected_beta(temperature):
    # Inspected pinned QE constants.f90: NIST2018 SI values and Rydberg=Hartree/2.
    return 1/(temperature*(1.380649e-23/(4.3597447222071e-18/2)))


def readback(root,context,temperature):
    root=Path(root);full=checkpoint(root);split=checkpoint(root/'split')
    for record,completed in ((full,256),(split,128)):
        if (record['context']!=context or record['counts']!=[66867,67940,67940]
                or record['completed']!=completed
                or struct.pack('=d',record['beta'])!=struct.pack('=d',expected_beta(temperature))):
            raise ValueError('Different temperature Z checkpoint context')
    console=(root/'native.log').read_text()
    markers=('TEMPERATURE_Z_DIRECT_BITWISE_PASS','Z_SWEEP_SPLIT_BITWISE_PASS','TEMPERATURE_Z_CHECKPOINT_PASS')
    if any(console.count(marker)!=1 for marker in markers):raise ValueError('Incomplete temperature Z qualification')
    times=[line.split() for line in console.splitlines() if line.strip().startswith('Z_SWEEP_ROWS_WALL')]
    states=[line.split() for line in console.splitlines() if line.strip().startswith('TEMPERATURE_Z_CONTEXT')]
    if len(times)!=1 or len(states)!=1:raise ValueError('Incomplete temperature Z timing/context')
    if list(map(int,times[0][1:3]))!=[1,256]:raise ValueError('Different timed row range')
    wall=float(times[0][3]);state=states[0]
    if (not math.isfinite(wall) or wall<=0 or float(state[1])!=temperature
            or struct.pack('=d',float(state[2]))!=struct.pack('=d',full['beta'])
            or list(map(int,state[3:]))!=[1,256]):raise ValueError('Different native temperature context')
    return dict(temperature_kelvin=temperature,beta=full['beta'],checkpoint=full,split_checkpoint=split,
                cached_direct_bitwise_equal=True,split_bitwise_equal=True,cached_rows_wall_s=wall,
                full_Z_qualified=False,new_gap_solved=False,physical_response_verified=False)


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different temperature Z owner')
    if any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/n).exists() for n in ('temperature-z.x','z-checkpoint.bin','temperature-z-readback.json')):
        raise ValueError('Fresh native temperature build required')
    pins=check_pins(m)
    require(pins,(Path(__file__).resolve(),R/'temperature_z_driver.f90',R/'temperature_z_control.f90',
                  R/'temperature_z.mk',root/'native.in',root/'temperature-z-control.in',root/'temperature-context.json'))
    context_data=(root/'temperature-context.json').read_bytes()
    context=json.loads(context_data)
    if (digest(root/'temperature-context.json')!=m['context_sha256'] or context['temperature_kelvin']!=2
            or m['temperature_kelvin']!=2):raise ValueError('Different admitted2K context')
    build=m['build_command'];expected=['/usr/bin/make','-f',str(R/'temperature_z.mk'),'RESEARCH='+str(R),
                                     'QE_ROOT='+m['qe_root'],'temperature-z.x']
    if build!=expected:raise ValueError('Different source-only temperature build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode()
    build_s=time.perf_counter()-began
    names={p.name for p in root.glob('*.o')}
    expected_objects={'temperature_z_driver.o','temperature_z_control.o','z_checkpoint.o','prefix_operator.o',
                      'zsf_workspace.o','native_rotation.o','slab_operator.o','native_state_io.o',
                      'native_coefficients.o','hash_stream.o','hash_pipe.o'}
    if names!=expected_objects:raise ValueError('Different custom source closure')
    began=time.perf_counter()
    done=subprocess.run([str(root/'temperature-z.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode()
    native_s=time.perf_counter()-began
    result=readback(root,m['context_sha256'],2)
    check_pins(m)
    if mp.read_bytes()!=before or (root/'temperature-context.json').read_bytes()!=context_data:
        raise ValueError('Changed admitted temperature context')
    outputs=['build.log','native.log','temperature-z.x','z-checkpoint.meta','z-checkpoint.bin',
             'split/z-checkpoint.meta','split/z-checkpoint.bin']
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                  source_build_wall_s=build_s,native_setup_and_qualification_wall_s=native_s,
                  fresh_custom_compile_count=len(names),historical_custom_objects_used=False,
                  outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-z-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
