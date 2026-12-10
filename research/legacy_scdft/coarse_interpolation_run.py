"""Fresh source-only coarse-node interpolation control, accepted geometry parent."""
import json
from pathlib import Path
import subprocess
import sys

from coarse_interpolation_probe import read_result, source
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require

RESEARCH=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())] or Path.cwd()!=root:
        raise ValueError('Different interpolation-control owner')
    if any((root/n).exists() for n in ('interpolation.f90','interpolation.x','interpolation-readback.json','without-tr','with-tr')):
        raise ValueError('Fresh interpolation-control outputs required')
    pins=check_pins(m)
    require(pins,(Path(m['parent_manifest']),Path(m['parent_result']),Path(m['tetra_source']),
                  RESEARCH/'coarse_interpolation_probe.py',RESEARCH/'coarse_interpolation_control.f90',Path(__file__).resolve()))
    parent,pr,closure=accepted(m['parent_manifest'],m['parent_result'],'geometry','geometry-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()) or pr['portable_native_routine_exact'] is not True:
        raise ValueError('Geometry parent closure differs')
    if [x['assignments'] for x in pr['cases']]!=[638976,1277952] or any(x['uncovered_pairs'] for x in pr['cases']):
        raise ValueError('Incomplete registered parent geometry')
    upstream=Path(parent['source']);compiler=Path(parent['compiler'])
    require(pins,(upstream,compiler,RESEARCH/'shifted_kernel_geometry.py'))
    src=root/'interpolation.f90'
    src.write_text(source(upstream.read_bytes(),Path(m['tetra_source']).read_bytes(),
                          (RESEARCH/'coarse_interpolation_control.f90').read_text()))
    command=[str(compiler),'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(src),'-o',str(root/'interpolation.x')]
    (root/'build-command.json').write_text(json.dumps(command)+'\n')
    done=subprocess.run(command,cwd=root,capture_output=True,text=True,check=True)
    (root/'build.log').write_text(done.stdout+done.stderr)
    rows=[];outputs=['interpolation.f90','interpolation.x','build-command.json','build.log']
    for i,name in enumerate(('without-tr','with-tr')):
        d=root/name;d.mkdir();data=(Path(parent['cwd'])/name/'geometry.in').read_text()
        if not data.startswith('shifted-kernel-geometry-v1\n'):raise ValueError('Changed parent native control')
        (d/'geometry.in').write_text(data.replace('shifted-kernel-geometry-v1\n','coarse-interpolation-control-v1\n',1))
        done=subprocess.run([str(root/'interpolation.x')],cwd=d,capture_output=True,text=True,check=True)
        (d/'console.log').write_text(done.stdout+done.stderr)
        if done.stdout.count('COARSE_INTERPOLATION_COMPLETE; no interaction payload or gap solve')!=1:
            raise ValueError('Incomplete interpolation native console')
        row=read_result(d/'coarse-interpolation.txt')
        if row['direct_assignments']!=pr['cases'][i]['assignments']:
            raise ValueError('Direct coefficients disagree with qualified material geometry')
        rows.append(dict(row,time_reversal=bool(i)))
        outputs.extend(str(p.relative_to(root)) for p in sorted(d.iterdir()) if p.is_file())
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed interpolation manifest')
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),cases=rows,
                gap_solved=False,off_grid_values_qualified=False,physical_response_verified=False,
                outputs={name:identity(root/name) for name in outputs})
    (root/'interpolation-readback.json').write_text(json.dumps(result,indent=2)+'\n');return result


if __name__=='__main__':run(Path.cwd())
