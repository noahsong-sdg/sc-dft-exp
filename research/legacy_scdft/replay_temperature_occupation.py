"""Independently replay enriched Q/U on the measured nonlinear occupation."""
import array
import hashlib
import json
import math
from pathlib import Path
import resource
import sys
import time

from compare_legacy_gap import native_arrays
from inverse_material_run import check_pins,identity
from temperature_candidate_readback import occupation,vector
from temperature_residual_readback import checkpoint
from temperature_z_run import expected_beta


def block_hash(path,offset,count):
    h=hashlib.sha256()
    with Path(path).open('rb') as source:
        source.seek(offset)
        while count:
            data=source.read(min(count,1024**2))
            if not data:raise ValueError('Truncated replay basis')
            h.update(data);count-=len(data)
    return h.hexdigest()


def replay(root):
    began=time.perf_counter();root=Path(root).resolve()
    prep=json.loads((root/'occupation-preparation.json').read_text());old=Path(prep['old_basis_root'])
    for name,item in prep['outputs'].items():
        if identity(root/name)!=item:raise ValueError('Changed prepared basis')
    n,rank=map(int,(root/'basis.meta').read_text().splitlines()[1].split());oldrank=rank-1
    if oldrank!=prep['old_rank'] or rank!=prep['new_rank'] or prep['temperature_kelvin']!=2:
        raise ValueError('Different replay rank/temperature')
    block=8*n*oldrank
    q_equal=block_hash(old/'basis.bin',0,block)==block_hash(root/'basis.bin',0,block)
    u_equal=block_hash(old/'basis.bin',block,block)==block_hash(root/'basis.bin',block+8*n,block)
    if not q_equal or not u_equal:raise ValueError('Changed original Q/U columns')
    am=json.loads(Path(prep['action_manifest']).read_text());cm=json.loads(Path(prep['candidate_manifest']).read_text())
    zm=json.loads(Path(am['oracle_manifest']).read_text());zroot=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    counts,state=native_arrays(prep['geometry_root']);maximum=counts[2]
    if n!=2*maximum:raise ValueError('Different replay geometry')
    data=vector(Path(cm['cwd'])/'temperature-candidate.bin',2*oldrank+2*n)
    gap=data[2*oldrank:2*oldrank+n]
    phi=array.array('d',(occupation(x,d,expected_beta(2)) for x,d in zip(state['xi'],gap)))
    source=checkpoint(Path(am['cwd'])/'full/checkpoint-066867',am['context_sha256'],counts,counts[0])
    z=vector(zroot/'full-z.bin',n)
    if any(1+b<=0 for b in z):raise ValueError('Invalid replay Z')
    image=array.array('d',(-a/(1+b) for a,b in zip(source,z)))
    projection=array.array('d',[0.])*n;reconstructed=array.array('d',[0.])*n;coeff=[]
    with (root/'basis.bin').open('rb') as incoming:
        for j in range(rank):
            q=array.array('d');q.fromfile(incoming,n)
            c=math.fsum(a*b for a,b in zip(q,phi));coeff.append(c)
            for i,a in enumerate(q):projection[i]+=a*c
        for c in coeff:
            u=array.array('d');u.fromfile(incoming,n)
            for i,a in enumerate(u):reconstructed[i]+=a*c
    phi_error=max(abs(a-b) for a,b in zip(phi,projection))
    image_error=max(abs(a-b) for a,b in zip(image,reconstructed))
    if not math.isfinite(phi_error+image_error) or max(phi_error,image_error)>2e-13:
        raise ValueError('Enriched pointwise occupation/action replay failed')
    check_pins({'files':prep['files']})
    for name,item in prep['outputs'].items():
        if identity(root/name)!=item:raise ValueError('Prepared basis changed during replay')
    return dict(temperature_kelvin=2,old_rank=oldrank,new_rank=rank,old_Q_bytes_preserved=q_equal,
        old_U_bytes_preserved=u_equal,occupation_reconstruction_max_error=phi_error,
        measured_image_reconstruction_max_error=image_error,comparison_limit=2e-13,
        new_nonlinear_candidate_solved=False,full_native_residual_verified=False,physical_response_verified=False,
        preparation_sha256=identity(root/'occupation-preparation.json')['sha256'],source=identity(Path(__file__).resolve()),
        wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        interpretation='Reproduces one measured nonlinear input/action; not a new equilibrium or operator norm certificate')


if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('usage: replay_temperature_occupation.py PREPARATION_ROOT')
    print(json.dumps(replay(sys.argv[1]),indent=2,allow_nan=False))
