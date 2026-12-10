"""Own bounded saved88-row/rank66 diagnosis; no new kernels or adopted inverse."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from both_grid_spectrum_readback import check
from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require

RESEARCH=Path(__file__).resolve().parent
OUTPUTS=('both-grid-spectrum.x','both-grid-build-command.json','row-errors.bin','row-gram.bin','row-eigenvectors.bin',
         'sensitivity-directions.bin','basis-overlap.bin','basis-gram.bin','direction-gram.bin','row-summary.bin','row-spectrum.txt')


def inventory_item(item):
    # The committed inventory stores repository-relative public artifact paths.
    path=Path(item['path'])
    if not path.is_absolute():path=RESEARCH.parent/path
    return dict(item,path=str(path.absolute()))


def zero_bytes(stream,length):
    block=bytes(65536)
    while length:
        size=min(length,len(block));stream.write(block[:size]);length-=size


def pack_kernels(target,indices,sources,counts,expected):
    left,right=counts
    with Path(target).open('xb') as out:
        for index in indices:
            path,offset,length=sources[index]
            with Path(path).open('rb') as source:source.seek(offset);block=source.read(length)
            if len(block)!=length or hashlib.sha256(block).hexdigest()!=expected[index]:raise ValueError('Changed saved kernel row')
            if index<=left:zero_bytes(out,8*left);out.write(block)
            else:out.write(block);zero_bytes(out,8*right)
    if Path(target).stat().st_size!=8*(left+right)*len(indices):raise ValueError('Different packed kernel shape')


def stage(manifest,result,inventory,validation,destination):
    parent,recorded,pins=accepted(manifest,result,'analysis','failed-inverse-readback.json')
    if recorded.get('diagnosis_only') is not True or recorded.get('original_native_run_accepted') is not False or recorded['inverse_adopted'] is not False:raise ValueError('Different diagnosis scope')
    failed=Path(parent['failed_manifest']);require(pins,(failed,));old=json.loads(failed.read_text());left,right,oldr=old['counts'];rank=oldr+3;n=left+right
    if rank>66 or min(left,right)<64:raise ValueError('Invalid broader basis shape')
    inventory,validation=map(lambda p:Path(p).resolve(),(inventory,validation));inv=json.loads(inventory.read_text());registration=json.loads(validation.read_text())
    state=Path(old['compact'])/'compact-state.bin'
    if digest(state)!=inv['same_state_sha256'] or registration['state']!=identity(state) or registration['outcomes_evaluated'] is not False or inventory_item(registration['inventory'])!=identity(inventory):raise ValueError('Different input/validation state')
    rows=inv['available_same_state_rows_including_original_training'];indices=sorted(x['global_index'] for x in rows);expected={x['global_index']:x['sha256'] for x in rows}
    if len(indices)!=88 or len(set(indices))!=88 or any(x['global_index'] in indices for x in registration['rows']) or not set(recorded['indices_one_based'])<=set(indices):raise ValueError('Different training/validation boundary')
    sources={}
    raw_names={'enrichment_action_complete001_manifest.json':'enrichment-readback.json',
               'resolved_action_complete001_manifest.json':'resolved-action-readback.json',
               'iterative_action_complete001_manifest.json':'iterative-action-readback.json',
               'iterated_action_complete001_manifest.json':'iterated-action-readback.json'}
    for entry in inv['passes']:
        mp,rp=(inventory_item(entry[key])['path'] for key in ('manifest','result'))
        _,_,extra_pins=accepted(mp,rp,'material',raw_names[Path(mp).name])
        for path,item in extra_pins.items():
            if path in pins and pins[path]!=item:raise ValueError('Conflicting saved action ancestry')
            pins[path]=item
        paths=[Path(inventory_item(entry[key])['path']) for key in ('manifest','result','meta','state')];require(pins,paths)
        if any(identity(path)!=inventory_item(entry[key]) for path,key in zip(paths,('manifest','result','meta','state'))):raise ValueError('Changed inventory ancestry')
        meta=paths[2].read_text().splitlines();dims=list(map(int,meta[1].split()));root=paths[2].parent
        if dims[:2]!=[left,right] or dims[-1]!=left:raise ValueError('Different complete kernel geometry')
        for side,line,length,name in (('left',5,right,'enrichment-kernel-left.bin'),('right',6,left,'enrichment-kernel-right.bin')):
            path=root/name;require(pins,(path,))
            for k,local in enumerate(map(int,meta[line].split())):sources[local if side=='left' else left+local]=(path,8*length*k,8*length)
    tiles=[Path(item['path']) for item in inv['original_training_kernel_inputs']];require(pins,tiles)
    for tile,path in enumerate(tiles):
        if identity(path)!=inv['original_training_kernel_inputs'][tile] or path.stat().st_size!=8*right*32*2:raise ValueError('Changed original training kernel tile')
        for k in range(32):sources[32*tile+k+1]=(path,8*right*k,8*right)
    if set(indices)!=set(sources):raise ValueError('Incomplete saved-row inventory')
    root=Path(destination).resolve()
    if root.exists():raise ValueError('Fresh both-grid owner required')
    source=Path(old['compact']);trials=Path(old['trials']);full=Path(old['full']);reference=Path(old['cwd'])/'enriched-rows.bin';cfile=Path(old['cwd'])/'enriched-c.bin'
    require(pins,(*[source/name for name in ('compact-q.bin','compact-u.bin','compact-state.bin','compact-state.meta')],trials/'trial-inputs.bin',full/'enrichment-actions.bin',reference,cfile))
    root.mkdir();compact=root/'compact';compact.mkdir()
    for name,extra in (('compact-q.bin',trials/'trial-inputs.bin'),('compact-u.bin',full/'enrichment-actions.bin')):
        with (compact/name).open('xb') as out:
            for p in (source/name,extra):
                with p.open('rb') as stream:shutil.copyfileobj(stream,out,1024*1024)
        if (compact/name).stat().st_size!=8*n*rank:raise ValueError('Different merged broader basis')
    shutil.copy2(state,compact/'compact-state.bin');lines=(source/'compact-state.meta').read_text().splitlines()
    if len(lines)!=6 or list(map(int,lines[1].split()))!=[left,right,max(left,right),oldr]:raise ValueError('Different broader state metadata')
    lines[1]=f'{left} {right} {max(left,right)} {rank}';(compact/'compact-state.meta').write_text('\n'.join(lines)+'\n')
    kfile=root/'saved-kernel-rows.bin';pack_kernels(kfile,indices,sources,[left,right],expected)
    indexfile=root/'row-indices.txt';indexfile.write_text(''.join(f'{i}\n' for i in indices))
    control='both-grid-spectrum-v1\n'+'\n'.join(map(str,(compact,cfile,kfile,indexfile)))+f'\n{left} {right} {rank} {len(indices)}\n';(root/'both-grid-control.in').write_text(control)
    compiler=Path(shutil.which('gfortran')).absolute();sdk=Path(old['sdk'])
    for path in (inventory,validation,Path(__file__).resolve(),RESEARCH/'both_grid_spectrum.f90',RESEARCH/'both_grid_spectrum_readback.py',RESEARCH/'macos_native_guard_v2.py',compiler,compiler.resolve(),sdk,Path(sys.executable),Path(sys.executable).resolve(),*compact.iterdir(),kfile,indexfile,root/'both-grid-control.in'):
        item=identity(path)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Conflicting both-grid input')
        pins[item['path']]=item
    m=dict(cwd=str(root),command=[sys.executable,str(Path(__file__).resolve())],files=list(pins.values()),compact=str(compact),cfile=str(cfile),kfile=str(kfile),indexfile=str(indexfile),indices=indices,
        counts=[left,right,rank],reference=str(reference),reference_indices=recorded['indices_one_based'],compiler=str(compiler),sdk=str(sdk),guard_seconds=90,launch_normal_seconds=120,
        group_rss_cap_bytes=3221225472,guard_source_sha256=digest(RESEARCH/'macos_native_guard_v2.py'),scope=__doc__)
    (root/'run-manifest.json').write_text(json.dumps(m,indent=2)+'\n');return m


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:raise ValueError('Different both-grid owner')
    if any((root/name).exists() for name in (*OUTPUTS,'both-grid-readback.json')):raise ValueError('Fresh both-grid outputs required')
    pins=check_pins(m);require(pins,(root/'both-grid-control.in',RESEARCH/'both_grid_spectrum.f90',RESEARCH/'both_grid_spectrum_readback.py',Path(m['compiler']),Path(m['sdk'])))
    expected='both-grid-spectrum-v1\n'+'\n'.join(m[k] for k in ('compact','cfile','kfile','indexfile'))+'\n'+' '.join(map(str,(*m['counts'],len(m['indices']))))+'\n'
    if (root/'both-grid-control.in').read_text()!=expected or Path(m['indexfile']).read_text()!=''.join(f'{i}\n' for i in m['indices']):raise ValueError('Different both-grid control/indices')
    command=[m['compiler'],'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(RESEARCH/'both_grid_spectrum.f90'),m['sdk'],'-o',str(root/'both-grid-spectrum.x')]
    (root/'both-grid-build-command.json').write_text(json.dumps(command)+'\n');env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1')
    for command in (command,[str(root/'both-grid-spectrum.x')]):
        done=subprocess.run(command,cwd=root,env=env,check=True,capture_output=True,text=True);print(done.stdout,end='');print(done.stderr,end='',file=sys.stderr)
    if done.stdout.count('BOTH_GRID_SPECTRUM_COMPLETE; no kernels or adopted inverse')!=1:raise ValueError('Incomplete both-grid console')
    checked=check(root,*(m[k] for k in ('compact','cfile','kfile','indices','counts','reference','reference_indices')));check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed both-grid manifest')
    out=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),**checked,outputs={name:identity(root/name) for name in OUTPUTS})
    (root/'both-grid-readback.json').write_text(json.dumps(out,indent=2)+'\n');return out


if __name__=='__main__':run(Path.cwd())
