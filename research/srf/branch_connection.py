"""Small-wave and increasing-field controls for the saved finite-wave mode."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace,Transport,KAPPA,adaptive_mode_step


def projected_alignment(vector,reference):
    """Compare gap/tangential components; report the omitted normal fraction."""
    n=len(reference)//2
    if len(reference)!=2*n or len(vector)!=3*n:
        raise ValueError('Expected gap/normal/tangential and gap/tangential frames.')
    projected=np.r_[vector[:n],vector[2*n:]]
    return dict(overlap=float(abs(np.vdot(reference,projected))/(np.linalg.norm(reference)*np.linalg.norm(projected))),
                normal_fraction=float(np.linalg.norm(vector[n:2*n])/np.linalg.norm(vector)))


def main(classify=False,refine=False):
    root=Path(__file__).parent;output=root/('mode_refinement.json' if refine else 'mode_classification.json' if classify else 'branch_connection.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    names=['turning_validation.json','mode_continuation.json','mode_continuation_admission.json']
    if classify:names.append('branch_connection.json')
    if refine:names.append('mode_classification.json')
    inputs={name:json.loads((root/name).read_text()) for name in names}
    pins={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    raw=inputs[names[1]];audit=inputs[names[2]]
    kernel=hashlib.sha256((root/'response.f90').read_bytes()).hexdigest()
    if not audit['pilot_admitted'] or audit['input_sha256']!=pins[names[1]]:
        raise ValueError('Matching admitted finite-wave receipt required.')
    if any(inputs[name]['sources']['response.f90']!=kernel for name in names[:2]):
        raise ValueError('Changed retained kernel.')
    point=next(row for row in inputs[names[0]]['cases'] if row['nmu']==24)['turning_point']
    if (raw['nmu'],raw['nphi'],raw['qs'])!=(24,32,point['qs']):
        raise ValueError('Saved mode and turning profile must share the same discretization and Qs.')
    old=next(row for row in raw['trace'] if row['wave']==.03125);label=old['index']
    values=np.array(old['values_real'])+1j*np.array(old['values_imag']);value=values[label]
    if np.count_nonzero(abs(values-value)<=1e-8*(1+abs(value)))!=1:
        raise ValueError('Saved anchor belongs to an unresolved cluster.')
    anchor=dict(values=np.array([value]),vectors=(np.array(old['vector_real'])+1j*np.array(old['vector_imag']))[:,None],
        dual_vectors=(np.array(old['dual_real'])+1j*np.array(old['dual_imag']))[:,None])
    profiles={point['qs']:{k:np.asarray(v) for k,v in point['profile'].items()}}
    profiles[point['qs']]['field']=point['field']
    if classify:
        saved=inputs['branch_connection.json']
        if 'failure' in saved or saved['sources']['response.f90']!=kernel:
            raise ValueError('Successful matching branch connection required.')
        control=next(p for p in saved['profiles'] if p['qs']==1.5125)
        profiles[control['qs']]={k:np.asarray(v) for k,v in control['profile'].items()}
        profiles[control['qs']]['field']=control['field']
    started=time.monotonic();result=dict(inputs=pins,nmu=24,nphi=32,cells=64,frequencies=64,
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ['branch_connection.py','stability.py','response.f90']},
        evaluations=[],paths=[],profiles=[],scope='Sampled mode connection and local increasing-field direction; not global stability.')
    def save():
        result['wall_seconds']=time.monotonic()-started
        tmp=output.with_suffix('.tmp');tmp.write_text(json.dumps(result,indent=2)+'\n');tmp.replace(output)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-connection-') as tmp:
            library=Path(tmp)/'response.so';libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            model=HalfSpace(Transport(library,24,64,azimuths=32),96 if refine else 64,8,.2,KAPPA,2)
            if refine:
                if inputs['mode_classification.json']['sources']['response.f90']!=kernel:raise ValueError('Changed coarse classification kernel.')
                old=profiles[1.5125];x=8*np.expm1(2*np.linspace(0,1,65))/np.expm1(2)
                seed=np.r_[np.interp(model.x[:-1],x,old['gap']),np.interp(model.x[1:-1],x,old['q'])]
                profiles[1.5125]=model.solve(1.5125,seed);result['cells']=96
                result['refined_profile']={k:np.asarray(v).tolist() for k,v in profiles[1.5125].items() if k in ['gap','q','state','history','field']}
                save()
            cache={(point['qs'],.03125):anchor}
            def evaluate(qs,wave):
                if (qs,wave) in cache:return cache[qs,wave]
                if len(result['evaluations'])>=8:raise RuntimeError('Eight native-spectrum pilot limit reached.')
                if qs not in profiles:
                    near=min(profiles,key=lambda q:abs(q-qs));profiles[qs]=model.solve(qs,profiles[near]['state'])
                profile=profiles[qs];modes=model.eigenmodes(profile,wave,duals=True)
                row=dict(qs=qs,wave=wave,field=float(profile['field']),history=list(profile['history']),
                    basis_condition=modes['basis_condition'],biorthogonality_error=modes['biorthogonality_error'],
                    backward_error=float(max(modes['backward_errors'])),
                    values_real=modes['values'].real.tolist(),values_imag=modes['values'].imag.tolist())
                result['evaluations'].append(row);save()
                if modes['basis_condition']>1e12 or modes['biorthogonality_error']>1e-8:
                    raise RuntimeError('Frame conditioning fails pilot admission.')
                cache[qs,wave]=modes;return modes
            if classify:
                result['scope']='Component/roughness diagnostics and sampled larger-wave checks, not mode exclusion or global stability.'
                cases=[(1.5125,.015625)] if refine else [(1.5125,.015625),(1.5125,.0625),(point['qs'],.25),(point['qs'],.5)]
                for qs,wave in cases:
                    modes=evaluate(qs,wave);v=modes['vectors'];n=model.cells
                    fractions=np.array([np.linalg.norm(v[i*n:(i+1)*n],axis=0) for i in range(3)])
                    roughness=np.array([np.sum(abs(np.diff(v[i*n:(i+1)*n],axis=0))**2,axis=0)/
                        np.maximum(4*fractions[i]**2,np.finfo(float).tiny) for i in range(3)])
                    keep=np.argsort(abs(modes['values']))[:64 if refine else 32]
                    row=result['evaluations'][-1];row.update(component_fractions=fractions.tolist(),
                        component_roughness=roughness.tolist(),retained_indices=keep.tolist(),
                        vectors_real=v[:,keep].real.tolist(),vectors_imag=v[:,keep].imag.tolist(),
                        duals_real=modes['dual_vectors'][:,keep].real.tolist(),
                        duals_imag=modes['dual_vectors'][:,keep].imag.tolist())
                    if refine:
                        coarse=inputs['mode_classification.json']['evaluations'][0]
                        if (inputs['mode_classification.json']['cells'],coarse['qs'],coarse['wave'])!=(64,qs,wave):raise ValueError('Matching 64-cell wave control required.')
                        columns=[0,int(np.argmin(np.asarray(coarse['component_fractions'])[1,coarse['retained_indices']]))]
                        old_vectors=np.array(coarse['vectors_real'])+1j*np.array(coarse['vectors_imag']);row['mesh_projections']=[]
                        for column in columns:
                            u=old_vectors[:,column]
                            prolonged=np.concatenate([np.interp(model.x[:-1],x,np.r_[u[i*64:(i+1)*64],0.]) for i in range(3)])
                            scores=abs(np.einsum('ij,i->j',modes['dual_vectors'].conj(),prolonged));winner=int(np.argmax(scores))
                            row['mesh_projections'].append(dict(coarse_index=coarse['retained_indices'][column],
                                fine_index=winner,scores=scores.tolist(),scope='One-way interpolated basis coefficients, not certified mode identity.'))
                    save();print(json.dumps(dict(qs=qs,wave=wave,min_real=float(min(modes['values'].real)),
                        lowest_component_fractions=fractions[:,0].tolist(),lowest_roughness=roughness[:,0].tolist())),flush=True)
                return
            def path(name,start,index,target,callback):
                step=adaptive_mode_step(start,index,target,callback)
                row=dict(name=name,attempts=step['attempts'],nodes=[dict(parameter=n['frame']['parameter'],
                    index=n['index'],real=float(n['frame']['values'][n['index']].real),
                    imag=float(n['frame']['values'][n['index']].imag),contrast=n['match']['contrast']) for n in step['nodes']])
                result['paths'].append(row);save();print(json.dumps(row),flush=True)
                return step['nodes'][-1]
            fold=point['qs'];stable=1.5125
            small=path('fold_small_wave',dict(anchor,parameter=.03125),0,.0078125,
                lambda wave:dict(evaluate(fold,wave),parameter=wave))
            branch=path('decreasing_qs',dict(anchor,parameter=fold),0,stable,
                lambda qs:dict(evaluate(qs,.03125),parameter=qs))
            small_stable=path('increasing_field_small_wave',dict(branch['frame'],parameter=.03125),branch['index'],.0078125,
                lambda wave:dict(evaluate(stable,wave),parameter=wave))
            for qs,node in [(fold,small),(stable,small_stable)]:
                p=profiles[qs];tangent=model.branch_tangent(p)
                reference=np.r_[tangent['gap'][:-1],tangent['q'][:-1]]
                if qs==stable:
                    zero=evaluate(qs,0);j=int(np.argmin(abs(zero['values'])));reference=zero['vectors'][:,j]
                    result['stable_k0']=dict(real=float(zero['values'][j].real),imag=float(zero['values'][j].imag))
                    if tangent['field_slope']<=0:raise ValueError('Control is not on the local increasing-field branch.')
                row=dict(qs=qs,field=float(p['field']),slope=tangent['field_slope'],
                    interior_tangent_residual=tangent['interior_residual'],
                    profile={k:np.asarray(p[k]).tolist() for k in ['gap','q','state','history']},
                    small_wave_comparison=projected_alignment(node['frame']['vectors'][:,node['index']],reference))
                result['profiles'].append(row);save()
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    refine='--refine' in sys.argv[1:];classify=refine or '--classify' in sys.argv[1:]
    if '--worker' in sys.argv[1:]:main(classify,refine)
    else:
        output='mode_refinement.json' if refine else 'mode_classification.json' if classify else 'branch_connection.json'
        if Path(__file__).with_name(output).exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        command=[sys.executable,str(Path(__file__).resolve()),'--worker']
        if classify:command.append('--refine' if refine else '--classify')
        raise SystemExit(run_with_deadline(command,1800))
