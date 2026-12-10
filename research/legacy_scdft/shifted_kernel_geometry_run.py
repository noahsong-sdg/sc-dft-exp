"""Bounded native geometry replay on released Nb q headers and crystal cell."""
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

from fetch_public_response_inputs import digest
from gap_symmetry_audit import read_rotations
from inverse_material_run import check_pins, identity, require
from nested_band_mesh import context, determinant
from shifted_kernel_geometry import compare, source

RESEARCH=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())] or Path.cwd()!=root:
        raise ValueError('Different geometry owner')
    if any((root/n).exists() for n in ('geometry.f90','geometry.x','geometry-readback.json','without-tr','with-tr')):
        raise ValueError('Fresh geometry outputs required')
    pins=check_pins(m)
    paths=[Path(m[k]) for k in ('compiler','source','portable_source','xml','rotations')]
    headers=[Path(p) for p in m['elph_headers']]
    require(pins,(*paths,*headers,RESEARCH/'shifted_kernel_geometry.py',Path(__file__).resolve()))
    n,rotations=read_rotations(m['rotations'])
    if n!=8 or len(headers)!=26 or len(set(headers))!=26:
        raise ValueError('Registered8-grid/26-q material context required')
    mesh=context(m['xml'],32)
    if set(mesh['rotations'])!=set(rotations):raise ValueError('Native/XML rotations differ')
    xml=ET.parse(m['xml']).getroot();cell=xml.find('output/atomic_structure')
    alat=float(cell.get('alat'))
    a=[tuple(float(x)/alat for x in cell.findtext('cell/a'+str(i)).split()) for i in (1,2,3)]
    det=determinant(a)
    b=[tuple((a[(j+1)%3][(i+1)%3]*a[(j+2)%3][(i+2)%3]
              -a[(j+1)%3][(i+2)%3]*a[(j+2)%3][(i+1)%3])/det for i in range(3)) for j in range(3)]
    transfers=[];cartesian=[];roundtrip=0.
    for p in headers:
        with p.open() as f:lines=[next(f).split() for _ in range(4)]
        if list(map(int,lines[0]))!=[8]*3 or list(map(int,lines[1]))!=[6,7] or lines[3]!=['3']:
            raise ValueError('Changed microscopic header dimensions')
        q=tuple(map(float,lines[2]));doubled=tuple(round(2*n*x) for x in q)
        if len(q)!=3 or max(abs(2*n*x-i) for x,i in zip(q,doubled))>1e-10 or any(i%2!=1 for i in doubled):
            raise ValueError('Changed shifted transfer grid')
        transfers.append(doubled)
        x=tuple(sum(q[j]*b[j][i] for j in range(3)) for i in range(3));cartesian.append(x)
        roundtrip=max(roundtrip,max(abs(sum(x[i]*row[i] for i in range(3))-v) for row,v in zip(a,q)))
    if roundtrip>1e-12:raise ValueError('Crystal coordinate roundtrip failed')
    pattern=r'(?ims)^SUBROUTINE k_kplusq_sym\(.*?^END SUBROUTINE k_kplusq_sym\s*$'
    upstream=Path(m['source']).read_bytes();portable=Path(m['portable_source']).read_text()
    if re.findall(pattern,upstream.decode())!=re.findall(pattern,portable):
        raise ValueError('Portable/native geometry routine differs')
    src=root/'geometry.f90';src.write_text(source(upstream))
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(src),'-o',str(root/'geometry.x')]
    (root/'build-command.json').write_text(json.dumps(command)+'\n')
    done=subprocess.run(command,cwd=root,capture_output=True,text=True,check=True)
    (root/'build.log').write_text(done.stdout+done.stderr)
    rows=[];outputs=['geometry.f90','geometry.x','build-command.json','build.log']
    for tr,name in ((False,'without-tr'),(True,'with-tr')):
        d=root/name;d.mkdir()
        values=['shifted-kernel-geometry-v1',f'8 26 {len(rotations)} '+('T' if tr else 'F')]
        values+=[' '.join(map(repr,(x for row in a for x in row)))]
        values+=[' '.join(str(s[i][j]) for s in rotations for j in range(3) for i in range(3))]
        values+=[' '.join(map(repr,(v for q in cartesian for v in q)))]
        (d/'geometry.in').write_text('\n'.join(values)+'\n')
        done=subprocess.run([str(root/'geometry.x')],cwd=d,capture_output=True,text=True,check=True)
        (d/'console.log').write_text(done.stdout+done.stderr)
        if done.stdout.count('SHIFTED_KERNEL_GEOMETRY_COMPLETE; no interaction values or gap solve')!=1:
            raise ValueError('Incomplete native geometry console')
        row=compare(d/'geometry.bin',n,rotations,transfers,tr)
        if row['uncovered_pairs']:raise ValueError('Uncovered cross-grid interactions')
        rows.append(row)
        outputs.extend(str(p.relative_to(root)) for p in sorted(d.iterdir()) if p.is_file())
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed geometry manifest')
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),cases=rows,
                fractional_cartesian_roundtrip_max_error=roundtrip,portable_native_routine_exact=True,
                gap_solved=False,interaction_values_validated=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in outputs})
    (root/'geometry-readback.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
