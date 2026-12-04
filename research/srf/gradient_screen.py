"""Pre-screen a quadratic homogeneous response expansion, not a film solver.

Coefficients come only from small signed wave vectors. Saved coating modes
select characteristic wavelengths and background samples, not fit targets.
Failure rejects this expansion; passing does not construct a conserving action.
"""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import time
import numpy as np
from fourier_born_reference import response
from stability import bulk_gap,matsubara_rule


def expansion(call,direction,step):
    direction=np.asarray(direction,dtype=float)
    if direction.shape!=(2,) or not np.isfinite(direction).all() or not np.isfinite(step) or step<=0:
        raise ValueError('Finite two-dimensional wave direction and positive step required')
    zero=call(np.zeros(2));plus=call(step*direction);minus=call(-step*direction)
    return dict(zero=zero,odd=(plus-minus)/(2*step),even=(plus+minus-2*zero)/(2*step**2))


def predict(coefficients,scale=1.):
    return coefficients['zero']+scale*coefficients['odd']+scale**2*coefficients['even']


def mode_summary(case,mode):
    n=len(case['widths'][0]);h=np.asarray(case['widths'][0]);v=np.asarray(mode['mode'])
    if len(v)!=3*n-1 or mode['layer']!=0:
        raise ValueError('Coating mode on its saved cell/link grid required')
    distance=(h[:-1]+h[1:])/2
    components=[v[:n],v[2*n-1:]]
    rms=[float(np.sqrt(np.sum(np.diff(u)**2/distance)/np.dot(h,u*u))) for u in components]
    mass=h*components[0]**2;cumulative=np.cumsum(mass)/sum(mass)
    cells=sorted(set(int(np.searchsorted(cumulative,f)) for f in (.25,.75)))
    return dict(parallel_wave=mode['wave'],gap_normal_rms=rms[0],qy_normal_rms=rms[1],
                normal_rms=max(rms),sample_cells=cells,
                sampling='25/75 percentiles of saved gap-mode squared cell integral; RMS is a characteristic scale, not a spectral bound')


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():raise FileExistsError(args.output)
    root=Path(__file__).parent;started=time.monotonic();ratio=1.85/18;gamma=6.190642638333088
    rules=matsubara_rule(8);factor=2*ratio*np.exp(.5772156649015329);omega=factor*(rules[0]+.5);weights=factor*rules[1]
    material=json.loads((root/'born_coating_depth64_corrected.json').read_text())['settings']['parent_settings']['material'];xi=material['xi0_model_nm']/material['xi_nb_nm']
    references=['first_loss_stack5448.json','first_loss_stack5451.json','contrast_d300.json','nonlinear_ranking300_5448.json']
    files=['gradient_screen.py','fourier_born_reference.py','stability.py','born_coating_depth64_corrected.json',*references]
    out=dict(scope=__doc__,gamma=gamma,ratio=ratio,polar=64,azimuths=32,
             frequency_nodes=rules[0].tolist(),frequency_weights=rules[1].tolist(),
             protocol_python=Path(__file__).read_text(),source_sha256={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files},references=[],probes=[],status='running')
    def save():
        out.update(wall_seconds=time.monotonic()-started,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        args.output.write_text(json.dumps(out,indent=2)+'\n')
    try:
        for name in references:
            data=json.loads((root/name).read_text());case=data['cases'][0] if 'cases' in data else data
            if not case['background_qualified'] or case['history'][-1]>=2e-8:raise ValueError('Qualified saved background required')
            out['references'].append(dict(artifact=name,field_mt=1000*case['field_tesla'],history=case['history'],modes=[{k:m[k] for k in ['layer','wave','lowest_real']} for m in case['modes']]))
            modes=[m for m in case['modes'] if m['layer']==0]
            if not modes:continue  # Recorded missing coverage; no invented coating reference.
            mode=min(modes,key=lambda m:m['lowest_real']);summary=mode_summary(case,mode)
            out['references'][-1]['coating_mode_summary']=summary
            for cell in summary['sample_cells']:
                gap=case['gap'][cell];q=case['potential'][cell]*xi
                cache={}
                def call(wave):
                    key=tuple(wave)
                    if key not in cache:
                        cache[key]=response(gap,q,gamma,omega,weights,bulk_gap(ratio),*wave,64,32)
                    return cache[key]
                for direction in [(0.,summary['parallel_wave']),(summary['normal_rms'],summary['parallel_wave']),(summary['normal_rms'],0.)]:
                    coarse=expansion(call,direction,1/64);fine=expansion(call,direction,1/128)
                    exact=call(direction);estimated=predict(fine);local=fine['zero'];correction=exact-local
                    # The three work-conjugate material rows; phase is retained separately.
                    row_scale=np.array([1.,-np.pi/(2*np.sqrt(6)),-np.pi/(2*np.sqrt(6))])[:,None]
                    energy=lambda r:row_scale*r[[0,2,3]]
                    norm=lambda r:float(np.linalg.norm(energy(r),ord=2))
                    denominator=norm(correction)
                    if denominator==0:raise RuntimeError('Zero dispersion cannot screen a gradient approximation')
                    out['probes'].append(dict(artifact=name,cell=cell,gap=gap,q=q,direction=list(direction),
                        coefficients={k:v.tolist() for k,v in fine.items()},exact=exact.tolist(),prediction=estimated.tolist(),
                        error_over_exact=norm(estimated-exact)/norm(exact),error_over_dispersion=norm(estimated-exact)/denominator,
                        step_change_over_dispersion=norm(predict(coarse)-estimated)/denominator,
                        exact_dispersion=energy(correction).tolist(),predicted_dispersion=energy(estimated-local).tolist(),
                        phase_error=float(np.max(abs(estimated[1]-exact[1])))))
                    save();print('PROBE',name,cell,direction,out['probes'][-1]['error_over_dispersion'],flush=True)
        out['status']='complete'
    except Exception as error:
        out.update(status='unresolved',failure=repr(error));save();raise
    save()


if __name__=='__main__':main()
