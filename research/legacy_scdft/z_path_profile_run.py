"""Profile ordered Z on saved material slabs with native Coulomb basis reuse."""
from array import array
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import sys

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity,require
from selected_field_kernel_source import sources
from z_path_profile_source import STORAGE_Z,WRAPPER,cached_prefix

R=Path(__file__).resolve().parent
ZSF_SHA='3f07c34dd792f63efd27868fd1dd6d46322999969befe34be8b59b7ae3200b95'


def build(root,compiler,kernel,gauss):
    root=Path(root)
    text=sources(Path(kernel).read_bytes(),Path(gauss).read_bytes());text['storage.f90']=STORAGE_Z
    text['wrapper.f90']=WRAPPER
    prefix=(R/'portable_gap/prefix_operator.f90').read_bytes()
    text['cached_prefix.f90']=cached_prefix(prefix)
    if digest(R/'portable_gap/zsf_workspace.f90')!=ZSF_SHA:raise ValueError('Different qualified Zsf workspace')
    for name,value in text.items():(root/name).write_text(value)
    command=[compiler,'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
             str(root/'storage.f90'),str(root/'sctk_gauss_legendre.f90'),str(root/'sctk_kernel_weight.f90'),
             str(root/'initialize.f90'),str(R/'portable_gap/zsf_workspace.f90'),str(R/'phonon_weight_cache.f90'),
             str(root/'wrapper.f90'),str(R/'portable_gap/prefix_operator.f90'),str(root/'cached_prefix.f90'),
             str(R/'z_path_profile_driver.f90'),'-o',str(root/'profile.x')]
    (root/'build-command.json').write_text(json.dumps(command,indent=2)+'\n')
    done=subprocess.run(command,cwd=root,capture_output=True,text=True)
    (root/'build.log').write_text(done.stdout+done.stderr);done.check_returncode()


def readback(root):
    root=Path(root);records=[]
    for i,line in enumerate((root/'profile.txt').read_text().splitlines(),1):
        f=line.split()
        if len(f)!=9 or int(f[0])!=i:raise ValueError('Different ordered Z profile shape')
        wall=float(f[1]);hits,misses,zh,zm,zreset,zc,zbytes=map(int,f[2:])
        if not math.isfinite(wall) or wall<=0 or min(hits,misses,zh,zm,zreset,zc,zbytes)<0:
            raise ValueError('Invalid ordered Z profile timing/count')
        if i in (2,3):
            if min(hits,misses)<1 or hits+misses!=1335648:raise ValueError('Incomplete two-orientation phonon calls')
        elif hits or misses:raise ValueError('Unexpected phonon cache use')
        if i==6:
            if zh or zm:raise ValueError('Phonon-only run used Coulomb')
        elif zh+zm!=4*67940:raise ValueError('Incomplete all-band Coulomb pairs')
        if zreset or zbytes>64*1024**2:raise ValueError('Coulomb cache context/allocation changed')
        records.append(dict(pass_index=i,wall_s=wall,phonon_hits=hits,phonon_misses=misses,
                            coulomb_hits=zh,coulomb_misses=zm,coulomb_collisions=zc,coulomb_storage_bytes=zbytes))
    if len(records)!=6:raise ValueError('Incomplete ordered Z profile')
    values=array('d');values.frombytes((root/'ordered-z.bin').read_bytes())
    if len(values)!=2*67940 or not all(map(math.isfinite,values)) or any(values[4:67940]):
        raise ValueError('Invalid compact ordered Z payload')
    baseline=sum(records[i]['wall_s'] for i in (0,3))/2;cached=sum(records[i]['wall_s'] for i in (1,2))/2
    return dict(passes=records,mean_baseline_s=baseline,mean_cache_s=cached,selected_ordered_Z_speed_ratio=baseline/cached,
                component_scope='Separate branch-disabled passes; times need not add to combined time',
                full_Z_speedup_proven=False,new_gap_solved=False,physical_response_verified=False)


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different ordered Z profile owner')
    if any((root/n).exists() for n in ('profile.x','ordered-z.bin','profile.txt','z-profile-readback.json')):
        raise ValueError('Fresh ordered Z profile required')
    pins=check_pins(m)
    pm,_,closure=accepted(m['parent_manifest'],m['parent_result'],'field','field-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Different accepted material slabs')
    registration=Path(m['registration'])
    require(pins,(registration,Path(m['compiler']),Path(m['kernel_source']),Path(m['gauss_source']),
                  Path(__file__).resolve(),R/'z_path_profile_source.py',R/'z_path_profile_driver.f90',
                  R/'portable_gap/prefix_operator.f90',R/'portable_gap/zsf_workspace.f90',R/'phonon_weight_cache.f90'))
    rows=json.loads(registration.read_text())['rows']
    if [r['index'] for r in rows]!=[90,100,111,66810] or any(r['band']!=7 for r in rows):
        raise ValueError('Different selected left rows')
    for name in ('partners.bin','rows.in','expanded.bin'):
        shutil.copyfile(Path(pm['cwd'])/name,root/name)
    (root/'left-weights.in').write_text(' '.join(repr(r['weight']) for r in rows)+'\n')
    build(root,m['compiler'],m['kernel_source'],m['gauss_source'])
    done=subprocess.run([str(root/'profile.x')],cwd=root,capture_output=True,text=True)
    (root/'profile.log').write_text(done.stdout+done.stderr);done.check_returncode()
    if done.stdout.count('Z_PATH_PROFILE_BITWISE_PASS; compact slabs only')!=1:raise ValueError('Missing ordered Z completion')
    result=readback(root)
    reference=[line.split() for line in (Path(pm['cwd'])/'rows.txt').read_text().splitlines()]
    expected=[float(f[3]) for f in reference if int(f[0])==1 and int(f[1])==1]
    if len(expected)!=4 or (root/'ordered-z.bin').read_bytes()[:32]!=struct.pack('=4d',*expected):
        raise ValueError('Ordered left Z differs from accepted native row bytes')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed profile manifest')
    names=('partners.bin','rows.in','expanded.bin','left-weights.in','storage.f90','sctk_gauss_legendre.f90',
           'sctk_kernel_weight.f90','initialize.f90','wrapper.f90','cached_prefix.f90','build-command.json',
           'build.log','profile.x','profile.log','ordered-z.bin','profile.txt')
    result.update(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                  all_four_combined_Z_arrays_bitwise_equal=True,accepted_left_Z_bytes_equal=True,
                  outputs={name:identity(root/name) for name in names})
    (root/'z-profile-readback.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


if __name__=='__main__':run(Path.cwd())
