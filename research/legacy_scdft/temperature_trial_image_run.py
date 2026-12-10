"""Fresh2K/51-column partial image pilot; no basis or gap production."""
import array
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
from temperature_trial_source import source_basis
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent
BLOCKS=[(1,64),(16717,16780),(33434,33497),(66804,66867)]
COUNTS=[66867,67940,67940,51]
HEADER='temperature-2K-trial-image-partial-v1; four64row blocks; not full images or solved gap'


def context_record(geometry,completed,trials):
    geometry,completed,trials=map(Path,(geometry,completed,trials))
    return dict(schema='temperature-2K-trial-image-pilot-v1',temperature_kelvin=2,beta=expected_beta(2),
                source_temperature_kelvin=8.05,old_operator_images_imported=False,left_blocks=[list(b) for b in BLOCKS],
                geometry={name:digest(geometry/name) for name in ('native-init.meta','native-init.bin')},
                full_Z={name:digest(completed/name) for name in ('full-z.meta','full-z.bin')},
                trial_Q={name:digest(trials/name) for name in ('trial-Q.meta','trial-Q.bin')},
                native_input_sha256=digest(completed/'native.in'),
                native_sources={name:digest(R/'portable_gap'/name) for name in ('tiled_operator.f90','block_linear_operator.f90','tc_native_oracle.f90')})


def readback(root,completed,context):
    root,completed=Path(root),Path(completed);lines=(root/'trial-image.meta').read_text().splitlines()
    if (len(lines)!=6 or lines[0]!=HEADER or list(map(int,lines[1].split()))!=COUNTS
            or struct.pack('=d',float(lines[2]))!=struct.pack('=d',expected_beta(2)) or lines[5]!=context):
        raise ValueError('Stale2K partial image metadata')
    diagnostics=list(map(float,lines[3].split()));times=list(map(float,lines[4].split()))
    if (len(diagnostics)!=4 or len(times)!=4 or not all(map(math.isfinite,diagnostics+times))
            or min(diagnostics)<0 or max(diagnostics[3:])>1e-10 or min(times)<=0):raise ValueError('Invalid partial image diagnostics')
    error,bound,largest,orth=diagnostics
    raw=(root/'trial-image-controls.bin').read_bytes()
    if len(raw)!=8*2448:raise ValueError('Partial image control shape')
    values=struct.unpack('<2448d',raw);expected,actual=values[:1224],values[1224:]
    if not all(map(math.isfinite,values)):raise ValueError('Nonfinite native image controls')
    measured=max(abs(a-b) for a,b in zip(expected,actual));scale=max(map(abs,expected));limit=2e-13+2e-12*scale
    if (error!=measured or largest!=scale or bound!=limit or measured>limit):raise ValueError('Uncached51column mismatch/bound')
    zmeta=(completed/'full-z.meta').read_text().splitlines()
    if (len(zmeta)!=4 or zmeta[0]!='native-Z-v1; binary64 Fortran order'
            or list(map(int,zmeta[1].split()))!=[66867,67940,67940,100,1] or zmeta[3].strip()!='F'
            or struct.pack('=d',float(zmeta[2].split()[0]))!=struct.pack('=d',expected_beta(2))):raise ValueError('Stale2K Z for image readback')
    z=array.array('d')
    with (completed/'full-z.bin').open('rb') as incoming:z.fromfile(incoming,2*67940)
    if ((completed/'full-z.bin').stat().st_size!=16*67940 or not all(math.isfinite(x) and 1+x>0 for x in z)):
        raise ValueError('Invalid2K Z normalization')
    if (root/'trial-image-partial.bin').stat().st_size!=16*67940*51:raise ValueError('Partial image binary shape')
    selected_error=0.
    with (root/'trial-image-partial.bin').open('rb') as incoming:
        for v in range(51):
            column=array.array('d');column.fromfile(incoming,2*67940)
            if not all(map(math.isfinite,column)):raise ValueError('Nonfinite partial image')
            cursor=0
            for b,(first,last) in enumerate(BLOCKS):
                if any(x!=0 for x in column[cursor:first-1]):raise ValueError('Nonzero uncomputed left image')
                cursor=last
                for k,i in enumerate((first,first+31,last)):
                    selected_error=max(selected_error,abs(-column[i-1]*(1+z[i-1])-actual[k+6*v+306*b]))
            if any(x!=0 for x in column[cursor:67940]):raise ValueError('Nonzero partial image padding')
            for k,j in enumerate((1,67940//2,67940)):
                reconstructed=sum(actual[k+3+6*v+306*b] for b in range(4))
                selected_error=max(selected_error,abs(-column[67940+j-1]*(1+z[67940+j-1])-reconstructed))
    if selected_error>4*bound:raise ValueError('Saved normalized images differ from native controls')
    console=(root/'native.log').read_text();records=[line.split() for line in console.splitlines() if line.strip().startswith('TRIAL_IMAGE_BLOCK_WALL')]
    if (console.count('TEMPERATURE_2K_TRIAL_IMAGE_UNCACHED_PASS')!=1 or len(records)!=4
            or any(tuple(map(int,row[1:3]))!=block or float(row[3])!=wall for row,block,wall in zip(records,BLOCKS,times))):
        raise ValueError('Different timed native partial blocks')
    return dict(temperature_kelvin=2,beta=expected_beta(2),context_sha256=context,trial_columns=51,
                left_blocks=[list(b) for b in BLOCKS],uncached_error=error,uncached_bound=bound,trial_gram_error=orth,block_wall_s=times,
                saved_selected_image_reconstruction_error=selected_error,partial_images_only=True,
                full_basis_built=False,new_gap_solved=False,physical_response_verified=False)


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different image pilot owner')
    if any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/n).exists() for n in ('temperature-trial-image.x','trial-image-partial.bin','trial-image-readback.json','basis.bin')):
        raise ValueError('Fresh partial image build required')
    pins=check_pins(m)
    om,oracle,closure=accepted(m['oracle_manifest'],m['oracle_result'],'temperatureoracle','temperature-oracle-readback.json')
    if (any(pins.get(k)!=v for k,v in closure.items()) or oracle['temperature_kelvin']!=2
            or not oracle['six_uncached_full_sums_bitwise_equal'] or not oracle['native_Fermi_average_readback_pass']):raise ValueError('Unaccepted2K Z oracle')
    cm=json.loads(Path(om['completed_manifest']).read_text());completed=Path(cm['cwd']);geometry=om['geometry_root']
    basis,meta,oldpins=source_basis(m['source_basis_manifest'],m['source_basis_result'],geometry)
    if any(pins.get(k)!=v for k,v in oldpins.items()):raise ValueError('Different source Q closure')
    qroot=root/'trials';qmeta=(qroot/'trial-Q.meta').read_text()
    expected='cross-temperature-trial-Q-v1\n66867 67940 67940 51\n'+meta[2]+'\n'+meta[3]+'\n'+digest(Path(geometry)/'native-init.bin')+'\n'+digest(basis/'basis.bin')+'\n'
    if qmeta!=expected or (qroot/'trial-Q.bin').stat().st_size!=55439040:raise ValueError('Different Q-only trial metadata')
    with (basis/'basis.bin').open('rb') as original,(qroot/'trial-Q.bin').open('rb') as trial:
        for _ in range(0,55439040,256*1024):
            chunk=trial.read(256*1024)
            if chunk!=original.read(len(chunk)):raise ValueError('Cross-temperature Q bytes changed')
    control=f'temperature-2K-trial-image-pilot-v1\n{geometry}\n{completed}\n{qroot}\n{m["context_sha256"]}\n'
    if ((root/'trial-image-control.in').read_text()!=control or (root/'native.in').read_bytes()!=(completed/'native.in').read_bytes()
            or digest(root/'trial-image-context.json')!=m['context_sha256']
            or json.loads((root/'trial-image-context.json').read_text())!=context_record(geometry,completed,qroot)):
        raise ValueError('Different image pilot context/input')
    require(pins,(Path(__file__).resolve(),R/'temperature_trial_source.py',R/'temperature_trial_image_driver.f90',
                  R/'temperature_trial_q.f90',R/'temperature_trial_image.mk',root/'native.in',root/'trial-image-control.in',
                  root/'trial-image-context.json',qroot/'trial-Q.meta',qroot/'trial-Q.bin'))
    build=['/usr/bin/make','-f',str(R/'temperature_trial_image.mk'),'RESEARCH='+str(R),'QE_ROOT='+om['qe_root'],'temperature-trial-image.x']
    if m['build_command']!=build:raise ValueError('Different source-only image build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    objects={p.name for p in root.glob('*.o')}
    expected_objects={'temperature_trial_image_driver','temperature_trial_q','block_linear_operator','native_rotation','slab_operator',
        'cached_kel','cached_phonon','tiled_operator','tc_native_oracle','native_coefficients','streamed_coulomb','saved_coulomb','native_state_io','hash_stream','hash_pipe'}
    if objects!={x+'.o' for x in expected_objects}:raise ValueError('Different fresh image object closure')
    began=time.perf_counter();done=subprocess.run([str(root/'temperature-trial-image.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-began
    result=readback(root,completed,m['context_sha256']);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed partial image manifest')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),source_build_wall_s=build_s,
        native_setup_and_pilot_wall_s=native_s,fresh_custom_compile_count=15,historical_custom_objects_used=False,
        old_operator_images_imported=False,outputs={name:identity(root/name) for name in ('build.log','native.log','temperature-trial-image.x',
        'trial-image.meta','trial-image-partial.bin','trial-image-controls.bin')})
    (root/'trial-image-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');return result


if __name__=='__main__':run(Path.cwd())
