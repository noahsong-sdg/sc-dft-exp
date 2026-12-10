"""Updated original64-training-row spectrum from saved kernels; no inverse adoption."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from compact_tile_material import accepted
from defect_spectrum_run import OUTPUTS
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from updated_spectrum_readback import check

RESEARCH=Path(__file__).resolve().parent


def stage(manifest,result,destination):
    parent,recorded,pins=accepted(manifest,result,'material','inverse-readback.json');root=Path(destination).resolve()
    if root.exists():raise ValueError('Fresh updated spectrum owner required')
    if recorded['inverse_adopted'] is not False or recorded['full_space_norm_measured'] is not False:raise ValueError('Different diagnostic parent scope')
    left,right,oldr=parent['counts'];rank=oldr+3
    if min(left,right)<64 or not 1<=oldr or rank>64:raise ValueError('Invalid updated training geometry')
    smp=RESEARCH/'defect_row_spectrum001_manifest.json';require(pins,(smp,));original=json.loads(smp.read_text())
    if original['counts'][:2]!=parent['counts'][:2]:raise ValueError('Different original training geometry')
    original_state=Path(original['compact'])/'compact-state.bin';require(pins,(original_state,))
    if digest(original_state)!=digest(Path(parent['compact'])/'compact-state.bin'):raise ValueError('Different original physical training state')
    tiles=Path(original['tiles']);source=Path(parent['compact']);trials=Path(parent['trials']);full=Path(parent['full']);reference=Path(parent['cwd'])
    inputs=[source/name for name in ('compact-q.bin','compact-u.bin','compact-state.bin','compact-state.meta')]
    inputs += [trials/'trial-inputs.bin',full/'enrichment-actions.bin',reference/'enriched-c.bin',reference/'enriched-rows.bin',reference/'enriched-norms.bin']
    inputs += [tiles/f'compact-kernel-{i}.bin' for i in (1,2)];require(pins,inputs)
    root.mkdir();compact=root/'compact';compact.mkdir();defect=root/'defect';defect.mkdir()
    for name,extra in (('compact-q.bin',trials/'trial-inputs.bin'),('compact-u.bin',full/'enrichment-actions.bin')):
        with (compact/name).open('xb') as out:
            for path in (source/name,extra):
                with path.open('rb') as stream:shutil.copyfileobj(stream,out,1024*1024)
        if (compact/name).stat().st_size!=8*(left+right)*rank:raise ValueError('Different merged analysis basis shape')
    shutil.copy2(source/'compact-state.bin',compact/'compact-state.bin')
    lines=(source/'compact-state.meta').read_text().splitlines()
    if len(lines)!=6 or list(map(int,lines[1].split()))!=[left,right,max(left,right),oldr]:raise ValueError('Different merged analysis state')
    lines[1]=f'{left} {right} {max(left,right)} {rank}';(compact/'compact-state.meta').write_text('\n'.join(lines)+'\n')
    shutil.copy2(reference/'enriched-c.bin',defect/'compact-c.bin')
    compiler=Path(shutil.which('gfortran')).absolute();sdk=Path(parent['sdk'])
    control='retained-defect-row-spectrum-v1\n'+'\n'.join(map(str,(compact,defect,tiles)))+f'\n{left} {right} {rank} 64\n'
    (root/'spectrum-control.in').write_text(control)
    for path in (*compact.iterdir(),defect/'compact-c.bin',root/'spectrum-control.in',Path(__file__).resolve(),RESEARCH/'updated_spectrum_readback.py',RESEARCH/'defect_row_spectrum.f90',RESEARCH/'macos_native_guard_v2.py',compiler,compiler.resolve(),sdk,Path(sys.executable),Path(sys.executable).resolve()):
        item=identity(path)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Conflicting updated spectrum pin')
        pins[item['path']]=item
    m=dict(cwd=str(root),command=[sys.executable,str(Path(__file__).resolve())],files=list(pins.values()),compact=str(compact),defect=str(defect),tiles=str(tiles),reference=str(reference),counts=[left,right,rank],compiler=str(compiler),sdk=str(sdk),guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,guard_source_sha256=digest(RESEARCH/'macos_native_guard_v2.py'),scope=__doc__,parent_manifest=str(Path(manifest).resolve()),parent_result=str(Path(result).resolve()))
    (root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different updated spectrum owner')
    if any((root/name).exists() for name in (*OUTPUTS,'spectrum-readback.json')):raise ValueError('Fresh updated spectrum outputs required')
    pins=check_pins(m);require(pins,(RESEARCH/'defect_row_spectrum.f90',RESEARCH/'updated_spectrum_readback.py',root/'spectrum-control.in',Path(m['compiler']),Path(m['sdk'])))
    expected='retained-defect-row-spectrum-v1\n'+'\n'.join(m[k] for k in ('compact','defect','tiles'))+'\n'+' '.join(map(str,(*m['counts'],64)))+'\n'
    if (root/'spectrum-control.in').read_text()!=expected:raise ValueError('Different updated spectrum control')
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(RESEARCH/'defect_row_spectrum.f90'),m['sdk'],'-o',str(root/'spectrum.x')]
    (root/'spectrum-build-command.json').write_text(json.dumps(command)+'\n')
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1')
    for command in (command,[str(root/'spectrum.x')]):
        done=subprocess.run(command,cwd=root,env=env,check=True,capture_output=True,text=True)
        print(done.stdout,end='');print(done.stderr,end='',file=sys.stderr)
    if done.stdout.count('RETAINED_ROW_SPECTRUM_COMPLETE; no new kernels or adopted directions')!=1:raise ValueError('Incomplete updated spectrum console')
    checked=check(root,*(m[k] for k in ('compact','defect','tiles','counts','reference')));check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed updated spectrum manifest')
    out=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),**checked,outputs={name:identity(root/name) for name in OUTPUTS})
    (root/'spectrum-readback.json').write_text(json.dumps(out,indent=2)+'\n');return out


if __name__=='__main__':run(Path.cwd())
