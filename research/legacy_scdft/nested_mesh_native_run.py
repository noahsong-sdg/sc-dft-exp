"""Explicit native-dense32/64 band mapping; released XML is geometry metadata."""
import array
import json
import os
from pathlib import Path
import subprocess
import sys

from fetch_public_response_inputs import digest
from gap_symmetry_audit import read_rotations
from inverse_material_run import check_pins, identity, require
from nested_band_mesh import mapping, bridge_inputs
from native_dense_band_mesh import context
from public_band_grid_analysis import read_dense, shared_comparison

RESEARCH=Path(__file__).resolve().parent
NAMES=('released32','regenerated32','finer64')


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different nested-map owner')
    if (tuple(c['name'] for c in m['cases'])!=NAMES or [c['grid'] for c in m['cases']]!=[32,32,64]
            or any((root/name).exists() for name in (*NAMES,'mesh-bridge.x','build-command.json','mesh-readback.json'))):
        raise ValueError('Fresh declared nested-map outputs required')
    pins=check_pins(m)
    require(pins,(RESEARCH/'nested_band_mesh.py',RESEARCH/'native_dense_band_mesh.py',RESEARCH/'nested_band_mesh_bridge.f90',
                  RESEARCH/'mesh_equivalence.f90',Path(m['compiler']),Path(m['native_rotations'])))
    for case in m['cases']:require(pins,(Path(case['xml']),Path(case['a2f'])))
    _,rotations=read_rotations(m['native_rotations'])
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
             str(RESEARCH/'mesh_equivalence.f90'),str(RESEARCH/'nested_band_mesh_bridge.f90'),'-o',str(root/'mesh-bridge.x')]
    (root/'build-command.json').write_text(json.dumps(command)+'\n')
    subprocess.run(command,cwd=root,check=True,capture_output=True,text=True)
    outputs=['build-command.json','mesh-bridge.x'];rows=[]
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
    for case in m['cases']:
        mesh=context(case['xml'],case['a2f'],case['grid']);n=mesh['grid'];k=mesh['fractional_coordinates']
        if set(mesh['rotations'])!=set(rotations):raise ValueError('XML/native crystal rotations differ')
        serialized=read_dense(Path(case['a2f']).read_text(),n)
        reference=mesh['xml_reference'];xml_checked=case['name']!='released32';error=None
        if xml_checked:
            if len(serialized)!=len(reference['fractional_coordinates']):raise ValueError('Generated XML/native point counts differ')
            error=max(abs(a-b) for i,row in enumerate(serialized)
                      for a,b in zip(reference['energies_ry'][26*i:26*(i+1)],row['eigenvalues_ry']))
            if error>1e-12:raise ValueError('Generated XML/native energy serialization differs')
            import xml.etree.ElementTree as ET
            states=ET.parse(case['xml']).getroot().findall('output/band_structure/ks_energies')
            if any(max(abs(a-b) for a,b in zip(map(float,s.findtext('k_point').split()),r['k_tpiba']))>1e-12
                   for s,r in zip(states,serialized)):raise ValueError('Generated XML/native coordinates differ')
        expected=mapping(k,mesh['rotations'],n)
        directory=root/case['name'];directory.mkdir();bridge_inputs(directory,mesh)
        done=subprocess.run([str(root/'mesh-bridge.x')],cwd=directory,env=env,check=True,capture_output=True,text=True)
        if done.stdout.count('NESTED_MESH_MAP_COMPLETE; no derivatives or gap transfer')!=1:
            raise ValueError('Incomplete native map console')
        (directory/'console.log').write_text(done.stdout+done.stderr)
        payload=directory/'native-mesh-map.bin'
        if payload.stat().st_size!=4*n**3:raise ValueError('Changed native map shape')
        native=array.array('i');native.frombytes(payload.read_bytes())
        if any(a!=b+1 for a,b in zip(native,expected)):raise ValueError('Native/Python mesh map disagreement')
        rows.append(dict(name=case['name'],grid=n,irreducible_points=len(k),full_points=n**3,
                         all_indices_match=True,serialization_energy_max_error_ry=error,
                         xml_band_serialization_checked=xml_checked,xml_band_rows_used=False,
                         xml_point_count=len(reference['fractional_coordinates']),
                         coordinate_origin='integer0..n-1; i3+n*i2+n*n*i1; stored native map one-based',
                         dense_energy_array_allocated=False))
        outputs.extend(str(p.relative_to(root)) for p in sorted(directory.iterdir()) if p.is_file())
    dense=[read_dense(Path(c['a2f']).read_text(),c['grid']) for c in m['cases']]
    shared=[]
    for name,a,b in (('released_vs_regenerated32',dense[0],dense[1]),('regenerated32_vs64',dense[1],dense[2])):
        count,error=shared_comparison(a,b)
        if count!=897 or error>1e-6:raise ValueError('Shared native band control failed')
        shared.append(dict(name=name,points=count,energy_max_difference_ry=error,tolerance_ry=1e-6))
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed nested-map manifest')
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),cases=rows,shared_band_controls=shared,
                full_native_sctk_reader_executed=False,derivatives_evaluated=False,gap_transferred=False,
                full_space_conditioning_bounded=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in outputs})
    (root/'mesh-readback.json').write_text(json.dumps(result,indent=2)+'\n');return result


if __name__=='__main__':run(Path.cwd())
