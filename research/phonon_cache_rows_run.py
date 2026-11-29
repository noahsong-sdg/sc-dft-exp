"""Fresh native baseline/cache row benchmark, owned by one guarded manifest."""
from array import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from phonon_cache_row_source import cached_row
from selected_field_kernel_source import sources

R=Path(__file__).resolve().parent


def readback(root):
    root=Path(root);values=array('d');values.frombytes((root/'values.bin').read_bytes())
    if len(values)!=192 or not all(map(math.isfinite,values)):
        raise ValueError('Incomplete or nonfinite native rows')
    raw=(root/'values.bin').read_bytes();block=48*8
    if any(raw[i*block:(i+1)*block]!=raw[:block] for i in range(1,4)):
        raise ValueError('Baseline/cache row bytes differ')
    timings=[]
    for i,line in enumerate((root/'timings.txt').read_text().splitlines(),1):
        fields=line.split()
        if len(fields)!=4 or int(fields[0])!=i:raise ValueError('Invalid timing order')
        elapsed=float(fields[1]);hits,misses=map(int,fields[2:])
        if not math.isfinite(elapsed) or elapsed<=0:raise ValueError('Invalid elapsed time')
        if i in (1,4):
            if (hits,misses)!=(0,0):raise ValueError('Baseline used cache')
        elif hits<1 or misses<1 or hits+misses!=2671296:
            raise ValueError('Incomplete cached native calls')
        timings.append(dict(pass_index=i,mode='baseline' if i in (1,4) else 'cache',wall_s=elapsed,hits=hits,misses=misses))
    if len(timings)!=4:raise ValueError('Incomplete ABBA comparison')
    baseline=sum(timings[i]['wall_s'] for i in (0,3))/2
    cache=sum(timings[i]['wall_s'] for i in (1,2))/2
    return dict(rows=16,all_four_passes_bitwise_equal=True,timings=timings,
                mean_baseline_s=baseline,mean_cache_s=cache,selected_rows_speed_ratio=baseline/cache,
                full_Z_speedup_proven=False,physical_response_verified=False)


def build(root,compiler,kernel,gauss):
    root=Path(root)
    for name,text in sources(Path(kernel).read_bytes(),Path(gauss).read_bytes()).items():
        (root/name).write_text(text)
    (root/'cached_row.f90').write_text(cached_row((R/'selected_field_row.f90').read_bytes()))
    command=[compiler,'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
             *(str(root/n) for n in ('storage.f90','sctk_gauss_legendre.f90','sctk_kernel_weight.f90','initialize.f90')),
             str(R/'selected_field_row.f90'),str(R/'phonon_weight_cache.f90'),str(root/'cached_row.f90'),
             str(R/'phonon_cache_rows_driver.f90'),'-o',str(root/'rows.x')]
    (root/'build-command.json').write_text(json.dumps(command,indent=2)+'\n')
    done=subprocess.run(command,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode()


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different cache benchmark owner')
    if any((root/n).exists() for n in ('rows.x','values.bin','timings.txt','cache-readback.json')):
        raise ValueError('Fresh cache benchmark required')
    pins=check_pins(m)
    parent,_,closure=accepted(m['parent_manifest'],m['parent_result'],'field','field-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Different field closure')
    require(pins,(Path(m['compiler']),Path(m['kernel_source']),Path(m['gauss_source']),
                  Path(__file__).resolve(),R/'phonon_cache_row_source.py',R/'phonon_weight_cache.f90',
                  R/'selected_field_row.f90',R/'phonon_cache_rows_driver.f90',R/'selected_field_kernel_source.py'))
    for name in ('partners.bin','rows.in','expanded.bin'):
        shutil.copyfile(Path(parent['cwd'])/name,root/name)
    build(root,m['compiler'],m['kernel_source'],m['gauss_source'])
    done=subprocess.run([str(root/'rows.x')],cwd=root,capture_output=True,text=True)
    (root/'rows.log').write_text(done.stdout+done.stderr);done.check_returncode()
    if done.stdout.count('PHONON_CACHE_ROWS_BITWISE_PASS; no full-study speedup')!=1:
        raise ValueError('Missing cache benchmark completion')
    result=readback(root);check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed benchmark manifest')
    names=('partners.bin','rows.in','expanded.bin','storage.f90','sctk_gauss_legendre.f90',
           'sctk_kernel_weight.f90','initialize.f90','cached_row.f90','build-command.json',
           'build.log','rows.x','rows.log','values.bin','timings.txt')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                  outputs={name:identity(root/name) for name in names})
    (root/'cache-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
