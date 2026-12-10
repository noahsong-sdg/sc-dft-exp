"""Source-only ordered2K image segments and direct/split qualification."""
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
from temperature_trial_image_run import context_record
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent
COUNTS=[66867,67940,67940,51]
N=67940


def ordered_context(geometry,completed,trials):
    result=context_record(geometry,completed,trials)
    result.pop('left_blocks')
    result.update(schema='temperature-2K-ordered-images-v1',tile_width=64,ordered_unnormalized=True)
    return result


def checkpoint_metadata(root,context,completed):
    root=Path(root);lines=(root/'linear-image-checkpoint.meta').read_text().splitlines()
    if (len(lines)!=4 or lines[0]!='ordered-linear-image-checkpoint-v1; unnormalized partial sums'
            or lines[1]!=context or list(map(int,lines[2].split()))!=COUNTS+[completed]
            or struct.pack('=d',float(lines[3]))!=struct.pack('=d',expected_beta(2))
            or (root/'linear-image-checkpoint.bin').stat().st_size!=16*N*51):
        raise ValueError('Stale ordered2K image checkpoint')


def readback(root,previous,rows,context):
    root=Path(root);first,last=rows
    if (not 1<=first<=last<=66867 or last-first+1>8192 or (first-1)%64
            or (last!=66867 and last%64) or ((first==1)!=(previous=='-'))):
        raise ValueError('Invalid ordered image range/predecessor')
    checkpoint_metadata(root,context,last)
    if previous!='-':checkpoint_metadata(previous,context,first-1)
    lines=(root/'temperature-image-diagnostics.meta').read_text().splitlines()
    if (len(lines)!=5 or lines[0]!='temperature-2K-ordered-images-v1; unnormalized; no gap or mode'
            or list(map(int,lines[1].split()))!=rows or lines[4]!=context):raise ValueError('Stale image diagnostics')
    diagnostics=list(map(float,lines[2].split()));wall=float(lines[3])
    if (len(diagnostics)!=4 or not all(map(math.isfinite,diagnostics+[wall])) or min(diagnostics)<0
            or diagnostics[3]>1e-10 or wall<=0):raise ValueError('Invalid image diagnostics')
    raw=(root/'temperature-image-controls.bin').read_bytes()
    if len(raw)!=8*612:raise ValueError('Ordered image control shape')
    values=struct.unpack('<612d',raw);expected,actual=values[:306],values[306:]
    if not all(map(math.isfinite,values)):raise ValueError('Nonfinite image controls')
    error=max(abs(a-b) for a,b in zip(expected,actual));largest=max(map(abs,expected));bound=2e-13+2e-12*largest
    if diagnostics[:3]!=[error,bound,largest] or error>bound:raise ValueError('Uncached image mismatch/bound')
    before=None if previous=='-' else (Path(previous)/'linear-image-checkpoint.bin').open('rb')
    selected=0.
    try:
        with (root/'linear-image-checkpoint.bin').open('rb') as incoming:
            for v in range(51):
                payload=incoming.read(16*N);column=array.array('d');column.frombytes(payload)
                prior=bytes(16*N) if before is None else before.read(16*N)
                old=array.array('d');old.frombytes(prior)
                if not all(map(math.isfinite,column)) or not all(map(math.isfinite,old)):raise ValueError('Nonfinite checkpoint')
                if any(column[last:N]) or any(old[first-1:N]):raise ValueError('Nonzero uncomputed/padded left image')
                if payload[:8*(first-1)]!=prior[:8*(first-1)]:raise ValueError('Changed prior left image bytes')
                for k,i in enumerate((first,(first+last)//2,last)):
                    selected=max(selected,abs(column[i-1]-actual[k+6*v]))
                for k,j in enumerate((1,N//2,N)):
                    selected=max(selected,abs(column[N+j-1]-old[N+j-1]-actual[k+3+6*v]))
    finally:
        if before is not None:before.close()
    if selected>bound:raise ValueError('Persisted image/control mismatch')
    console=(root/'native.log').read_text();records=[x.split() for x in console.splitlines() if x.strip().startswith('TEMPERATURE_IMAGE_ROWS_WALL')]
    if (console.count('TEMPERATURE_IMAGE_UNCACHED_CHECKPOINT_PASS')!=1 or len(records)!=1
            or list(map(int,records[0][1:3]))!=rows or float(records[0][3])!=wall):raise ValueError('Native ordered image marker/timing')
    return dict(rows=rows,completed=last,rows_wall_s=wall,uncached_error=error,uncached_bound=bound,
                gram_error=diagnostics[3],saved_control_error=selected,prior_left_bytes_unchanged=True,
                full_images_complete=last==66867,unnormalized=True,new_gap_solved=False,physical_response_verified=False)


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different image owner')
    if any(root.glob('*.o')) or any(root.glob('*.mod')) or (root/'temperature-image.x').exists():raise ValueError('Fresh image build required')
    pins=check_pins(m)
    pm,pr,closure=accepted(m['pilot_manifest'],m['pilot_result'],'trialimage','trial-image-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()) or pr['trial_columns']!=51 or pr['temperature_kelvin']!=2:raise ValueError('Unaccepted image pilot')
    om=json.loads(Path(pm['oracle_manifest']).read_text());completed=Path(json.loads(Path(om['completed_manifest']).read_text())['cwd'])
    geometry=Path(pm['geometry_root']);trials=Path(pm['cwd'])/'trials'
    if (digest(root/'image-context.json')!=m['context_sha256']
            or json.loads((root/'image-context.json').read_text())!=ordered_context(geometry,completed,trials)):
        raise ValueError('Different ordered image context')
    cases=m['cases']
    if m['phase']=='qualification':
        expected=[dict(name='direct',rows=[1,128],previous='-'),dict(name='head',rows=[1,64],previous='-'),
                  dict(name='tail',rows=[65,128],previous=str(root/'head'))]
        if cases!=expected:raise ValueError('Different split qualification')
    elif m['phase']=='segment':
        if len(cases)!=1 or cases[0]['name']!='segment':raise ValueError('Different production case')
        _,qr,qclosure=accepted(m['qualification_manifest'],m['qualification_result'],'images','temperature-image-readback.json')
        if not qr['direct_split_bitwise_equal'] or any(pins.get(k)!=v for k,v in qclosure.items()):raise ValueError('Unqualified split images')
        if cases[0]['rows'][0]>1:
            prevm,prevr,prevclosure=accepted(m['previous_manifest'],m['previous_result'],'images','temperature-image-readback.json')
            if (prevm['phase']!='segment' or prevm['context_sha256']!=m['context_sha256']
                    or cases[0]['previous']!=str(Path(prevm['cwd'])/'segment')
                    or prevr['cases'][0]['completed']!=cases[0]['rows'][0]-1
                    or any(pins.get(k)!=v for k,v in prevclosure.items())):raise ValueError('Unaccepted image predecessor')
    else:raise ValueError('Unknown image phase')
    required=[Path(__file__).resolve(),R/'temperature_image_driver.f90',R/'temperature_image_control.f90',
              R/'temperature_image.mk',root/'image-context.json',trials/'trial-Q.meta',trials/'trial-Q.bin']
    for case in cases:
        name=case['name']
        if name not in ('direct','head','tail','segment'):raise ValueError('Invalid case name')
        directory=root/name
        if any((directory/n).exists() for n in ('linear-image-checkpoint.bin','temperature-image-diagnostics.meta','native.log')):
            raise ValueError('Fresh image case required')
        first,last=case['rows'];previous=case['previous']
        control=f'temperature-2K-ordered-images-v1\n{geometry}\n{completed}\n{trials}\n{m["context_sha256"]}\n{first} {last}\n{previous}\n'
        if ((directory/'temperature-image-control.in').read_text()!=control
                or (directory/'native.in').read_bytes()!=(completed/'native.in').read_bytes()):raise ValueError('Different image case input')
        required.extend([directory/'native.in',directory/'temperature-image-control.in'])
    require(pins,required)
    build=['/usr/bin/make','-f',str(R/'temperature_image.mk'),'RESEARCH='+str(R),'QE_ROOT='+om['qe_root'],'temperature-image.x']
    if m['build_command']!=build:raise ValueError('Different image build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    objects={'temperature_image_driver','temperature_image_control','linear_image_checkpoint','temperature_trial_q','block_linear_operator',
             'native_rotation','slab_operator','cached_kel','cached_phonon','tiled_operator','tc_native_oracle','native_coefficients',
             'streamed_coulomb','saved_coulomb','native_state_io','hash_stream','hash_pipe'}
    if {p.name for p in root.glob('*.o')}!={x+'.o' for x in objects}:raise ValueError('Different image object closure')
    results=[];outputs=['build.log','temperature-image.x']
    for case in cases:
        directory=root/case['name'];began=time.perf_counter()
        done=subprocess.run([str(root/'temperature-image.x'),'-in',str(directory/'native.in')],cwd=directory,capture_output=True,text=True)
        (directory/'native.log').write_text(done.stdout+done.stderr);done.check_returncode()
        result=readback(directory,case['previous'],case['rows'],m['context_sha256'])
        result['native_setup_and_rows_wall_s']=time.perf_counter()-began;results.append(result)
        outputs.extend(case['name']+'/'+name for name in ('native.log','linear-image-checkpoint.meta','linear-image-checkpoint.bin',
                       'temperature-image-diagnostics.meta','temperature-image-controls.bin'))
    equal=False
    if m['phase']=='qualification':
        equal=digest(root/'direct/linear-image-checkpoint.bin')==digest(root/'tail/linear-image-checkpoint.bin')
        if not equal:raise ValueError('Direct/split ordered images differ bitwise')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed image manifest')
    result=dict(temperature_kelvin=2,context_sha256=m['context_sha256'],phase=m['phase'],cases=results,
                direct_split_bitwise_equal=equal,terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                source_build_wall_s=build_s,fresh_custom_compile_count=17,old_operator_images_imported=False,
                full_basis_built=False,new_gap_solved=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in outputs})
    (root/'temperature-image-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
