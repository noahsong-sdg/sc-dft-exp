"""Pinned original32 material stencil control; no response or gap transfer."""
import array
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from native_dense_band_mesh import context
from native_derivative_bridge import source
from nested_band_mesh import energy, mapping
from nested_band_derivatives import directional

RESEARCH = Path(__file__).resolve().parent
Q = (.31, -.7, .23)


def run(root):
    root = Path(root).resolve(); mp = root/'run-manifest.json'
    before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd()!=root or m['cwd']!=str(root)
            or m['command']!=[sys.executable,str(Path(__file__).resolve())]):
        raise ValueError('Different material derivative owner')
    if m.get('grid')!=32 or m.get('sample_stride')!=4 or m.get('q')!=list(Q):
        raise ValueError('Changed original32 derivative protocol')
    if any((root/name).exists() for name in ('2','4','derivative-readback.json')):
        raise ValueError('Fresh derivative outputs required')
    pins = check_pins(m)
    require(pins, (Path(m['xml']),Path(m['a2f']),Path(m['upstream']),Path(m['compiler']),
                   RESEARCH/'native_band_derivative_run.py',RESEARCH/'native_derivative_bridge.py',
                   RESEARCH/'nested_band_derivatives.py',RESEARCH/'nested_band_mesh.py',
                   RESEARCH/'native_dense_band_mesh.py',RESEARCH/'current_moment_geometry.py'))
    mesh = context(m['xml'],m['a2f'],32)
    indices = mapping(mesh['fractional_coordinates'],mesh['rotations'],32)
    # Reference native routine requires a dense array; only32, one case at a time.
    dense = array.array('d',(energy(mesh,indices,p,b) for p in product(range(32),repeat=3) for b in range(26)))
    samples = list(product(range(0,32,4),repeat=3)); rows=[]; outputs=[]
    for order in (2,4):
        d=root/str(order);d.mkdir();src=d/'bridge.f90'
        src.write_text(source(Path(m['upstream']).read_bytes(),order))
        command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(src),'-o',str(d/'bridge.x')]
        (d/'build-command.json').write_text(json.dumps(command)+'\n')
        build=subprocess.run(command,cwd=d,capture_output=True,text=True,check=True)
        (d/'build.log').write_text(build.stdout+build.stderr)
        (d/'derivative-control.in').write_text('native-derivative-v1\n32 26\n.31 -.7 .23\n')
        (d/'derivative-energy.bin').write_bytes(dense.tobytes())
        done=subprocess.run([str(d/'bridge.x')],cwd=d,capture_output=True,text=True,check=True)
        (d/'console.log').write_text(done.stdout+done.stderr)
        native=array.array('d');native.frombytes((d/'derivative-native.bin').read_bytes())
        count=26*32**3
        if len(native)!=3*count or done.stdout.count('NATIVE_DERIVATIVE_COMPLETE; no gap or response')!=1:
            raise ValueError('Incomplete native material derivative')
        errors=[0.,0.,0.]
        for p in samples:
            for b in range(26):
                v,c=directional(mesh,indices,p,b,Q,order)
                j=26*(p[2]+32*p[1]+32**2*p[0])+b
                for k,expected in enumerate((v,c,dense[j]+c)):
                    errors[k]=max(errors[k],abs(expected-native[k*count+j]))
        if max(errors)>1e-10:raise ValueError('Native material stencil differs')
        rows.append(dict(order=order,checked_states=len(samples)*26,total_states=count,
                         max_errors_ry=errors,tolerance_ry=1e-10,all_states_checked=False))
        outputs.extend(p for p in sorted(d.iterdir()) if p.is_file())
        del native
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed derivative manifest')
    result=dict(cases=rows,inputs_unchanged=True,terminal_guard_pass=False,manifest_sha256=digest(mp),
                dense_reference_energy_bytes=len(dense)*8,lazy_evaluator_dense_copy=False,
                derivative_convergence_bounded=False,gap_transferred=False,physical_response_verified=False,
                outputs={str(p.relative_to(root)):identity(p) for p in outputs})
    (root/'derivative-readback.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
