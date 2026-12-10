"""Saved-data diagnosis of rejected candidate002; no native action or certificate."""
import array
import json
import math
from pathlib import Path
import resource
import time

from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from fetch_public_response_inputs import digest
from temperature_candidate_readback import occupation, vector
from temperature_z_run import expected_beta
from temperature_residual_readback import checkpoint


def diagnose():
    began=time.perf_counter();r=Path(__file__).resolve().parent
    cm,cr,closure=accepted(r/'temperature_candidate002_manifest.json',r/'temperature_candidate002_result.json',
                           'candidate','temperature-candidate-readback.json')
    mm,mr,modepins=accepted(cm['mode_manifest'],cm['mode_result'],'mode','temperature-mode-readback.json')
    if (cr['temperature_kelvin']!=2 or not cr['reduced_candidate_verified']
            or not mr['all_images_once_normalized_bitwise'] or cm['context_sha256']!=mm['context_sha256']
            or any(closure.get(k)!=v for k,v in modepins.items())):
        raise ValueError('Different accepted nonlinear operator')
    candidate=Path(cm['cwd']);basis=Path(mm['cwd'])
    im=json.loads(Path(mm['image_manifest']).read_text());pm=json.loads(Path(im['pilot_manifest']).read_text())
    geometry=Path(pm['geometry_root']);counts,state=native_arrays(geometry)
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
    stopped=json.loads((r/'temperature_residual_witness001_result.json').read_text())
    full=r/'raw/temperature-residual-2k-full-001'
    qm,qr,qclosure=accepted(r/'temperature_residual_qualification002_manifest.json',
                            r/'temperature_residual_qualification002_result.json',
                            'residual','temperature-residual-readback.json')
    if qm['candidate_manifest']!=str(r/'temperature_candidate002_manifest.json'):
        raise ValueError('Interrupted prefix belongs to a different candidate')
    context=qm['context_sha256'];pilot=Path(qm['cwd'])
    paths=[full/f'full/checkpoint-{done:06d}'/name for done in (8192,16384)
           for name in ('linear-image-checkpoint.meta','linear-image-checkpoint.bin')]
    pins={item['path']:item for item in stopped['stopped_full_run']['artifacts']}
    for path in paths:
        pin=pins[str(path)]
        if path.stat().st_size!=pin['bytes'] or digest(path)!=pin['sha256']:
            raise ValueError('Changed interrupted prefix')
    early=checkpoint(full/'full/checkpoint-008192',context,counts,8192)
    later=checkpoint(full/'full/checkpoint-016384',context,counts,16384)
    # Compare bytes, not approximate values, for already completed LEFT rows.
    if early[:8192].tobytes()!=later[:8192].tobytes():
        raise ValueError('Interrupted prefix changed completed rows')
    pilot_left=(pilot/'direct/checkpoint-000128/linear-image-checkpoint.bin').read_bytes()[:128*8]
    if later[:128].tobytes()!=pilot_left:
        raise ValueError('Interrupted prefix differs from accepted pilot LEFT rows')
    return dict(temperature_kelvin=2,beta=beta,context_sha256=cm['context_sha256'],rank=rank,
                candidate_closure_pins=len(closure),occupation_norm2=norm,discarded_occupation_norm2=defect,
                discarded_relative_norm2=defect/norm,coefficient_residual=coefficient_error,
                linear_times_phi_vs_nonlinear_chi_error=error,
                inherited_all_images_once_normalized_bitwise=mr['all_images_once_normalized_bitwise'],
                wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                guarded_native_seconds=0,physical_response_verified=False,
                interrupted_prefix=dict(completed_left_rows=16384,first128_equal_accepted_pilot_bitwise=True,
                    first8192_preserved_bitwise=True,seed_artifacts_unchanged=True,
                    terminal_guard_pass=False,complete_right_sums=False,admitted_for_resume=False),
                interpretation='Unweighted Euclidean projection defect; not an operator-action or response error bound',
                source_sha256=digest(Path(__file__)),
                parents={str(r/name):digest(r/name) for name in
                         ('temperature_candidate002_manifest.json','temperature_candidate002_result.json',
                          'temperature_mode001_manifest.json','temperature_mode001_result.json',
                          'temperature_residual_qualification002_manifest.json',
                          'temperature_residual_qualification002_result.json',
                          'temperature_residual_witness001_result.json')})


if __name__=='__main__':print(json.dumps(diagnose(),indent=2,allow_nan=False))
