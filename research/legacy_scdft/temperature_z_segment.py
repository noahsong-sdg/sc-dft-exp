"""Contiguous native2K Z continuation from an accepted temperature checkpoint."""
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import time

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from portable_z_sweep import checkpoint
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent


def interval(previous,rows):
    first,last=rows
    if (previous['counts']!=[66867,67940,67940]
            or struct.pack('=d',previous['beta'])!=struct.pack('=d',expected_beta(2))
            or first!=previous['completed']+1 or not first<=last<=66867 or last-first+1>8192):
        raise ValueError('Noncontiguous or incompatible2K Z interval')
    return first,last


def readback(root,previous,rows,context):
    root=Path(root);previous=Path(previous);old=checkpoint(previous);first,last=interval(old,rows)
    current=checkpoint(root)
    if (current['context']!=context or old['context']!=context or current['counts']!=old['counts']
            or current['completed']!=last or struct.pack('=d',current['beta'])!=struct.pack('=d',old['beta'])):
        raise ValueError('Changed continuation Z checkpoint context')
    with (previous/'z-checkpoint.bin').open('rb') as a,(root/'z-checkpoint.bin').open('rb') as b:
        if a.read(8*old['completed'])!=b.read(8*old['completed']):
            raise ValueError('Previously completed left Z changed')
    console=(root/'native.log').read_text()
    if (console.count('TEMPERATURE_Z_CHECKPOINT_PASS')!=1 or 'TEMPERATURE_Z_DIRECT_BITWISE_PASS' in console
            or 'Z_SWEEP_SPLIT_BITWISE_PASS' in console):raise ValueError('Different native continuation mode')
    times=[line.split() for line in console.splitlines() if line.strip().startswith('Z_SWEEP_ROWS_WALL')]
    states=[line.split() for line in console.splitlines() if line.strip().startswith('TEMPERATURE_Z_CONTEXT')]
    if len(times)!=1 or len(states)!=1:raise ValueError('Incomplete continuation timing/context')
    wall=float(times[0][3]);state=states[0]
    if (list(map(int,times[0][1:3]))!=rows or not math.isfinite(wall) or wall<=0
            or float(state[1])!=2 or struct.pack('=d',float(state[2]))!=struct.pack('=d',current['beta'])
            or list(map(int,state[3:]))!=rows):raise ValueError('Different timed continuation context')
    complete=last==66867
    if complete:
        lines=(root/'full-z.meta').read_text().splitlines()
        if len(lines)!=4:raise ValueError('Incomplete full Z metadata')
        scalars=list(map(float,lines[2].split()))
        if (len(lines)!=4 or lines[0]!='native-Z-v1; binary64 Fortran order'
                or list(map(int,lines[1].split()))!=[66867,67940,67940,100,1]
                or len(scalars)!=8 or not all(map(math.isfinite,scalars)) or lines[3].strip()!='F'
                or struct.pack('=d',scalars[0])!=struct.pack('=d',current['beta'])
                or (root/'full-z.bin').read_bytes()!=(root/'z-checkpoint.bin').read_bytes()
                or console.count('CHECKED_FULL_Z_FS ')!=1):raise ValueError('Different completed Z export')
    elif (root/'full-z.bin').exists() or (root/'full-z.meta').exists():
        raise ValueError('Unexpected full Z from partial segment')
    return dict(temperature_kelvin=2,beta=current['beta'],checkpoint=current,rows=rows,
                predecessor_checkpoint=old,previous_left_Z_bytes_unchanged=True,cached_rows_wall_s=wall,
                ordered_sweep_complete=complete,full_export_bytes_equal=complete,full_Z_qualified=False,
                new_gap_solved=False,physical_response_verified=False)


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different temperature segment owner')
    if any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/n).exists() for n in ('temperature-z.x','z-checkpoint.bin','temperature-segment-readback.json')):
        raise ValueError('Fresh native continuation build required')
    pins=check_pins(m)
    pm,pr,closure=accepted(m['previous_manifest'],m['previous_result'],'temperature',m['previous_readback_name'])
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Different accepted temperature predecessor')
    previous=Path(pm['cwd']);first,last=interval(pr['checkpoint'],m['rows'])
    if (pm['context_sha256']!=m['context_sha256'] or pm['qe_root']!=m['qe_root']
            or digest(root/'temperature-context.json')!=m['context_sha256']
            or (root/'temperature-context.json').read_bytes()!=(previous/'temperature-context.json').read_bytes()
            or (root/'native.in').read_bytes()!=(previous/'native.in').read_bytes()):
        raise ValueError('Different temperature microscopic/build context')
    geometry=(previous/'temperature-z-control.in').read_text().splitlines()[1]
    expected=f'temperature-Z-control-v1\n{geometry}\n{m["context_sha256"]}\n2\n{first} {last}\n{previous}\nsweep\n'
    if (root/'temperature-z-control.in').read_text()!=expected:raise ValueError('Different contiguous native control')
    require(pins,(Path(__file__).resolve(),R/'temperature_z_driver.f90',R/'temperature_z_control.f90',R/'temperature_z.mk',
                  root/'native.in',root/'temperature-z-control.in',root/'temperature-context.json'))
    build=['/usr/bin/make','-f',str(R/'temperature_z.mk'),'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-z.x']
    if m['build_command']!=build:raise ValueError('Different source-only continuation build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    objects={p.name for p in root.glob('*.o')}
    if objects!={'temperature_z_driver.o','temperature_z_control.o','z_checkpoint.o','prefix_operator.o','zsf_workspace.o',
                 'native_rotation.o','slab_operator.o','native_state_io.o','native_coefficients.o','hash_stream.o','hash_pipe.o'}:
        raise ValueError('Different fresh continuation object closure')
    began=time.perf_counter()
    done=subprocess.run([str(root/'temperature-z.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-began
    result=readback(root,previous,m['rows'],m['context_sha256']);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed temperature segment manifest')
    outputs=['build.log','native.log','temperature-z.x','z-checkpoint.meta','z-checkpoint.bin']
    if result['ordered_sweep_complete']:outputs+=['full-z.meta','full-z.bin']
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                  source_build_wall_s=build_s,native_setup_and_rows_wall_s=native_s,fresh_custom_compile_count=11,
                  historical_custom_objects_used=False,outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-segment-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
