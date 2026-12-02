"""Reproduce the conditional old-candidate cell/link film qualification.

Run with one BLAS thread. The saved Nb state supplies fixed inner q/field;
no accepted Nb threshold, coupled k=0 result or stack enhancement is implied.
"""
import hashlib
import json
from pathlib import Path
import resource
import time
import numpy as np
from born_cell import evaluate
from cell_film import background, forced_response
from stability import KAPPA, bulk_gap, difference, matsubara_rule


def main():
    root=Path(__file__).parent;started=time.monotonic()
    path=root/'born_coating_depth64_corrected.json';saved=json.loads(path.read_text())
    candidate=saved['candidate'];material=saved['settings']['parent_settings']['material']
    old=saved['background']['profile'];xi=material['xi0_model_nm']/material['xi_nb_nm']
    length=candidate['thickness_xi_nb']/xi
    def mesh(cells):
        u=np.linspace(0,1,cells+1)
        left=np.expm1(4*2*np.minimum(u,1-u))/(2*np.expm1(4))
        return length*np.where(u<=.5,left,1-left)
    sx=8*np.expm1(2*np.linspace(0,1,65))/np.expm1(2)
    inner_q=xi*candidate['nb_reference_q']
    inner_field=xi**2*np.dot(difference(sx)[0][0],old['substrate']['q'])
    kappa=KAPPA*(material['lambda_clean_nm']/material['lambda_nb_nm'])/xi
    coefficient=np.sqrt(6)/(np.pi*kappa*kappa)
    ratio=1.85/18;rule=matsubara_rule(8);bulk=bulk_gap(ratio)
    result=dict(question='Does the cell-integrated coating response satisfy every phase cell at the withdrawn old candidate?',
        scope='Fixed saved Nb-side state; no Bsh, optimized thickness or enhancement.',
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_cell.py','cell_film.py','cell_film_pilot.py',path.name]},
        settings=dict(temperature_kelvin=1.85,ratio=ratio,gamma=material['gamma'],
            thickness_nm=candidate['thickness_nm'],length_xi_coat=length,
            inner_q=inner_q,inner_field=inner_field,kappa=kappa,coefficient=coefficient,
            wave=candidate['wave_xi_coat'],angles=8,azimuths=16,
            frequency_nodes=rule[0].tolist(),frequency_weights=rule[1].tolist(),
            workers=1,blas_threads=1),cases=[])
    def save():
        result['wall_seconds']=time.monotonic()-started
        usage=resource.getrusage(resource.RUSAGE_SELF)
        result['peak_rss_platform_units']=usage.ru_maxrss
        result['rss_units']='bytes on macOS; KiB on Linux'
        (root/'cell_film_pilot.json').write_text(json.dumps(result,indent=2)+'\n')
    for cells in [12,20]:
        edges=mesh(cells);h=np.diff(edges);centers=(edges[:-1]+edges[1:])/2
        seed=np.r_[np.interp(centers,mesh(64),old['film']['gap']),
            np.interp(centers,mesh(64),old['film']['q'])]
        case=dict(cells=cells,evaluations=[]);result['cases'].append(case)
        def transport(gap,q,wave):
            tick=time.monotonic()
            value=evaluate(gap,q,h,ratio,material['gamma'],rule,bulk,wave,8,16)
            case['evaluations'].append(dict(wave=wave,wall_seconds=time.monotonic()-tick,
                gap_residual=float(max(abs(value['gap']))),born_residual=value['born_residual']))
            print(cells,case['evaluations'][-1],flush=True);save();return value
        try:
            profile=background(transport,h,coefficient,inner_q,inner_field,seed)
            response=transport(profile['gap'],profile['q'],candidate['wave_xi_coat'])
            forced=forced_response(response,h,profile['gap'],candidate['wave_xi_coat'],coefficient)
            case.update(history=profile['history'],outer_field=profile['outer_field'],
                external_field_tesla=abs(profile['outer_field']/xi**2)*np.pi*KAPPA/np.sqrt(6)*.2,
                gap=profile['gap'].tolist(),q=profile['q'].tolist(),edges=edges.tolist(),
                response={key:value.tolist() if isinstance(value,np.ndarray) else value for key,value in forced.items()})
        except (RuntimeError,np.linalg.LinAlgError) as exc:
            case['failure']=str(exc);save();raise
        save();print('complete',cells,{key:value for key,value in case['response'].items() if key not in ['mode','phase']},flush=True)
    save()


if __name__=='__main__':main()
