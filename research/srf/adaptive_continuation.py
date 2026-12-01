"""Local Qs zero bracket with cached, step-halving-checked spectral labels."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace,Transport,KAPPA,adaptive_mode_step


def main():
    root=Path(__file__).parent;output=root/'adaptive_continuation.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    files=['mode_continuation.json','mode_continuation_admission.json','turning_validation.json','quadrature_validation.json']
    inputs={name:json.loads((root/name).read_text()) for name in files}
    pins={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in files}
    raw=inputs[files[0]];admission=inputs[files[1]]
    if not admission['pilot_admitted'] or admission['input_sha256']!=pins[files[0]]:
        raise ValueError('A qualified matching saved anchor is required.')
    kernel=hashlib.sha256((root/'response.f90').read_bytes()).hexdigest()
    if any(inputs[name]['sources']['response.f90']!=kernel for name in [files[0],files[2],files[3]]):
        raise ValueError('Changed retained kernel.')
    point=next(x for x in inputs[files[2]]['cases'] if x['nmu']==24)['turning_point']
    old=next(x for x in raw['trace'] if x['wave']==.0625);label=old['index']
    values=np.array(old['values_real'])+1j*np.array(old['values_imag']);value=values[label]
    if np.count_nonzero(abs(values-value)<=1e-8*(1+abs(value)))!=1:
        raise ValueError('Saved anchor belongs to an unresolved cluster.')
    # Only the selected old vector/dual are needed. Its full eigenvalue cluster
    # has just been checked; all newly evaluated frames retain the full basis.
    start=dict(parameter=point['qs'],values=np.array([value]),
        vectors=(np.array(old['vector_real'])+1j*np.array(old['vector_imag']))[:,None],
        dual_vectors=(np.array(old['dual_real'])+1j*np.array(old['dual_imag']))[:,None])
    endpoint=next(x for x in inputs[files[3]]['bare_nb'] if x['nmu']==24)
    started=time.monotonic();result=dict(inputs=pins,wave=.0625,nmu=24,nphi=32,
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['adaptive_continuation.py','stability.py','response.f90']},
        k0_qs=point['qs'],k0_field=point['field'],evaluations=[],segments=[])
    anchor_profile={k:np.array(v) for k,v in point['profile'].items()}
    anchor_profile['field']=point['field']
    profiles={point['qs']:anchor_profile}
    cache={point['qs']:start}
    def save():
        result['wall_seconds']=time.monotonic()-started
        tmp=output.with_suffix('.tmp');tmp.write_text(json.dumps(result,indent=2)+'\n');tmp.replace(output)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-adaptive-') as tmp:
            library=Path(tmp)/'response.so';libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            model=HalfSpace(Transport(library,24,64,azimuths=32),64,8,.2,KAPPA,2)
            def evaluate(qs):
                if qs in cache:return cache[qs]
                if len(result['evaluations'])>=10:raise RuntimeError('Ten native-evaluation pilot limit reached.')
                if qs==endpoint['qs']:profile={k:np.array(v) for k,v in endpoint['profile'].items()}
                else:
                    nearest=min(profiles,key=lambda q:abs(q-qs))
                    profile=model.solve(qs,profiles[nearest]['state'])
                modes=model.eigenmodes(profile,.0625,duals=True);modes['parameter']=qs
                row=dict(qs=qs,field=float(profile['field']),history=profile['history'].tolist() if isinstance(profile['history'],np.ndarray) else profile['history'],
                    basis_condition=modes['basis_condition'],biorthogonality_error=modes['biorthogonality_error'],
                    backward_error=float(modes['backward_errors'].max()),
                    values_real=modes['values'].real.tolist(),values_imag=modes['values'].imag.tolist(),
                    profile={k:np.asarray(profile[k]).tolist() for k in ['gap','q','state']})
                result['evaluations'].append(row);save()
                if modes['basis_condition']>1e12 or modes['biorthogonality_error']>1e-8:
                    raise RuntimeError('Frame conditioning fails pilot admission.')
                cache[qs]=modes;profiles[qs]=profile;return modes
            lower=dict(frame=start,index=0);target=endpoint['qs']
            for iteration in range(4):
                step=adaptive_mode_step(lower['frame'],lower['index'],target,evaluate)
                result['segments'].append(dict(iteration=iteration,attempts=step['attempts'],nodes=[
                    dict(qs=n['frame']['parameter'],index=n['index'],value_real=float(n['frame']['values'][n['index']].real),
                         value_imag=float(n['frame']['values'][n['index']].imag),contrast=n['match']['contrast']) for n in step['nodes']]))
                nodes=[lower,*step['nodes']];brackets=[]
                zeros=[node for node in nodes if node['frame']['values'][node['index']]==0]
                if zeros:
                    qs=zeros[0]['frame']['parameter']
                    result['local_zero_qs']=[qs,qs]
                    result['local_zero_fields']=[float(profiles[qs]['field'])]*2
                    result['exact_sampled_zero']=True
                    save();break
                for a,b in zip(nodes,nodes[1:]):
                    va=a['frame']['values'][a['index']];vb=b['frame']['values'][b['index']]
                    if max(abs(va.imag),abs(vb.imag))>1e-8:raise RuntimeError('Tracked branch is not real at pilot resolution.')
                    if va.real>0 and vb.real<0:brackets.append((a,b))
                if not brackets:raise RuntimeError('No positive-to-negative local zero bracket found.')
                lower,upper=brackets[0];target=upper['frame']['parameter']
                result['local_zero_qs']=[lower['frame']['parameter'],target]
                result['local_zero_fields']=[float(profiles[q]['field']) for q in result['local_zero_qs']]
                save();print(json.dumps({k:result[k] for k in ['local_zero_qs','local_zero_fields']}),flush=True)
            result['scope']='Local zero on the post-k=0-fold continuation; not a physically accessible earlier threshold or global minimum.'
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    if sys.argv[1:]==['--worker']:main()
    else:
        if Path(__file__).with_name('adaptive_continuation.json').exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        raise SystemExit(run_with_deadline([sys.executable,str(Path(__file__).resolve()),'--worker'],1800))
