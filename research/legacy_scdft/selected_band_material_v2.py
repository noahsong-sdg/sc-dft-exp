"""Read registered two-channel band7 data; independently hash selected raw slices."""
import array
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys

from selected_band_q_order import numeric_geometry
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require

RESEARCH=Path(__file__).resolve().parent


def selected_digest(paths,nb,nk,nc,grid,band,lz=True):
    if sys.byteorder!='little' or array.array('d').itemsize!=8:
        raise ValueError('Native little-endian binary64 required')
    if (not 1<=band<=nb<=26 or not 1<=nk<=512 or not 1<=nc<=10 or len(grid)!=3
            or any(not 1<=x<=8 for x in grid) or nk!=grid[0]*grid[1]*grid[2]):
        raise ValueError('Bounded selected-band dimensions required')
    h=hashlib.sha256();record_bytes=8*nc*nb*nb*nk
    for path in paths:
        with Path(path).open('rb') as f:
            def record(size):
                if f.read(4)!=struct.pack('<i',size):raise ValueError('Native header record size')
                data=f.read(size)
                if f.read(4)!=struct.pack('<i',size):raise ValueError('Native header trailer')
                return data
            if struct.unpack('<3i',record(12))!=tuple(grid) or struct.unpack('<i',record(4))!=(nb,):
                raise ValueError('Changed selected-band header')
            record(24)
            if struct.unpack('<i',record(4))!=(nc,):raise ValueError('Changed coefficient count')
            header=f.tell()
            for k in range(nk):
                offset=8*nc*(k*nb*nb+(band-1)*nb)
                f.seek(header+4+offset);p=array.array('d');p.fromfile(f,nc*nb)
                f.seek(header+record_bytes+12+offset);s=array.array('d');s.fromfile(f,nc*nb)
                selected=array.array('d')
                for j in range(nb):
                    a=p[j*nc:(j+1)*nc];b=s[j*nc:(j+1)*nc]
                    selected.extend(x+y for x,y in zip(a,b))
                    selected.extend((2*y-(x+y) for x,y in zip(a,b)) if lz else b)
                h.update(selected.tobytes())
    return h.hexdigest()


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different selected-band owner')
    if any((root/n).exists() for n in ('reader.x','hash.o','geometry.in','reader-control.in','reader-readback.json','selected-both-channels.bin')):
        raise ValueError('Fresh selected-band outputs required')
    pins=check_pins(m)
    parent,_,closure=accepted(m['geometry_manifest'],m['geometry_result'],'geometry','geometry-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Geometry parent closure differs')
    files=[RESEARCH/'selected_band_reader_probe.f90',RESEARCH/'portable_gap/streamed_coulomb.f90',
           RESEARCH/'portable_gap/selected_band_coulomb.f90',RESEARCH/'selected_band_reader_driver.f90']
    inputs=[Path(m['input_directory'])/('pwscf.vel'+str(i)) for i in range(1,27)]
    require(pins,(*files,*inputs,Path(m['compiler']),Path(m['c_compiler']),RESEARCH/'portable_gap/hash_stream.c',RESEARCH/'selected_band_q_order.py',Path(__file__).resolve()))
    commands=[[m['c_compiler'],'-O2','-c',str(RESEARCH/'portable_gap/hash_stream.c'),'-o',str(root/'hash.o')],
              [m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
               *map(str,files),str(root/'hash.o'),'-o',str(root/'reader.x')]]
    (root/'build-commands.json').write_text(json.dumps(commands,indent=2)+'\n')
    for command in commands:
        done=subprocess.run(command,cwd=root,capture_output=True,text=True,check=True)
        with (root/'build.log').open('a') as log:log.write(done.stdout+done.stderr)
    geometry=(Path(parent['cwd'])/'without-tr/geometry.in').read_text()
    headers=json.loads(Path(m['geometry_manifest']).read_text())['elph_headers']
    (root/'geometry.in').write_text(numeric_geometry(geometry,headers))
    (root/'reader-control.in').write_text('selected-band-reader-v1\n'+m['input_directory'].rstrip('/')+'/\n')
    done=subprocess.run([str(root/'reader.x')],cwd=root,capture_output=True,text=True)
    (root/'console.log').write_text(done.stdout+done.stderr)
    done.check_returncode()
    if done.stdout.count('SELECTED_BAND_READER_COMPLETE; no field, Z or gap solve')!=1:raise ValueError('Incomplete reader console')
    payload=root/'selected-both-channels.bin'
    expected=selected_digest(inputs,26,512,10,[8,8,8],7)
    if payload.stat().st_size!=55377920 or digest(payload)!=expected:
        raise ValueError('Selected native/Python transformed data differ')
    if 'NATIVE_SELECTED_BOTH_CHANNELS_HASH '+expected not in done.stdout:raise ValueError('Selected native SHA differs')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed selected-band manifest')
    outputs=['build-commands.json','build.log','hash.o','reader.x','geometry.in','reader-control.in','console.log','selected-both-channels.bin']
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                selected_payload_bytes=payload.stat().st_size,selected_sha256=expected,both_channels_retained=True,
                full_transformed_sha256='7b304e91a264759dc1e94b9e68d8c2e5c4b3d6094cf553f8619260fce0ecb6fe',
                native_python_selected_bytes_match=True,Z_evaluated=False,gap_solved=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in outputs})
    (root/'reader-readback.json').write_text(json.dumps(result,indent=2)+'\n');return result


if __name__=='__main__':run(Path.cwd())
