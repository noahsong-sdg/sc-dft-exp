"""Saved-array rank55 occupation defect; no new native action or certificate."""
import array
import json
import math
from pathlib import Path
import resource
import time

from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from inverse_material_run import check_pins,identity
from temperature_candidate_readback import occupation,vector
from temperature_occupation_parent_v4 import preparation
from temperature_z_run import expected_beta


def diagnose():
    began=time.perf_counter();r=Path(__file__).resolve().parent
    mp=r/'temperature_occupation_candidate004_manifest.json'
    rp=r/'temperature_occupation_candidate004_result.json'
    cm,cr,closure=accepted(mp,rp,'candidate','temperature-candidate-readback.json')
    prep,replayed,parentpins=preparation(cm['preparation_manifest'],cm['preparation_result'])
    if (cr['temperature_kelvin']!=2 or cr['reduced_candidate_verified'] is not True
            or cr['dimensions'][4]!=55 or prep['context_sha256']!=cm['context_sha256']
            or any(closure.get(k)!=v for k,v in parentpins.items())):
        raise ValueError('Different rank55 occupation lineage')
    candidate=Path(cm['cwd'])
    basis=Path(json.loads(Path(cm['preparation_manifest']).read_text())['output_root'])
    geometry=Path(prep['geometry_root']);counts,state=native_arrays(geometry)
    n=2*counts[2];rank=cr['dimensions'][4];beta=expected_beta(2)
    values=vector(candidate/'temperature-candidate.bin',2*rank+2*n)
    c=values[:rank];gap=values[2*rank:2*rank+n]
    phi=array.array('d',(occupation(x,d,beta) for x,d in zip(state['xi'],gap)))
    projected=array.array('d',[0.])*n;coefficient_error=0.
    with (basis/'basis.bin').open('rb') as incoming:
        for j in range(rank):
            q=array.array('d');q.fromfile(incoming,n)
            coefficient_error=max(coefficient_error,abs(math.fsum(a*b for a,b in zip(q,phi))-c[j]))
            for i,a in enumerate(q):projected[i]+=a*c[j]
    if coefficient_error>1e-13:raise ValueError('Changed nonlinear coefficient equation')
    norm=math.sqrt(math.fsum(a*a for a in phi))
    defect=math.sqrt(math.fsum((a-b)**2 for a,b in zip(phi,projected)))
    # Independently relate linear-response occupations to the nonlinear native
    # weights. The x=0 limit must be beta/2, matching linear_weights in Fortran.
    error=0.
    for x,d,w,p in zip(state['xi'],gap,state['dk'],phi):
        linear=w/2*(beta/2 if x==0 else math.tanh(beta*abs(x)/2)/abs(x))
        energy=math.hypot(x,d)
        direct=0. if energy==0 else w/2*(d/energy)*math.tanh(beta*energy/2)
        error=max(error,abs(linear*p-direct))
    if error>5e-15:raise ValueError('Occupation normalization identity failed')
    check_pins({'files':list(closure.values())})
    return dict(temperature_kelvin=2,beta=beta,context_sha256=cm['context_sha256'],rank=rank,
        candidate_closure_pins=len(closure),occupation_norm2=norm,discarded_occupation_norm2=defect,
        discarded_relative_norm2=defect/norm,coefficient_residual=coefficient_error,
        linear_times_phi_vs_nonlinear_chi_error=error,preparation_replayed=True,
        wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        guarded_native_seconds=0,full_native_action_computed=False,full_native_residual_verified=False,
        physical_response_verified=False,
        interpretation='Unweighted Euclidean occupation projection defect; not an action or response error bound',
        source=identity(Path(__file__).resolve()),files=list(closure.values()))


if __name__=='__main__':print(json.dumps(diagnose(),indent=2,allow_nan=False))
