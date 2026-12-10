"""Own fresh2K native full-Z sample checks; no gap or response qualification."""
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
from portable_z_sweep import checkpoint
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent
HEADER='first, last, first positive-dk ABS(xi)<native emin; deduplicated in that order'


def native_samples(geometry):
    geometry=Path(geometry);lines=(geometry/'native-init.meta').read_text().splitlines()
    if len(lines)!=4 or lines[0]!='native-init-v1; arrays are native binary64/int32, Fortran order':
        raise ValueError('Stale native geometry schema')
    counts=list(map(int,lines[1].split()));scalars=list(map(float,lines[2].split()))
    if (len(counts)!=7 or min(counts)<=0 or counts[2]!=max(counts[:2]) or len(scalars)!=7
            or not all(map(math.isfinite,scalars)) or scalars[1]<=0 or lines[3].strip()!='T'):
        raise ValueError('Invalid native oracle geometry')
    n=counts[2];size=2*n;start=16*counts[3];payload=(geometry/'native-init.bin').read_bytes()
    if sys.byteorder!='little' or len(payload)!=start+48*size:raise ValueError('Native geometry binary shape/endianness')
    def values(code,offset,length):
        result=array.array(code);result.frombytes(payload[offset:offset+length]);return result
    xi=values('d',start,8*size);dk=values('d',start+16*size,8*size)
    k=values('i',start+40*size,4*size);band=values('i',start+44*size,4*size)
    samples=[]
    for side,count in enumerate(counts[:2]):
        fermi=next((i for i in range(count) if dk[side*n+i]>0 and abs(xi[side*n+i])<scalars[1]),None)
        if fermi is None or fermi in (0,count-1):raise ValueError('Six distinct native oracle samples required')
        for number,index in enumerate((0,count-1,fermi),1):
            offset=side*n+index
            sample=[side+1,number,index+1,k[offset],band[offset],xi[offset],dk[offset]]
            if (not 1<=sample[3]<=counts[4] or not 1<=sample[4]<=counts[5]
                    or not all(map(math.isfinite,sample[5:]))):raise ValueError('Invalid native sample')
            samples.append(sample)
    return samples,counts,scalars


def readback(root,completed,geometry,context):
    root,completed=Path(root),Path(completed);saved=checkpoint(completed)
    if (saved['counts']!=[66867,67940,67940] or saved['completed']!=66867 or saved['context']!=context
            or struct.pack('=d',saved['beta'])!=struct.pack('=d',expected_beta(2))):
        raise ValueError('Incomplete or stale2K oracle source')
    samples,counts,scalars=native_samples(geometry)
    if counts[:4]!=[66867,67940,67940,100]:raise ValueError('Different native oracle dimensions')
    meta=(completed/'full-z.meta').read_text().splitlines();full=(completed/'full-z.bin').read_bytes()
    if (len(meta)!=4 or meta[0]!='native-Z-v1; binary64 Fortran order'
            or list(map(int,meta[1].split()))!=[66867,67940,67940,100,1] or meta[3].strip()!='F'
            or full!=(completed/'z-checkpoint.bin').read_bytes()):raise ValueError('Different completed2K export')
    zscalars=list(map(float,meta[2].split()))
    if (len(zscalars)!=8 or not all(map(math.isfinite,zscalars))
            or struct.pack('=4d',*zscalars[:4])!=struct.pack('=4d',expected_beta(2),scalars[1],scalars[2],scalars[0])):
        raise ValueError('Different full-Z physical metadata')
    lines=(root/'z-samples.meta').read_text().splitlines()
    if len(lines)!=7 or lines[0]!=HEADER:raise ValueError('Stale six-sample metadata')
    expected=b''
    for sample,line in zip(samples,lines[1:]):
        fields=line.split()
        if (len(fields)!=7 or list(map(int,fields[:5]))!=sample[:5]
                or struct.pack('=2d',*map(float,fields[5:]))!=struct.pack('=2d',*sample[5:])):
            raise ValueError('Different independently selected native sample')
        offset=8*((sample[0]-1)*67940+sample[2]-1);expected+=full[offset:offset+8]
    payload=(root/'z-oracle-samples.bin').read_bytes()
    if payload!=expected+expected or not all(map(math.isfinite,struct.unpack('<12d',payload))):
        raise ValueError('Uncached full sums differ from completed2K Z')
    console=(root/'native.log').read_text();marker='TEMPERATURE_2K_Z_SIX_UNCACHED_FULL_SUMS_BITWISE_PASS'
    state=[line.split() for line in console.splitlines() if line.strip().startswith('TEMPERATURE_2K_Z_ORACLE_CONTEXT')]
    if (console.count(marker)!=1 or len(state)!=1 or len(state[0])!=3 or state[0][2]!=context
            or struct.pack('=d',float(state[0][1]))!=struct.pack('=d',expected_beta(2))):
        raise ValueError('Missing2K native oracle termination')
    return dict(temperature_kelvin=2,beta=saved['beta'],context_sha256=context,samples=samples,
                six_uncached_full_sums_bitwise_equal=True,full_export_checkpoint_bytes_equal=True,
                native_Fermi_average_readback_pass=True,new_gap_solved=False,physical_response_verified=False,
                limitation='Six complete sampled sums, not independent exhaustive recalculation of all Z entries')


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different2K oracle owner')
    if any(root.glob('*.o')) or any(root.glob('*.mod')) or any((root/n).exists() for n in ('temperature-z-oracle.x','z-oracle-samples.bin','temperature-oracle-readback.json')):
        raise ValueError('Fresh native2K oracle build required')
    pins=check_pins(m)
    pm,pr,closure=accepted(m['completed_manifest'],m['completed_result'],'temperature','temperature-segment-readback.json')
    if (any(pins.get(k)!=v for k,v in closure.items()) or not pr['ordered_sweep_complete']
            or not pr['full_export_bytes_equal'] or pm['context_sha256']!=m['context_sha256'] or pm['qe_root']!=m['qe_root']):
        raise ValueError('Unaccepted completed2K oracle source')
    completed=Path(pm['cwd']);geometry=(completed/'temperature-z-control.in').read_text().splitlines()[1]
    expected=f'temperature-2K-Z-oracle-v1\n{geometry}\n{completed}\n{m["context_sha256"]}\n'
    if (m['geometry_root']!=geometry or (root/'temperature-z-oracle-control.in').read_text()!=expected
            or (root/'native.in').read_bytes()!=(completed/'native.in').read_bytes()):raise ValueError('Different oracle control/input')
    require(pins,(Path(__file__).resolve(),R/'temperature_z_oracle_driver.f90',R/'temperature_z_oracle_control.f90',
                  R/'temperature_z_oracle.mk',R/'portable_gap/native_oracle_z.f90',R/'portable_z_sweep.py',R/'temperature_z_run.py',
                  Path(geometry)/'native-init.meta',Path(geometry)/'native-init.bin',root/'native.in',root/'temperature-z-oracle-control.in'))
    build=['/usr/bin/make','-f',str(R/'temperature_z_oracle.mk'),'RESEARCH='+str(R),'QE_ROOT='+m['qe_root'],'temperature-z-oracle.x']
    if m['build_command']!=build:raise ValueError('Different source-only oracle build')
    began=time.perf_counter();done=subprocess.run(build,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode();build_s=time.perf_counter()-began
    if {p.name for p in root.glob('*.o')}!={'temperature_z_oracle_driver.o','temperature_z_oracle_control.o','native_oracle_z.o',
            'z_checkpoint.o','native_rotation.o','slab_operator.o','native_state_io.o','native_coefficients.o','hash_stream.o','hash_pipe.o'}:
        raise ValueError('Different fresh native oracle object closure')
    began=time.perf_counter();done=subprocess.run([str(root/'temperature-z-oracle.x'),'-in',str(root/'native.in')],cwd=root,capture_output=True,text=True)
    (root/'native.log').write_text(done.stdout+done.stderr);done.check_returncode();native_s=time.perf_counter()-began
    result=readback(root,completed,geometry,m['context_sha256']);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed2K oracle manifest')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),source_build_wall_s=build_s,
                  native_setup_and_oracle_wall_s=native_s,fresh_custom_compile_count=10,historical_custom_objects_used=False,
                  outputs={name:identity(root/name) for name in ('build.log','native.log','temperature-z-oracle.x','z-samples.meta','z-oracle-samples.bin')})
    (root/'temperature-oracle-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');return result


if __name__=='__main__':run(Path.cwd())
