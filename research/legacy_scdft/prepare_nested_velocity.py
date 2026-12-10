"""Own a pinned same32/nested64 velocity payload at original32 nodes."""
import json
from pathlib import Path
import sys

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require
from native_dense_band_mesh import context
from nested_band_mesh import mapping
from nested_velocity_payload import write

RESEARCH=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if (Path.cwd()!=root or m['cwd']!=str(root)
            or m['command']!=[sys.executable,str(Path(__file__).resolve())]):
        raise ValueError('Different nested velocity preparation owner')
    if (m.get('coarse_grid')!=32 or m.get('source_grid') not in (32,64)
            or m.get('q')!=[1e-12,0.,0.]):
        raise ValueError('Changed nested velocity preparation protocol')
    if any((root/name).exists() for name in ('nested-velocity.in','nested-velocity.bin','velocity-preparation.json')):
        raise ValueError('Fresh velocity preparation required')
    pins=check_pins(m)
    require(pins,(Path(m['xml']),Path(m['a2f']),Path(__file__).resolve(),
                  RESEARCH/'native_dense_band_mesh.py',RESEARCH/'nested_band_mesh.py',
                  RESEARCH/'nested_velocity_payload.py'))
    mesh=context(m['xml'],m['a2f'],m['source_grid'])
    indices=mapping(mesh['fractional_coordinates'],mesh['rotations'],m['source_grid'])
    size=write(root,mesh,indices,32,m['q'])
    if size!=26*32**3*8:raise ValueError('Changed original32 velocity payload shape')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed velocity preparation manifest')
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                source_grid=m['source_grid'],coarse_grid=32,bands=26,states=26*32**3,
                velocity_stencil_order=4,q=m['q'],payload_bytes=size,dense_source_energies_allocated=False,
                gap_transferred=False,derivative_convergence_bounded=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in ('nested-velocity.in','nested-velocity.bin')})
    (root/'velocity-preparation.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
