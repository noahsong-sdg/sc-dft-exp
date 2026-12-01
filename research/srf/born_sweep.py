"""Sampled first-zero sweep: dirty Born film, ideal insulator, clean Nb.

This coarse science pilot retains frozen stability limitations. A sampled
pencil zero is not a certified global thermodynamic instability.
"""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import Transport,Stack,HalfSpace,KAPPA,PI,constrained_eigenmodes,matsubara_rule


def metrics(model,profile,channel=None):
    result={}
    if channel is None or channel[0]=='zero':
        if isinstance(model,Stack):
            state=np.r_[profile['state'][:model.ng],profile['qs'],profile['state'][model.ng:]]
            jac=model.assemble(state,profile['qs'],True)[1];free=np.delete(np.arange(len(state)),model.ng)
            tangent=np.linalg.solve(jac[:-1,free],-jac[:-1,model.ng])
            slope=-PI*KAPPA/math.sqrt(6)*(jac[-1,model.ng]+np.einsum('i,i->',jac[-1,free],tangent))
        else:slope=model.branch_tangent(profile)['field_slope']
        result['zero:0']=dict(value=float(slope))
    targets=([('film',w) for w in [.05,.1,.2,.4,.8]]+[('substrate',w) for w in [.0625,.25,1.]]) if isinstance(model,Stack) else [('bulk',w) for w in ([.05,.1,.2,.4,.8] if model.kappa>2 else [.0625,.25,1.])]
    for block,wave in targets:
        if channel is not None and channel!=(block,wave):continue
        if block=='film':
            part=model.film;s=part.size;matrix=part.stability(profile['film'],wave)
            mass=np.diag(np.r_[np.ones(s),np.full(2*s,12/(PI*part.kappa)**2)])
            rows=[s,2*s-1,2*s,3*s-1];mass[rows]=0
            modes=constrained_eigenmodes(matrix,mass,rows)
        else:
            part=model.substrate if block=='substrate' else model
            modes=part.eigenmodes(profile['substrate'] if block=='substrate' else profile,wave)
        values=modes['values'];real=values[abs(values.imag)<1e-8]
        if not len(real):raise RuntimeError('No real mode for sampled zero search.')
        result[f'{block}:{wave}']=dict(value=float(min(real.real)),
            closest=float(min(abs(values))),smallest_singular=modes['smallest_singular'],
            backward_error=float(max(modes['backward_errors'])),complex_count=int(sum(abs(values.imag)>=1e-8)))
    return result


def threshold(model,record,save,step,maximum):
    def packed(profile):
        if isinstance(model,Stack):
            return dict(state=profile['state'].tolist(),film={k:np.asarray(v).tolist() for k,v in profile['film'].items()},
                substrate={k:np.asarray(v).tolist() for k,v in profile['substrate'].items()})
        return {k:np.asarray(profile[k]).tolist() for k in ['state','gap','q']}
    lower=model.solve(0.);lower_metrics=metrics(model,lower)
    if any(v['value']<=0 for v in lower_metrics.values()):raise RuntimeError('Zero-field sampled reference is not positive.')
    record['trace']=[];original_step=step
    while lower['qs']<maximum:
        target=min(lower['qs']+step,maximum)
        try:upper=model.solve(target,lower['state'])
        except RuntimeError:
            step/=2
            if step<original_step/16:raise
            continue
        upper_metrics=metrics(model,upper)
        record['trace'].append(dict(qs=target,field=float(upper['field']),history=upper['history'],metrics=upper_metrics))
        save()
        crossed=[key for key in upper_metrics if upper_metrics[key]['value']<=0<lower_metrics[key]['value']]
        if crossed:
            record['roots']=[]
            for key in crossed:
                block,w=key.split(':');channel=(block,float(w));low=lower;high=upper
                for _ in range(8):
                    mid=model.solve((low['qs']+high['qs'])/2,low['state']);value=metrics(model,mid,channel)[key]
                    if value['value']>0:low=mid
                    else:high=mid
                check=metrics(model,high,channel)[key]
                if block!='zero' and check['closest']>.002:
                    record['rejected_root']=dict(channel=key,qs=[low['qs'],high['qs']],metric=check,profile=packed(high));save()
                    raise RuntimeError('A sign change did not resolve to a near-zero eigenvalue.')
                record['roots'].append(dict(channel=key,qs=[low['qs'],high['qs']],
                    fields=[float(low['field']),float(high['field'])],metric=check,profile=packed(high)))
                save()
            record['candidate']=min(record['roots'],key=lambda row:row['qs'][1])
            record['scope']='First observed root among sampled waves on increasing-Qs path; no no-missed-roots or mesh bound.'
            return
        lower=upper;lower_metrics=upper_metrics;step=min(step*1.3,2*original_step)
    raise RuntimeError('No sampled crossing before the stated Qs limit.')


def retry_jobs(prior,settings):
    if prior['settings']!=settings:raise ValueError('Prior sweep settings differ; matched retry required.')
    return [(r['kind'],r['thickness'],r['ell_over_xi']) for r in prior['cases'] if 'failure' in r]


def fixed_pilot(arguments):
    """Fixed calibrated states; sample modes only at the final current."""
    import argparse
    parser=argparse.ArgumentParser(description=fixed_pilot.__doc__)
    parser.add_argument('--qs',type=float,nargs='+',default=[4.,6.,8.])
    parser.add_argument('--thickness',type=float,default=4.)
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args(arguments)
    if not math.isfinite(args.thickness) or args.thickness<=0:parser.error('Positive finite thickness required.')
    root=Path(__file__).parent;calibration=root/'born_material_calibration_si.json'
    if args.output.exists():raise SystemExit('Existing receipt retained.')
    material=json.loads(calibration.read_text())['screening_only_calibrations'][-1]
    started=time.monotonic();result=dict(settings=dict(material=material,thickness_xi_nb=args.thickness,
        film_cells=32,substrate_cells=64,angles=8,azimuths=16,substrate_angles=16,
        substrate_frequencies=64,exact_prefix=8,tail_order=6,tail_cutoff=8192),cases=[],
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_sweep.py','response.f90','stability.py','born_material_calibration_si.json']},
        scope='Fixed-state calibrated weak-coupling model pilot; sampled modes are not a global Bsh bound.')
    def save():
        result['wall_seconds']=time.monotonic()-started;args.output.write_text(json.dumps(result,indent=2)+'\n')
    with tempfile.TemporaryDirectory(prefix='srf-born-pilot-') as tmp:
        library=Path(tmp)/'response.so';libs=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
            str(root/'response.f90'),'-o',str(library),*libs],check=True)
        clean=Transport(library,16,64,azimuths=16)
        dirty=Transport(library,8,8,azimuths=16,gamma=material['gamma'],frequency_rule=matsubara_rule(8))
        model=Stack(clean,args.thickness,32,64,lambda_ratio=material['lambda_clean_nm']/material['lambda_nb_nm'],
            film_grading=4,substrate_grading=2,film_transport=dirty)
        # London screening is only an initial guess; reconverge the full Born/nonlocal equations.
        screening=material['lambda_target_nm']/material['xi_nb_nm'];x=model.film.x*model.xi_ratio
        shape=np.cosh((args.thickness-x)/screening)+screening/KAPPA*np.sinh((args.thickness-x)/screening)
        potential=args.qs[0]*np.r_[shape,np.exp(-model.substrate.x[1:]/KAPPA)]/shape[0]
        seed=np.r_[np.full(33,model.film.bulk),np.full(64,model.substrate.bulk),potential[1:model.np]]
        for qs in args.qs:
            row=dict(qs=qs);result['cases'].append(row);save()
            try:
                profile=model.solve(qs,seed);seed=profile['state']
                row.update(field=float(profile['field']),history=profile['history'],
                    profile={k:np.asarray(profile[k]).tolist() for k in ['state']});save()
                if qs==args.qs[-1]:row['metrics']=metrics(model,profile)
            except (RuntimeError,np.linalg.LinAlgError) as error:row['failure']=str(error)
            save();print(json.dumps({k:v for k,v in row.items() if k!='profile'}),flush=True)


def main(retry=False):
    root=Path(__file__).parent;output=root/('born_sweep_retry.json' if retry else 'born_sweep.json')
    prior=json.loads((root/'born_sweep.json').read_text()) if retry else None
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic();result=dict(sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['born_sweep.py','response.f90','stability.py','usadel_reference.py']},
        settings=dict(angles=6,azimuths=12,frequencies=16,film_cells=8,substrate_cells=16,
            thickness_xi_nb=[3.,10.,20.],ell_over_clean_xi_film=[1.,.1,.03],temperature_over_tc_nb=.2,
            bare_lambda_ratio=3.75,critical_field_ratio=2.7,tc_ratio=18/9.25),cases=[],
        scope='Coarse Born-model candidate map; frozen stability/convergence/material gates remain open.')
    if retry:
        result['prior_receipt']=dict(path='born_sweep.json',sha256=hashlib.sha256((root/'born_sweep.json').read_bytes()).hexdigest())
    def save():
        result['wall_seconds']=time.monotonic()-started
        tmp=output.with_suffix('.tmp');tmp.write_text(json.dumps(result,indent=2)+'\n');tmp.replace(output)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-born-sweep-') as tmp:
            library=Path(tmp)/'response.so';libs=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libs],check=True,timeout=30)
            clean=Transport(library,6,16,azimuths=12)
            jobs=[('nb',None,None)]+[('bulk',None,ell) for ell in result['settings']['ell_over_clean_xi_film']]
            jobs += [('stack',d,ell) for ell in result['settings']['ell_over_clean_xi_film'] for d in result['settings']['thickness_xi_nb']]
            if retry:jobs=retry_jobs(prior,result['settings'])
            for kind,d,ell in jobs:
                row=dict(kind=kind,thickness=d,ell_over_xi=ell);result['cases'].append(row);save();tick=time.monotonic()
                try:
                    if kind=='nb':model=HalfSpace(clean,16,grading=2);step=.15;limit=3.
                    else:
                        gamma=PI/(2*ell);dirty=Transport(library,6,16,azimuths=12,gamma=gamma);row['gamma']=gamma
                        if kind=='stack':
                            model=Stack(clean,d,8,16,film_grading=2,substrate_grading=2,film_transport=dirty)
                            step=1.;limit=50.
                        else:
                            kappa=KAPPA*3.75**2*2.7;length=8*kappa*math.sqrt(1+2*gamma/PI)
                            model=HalfSpace(dirty,16,length,.2*9.25/18,kappa,4)
                            step=.15*math.sqrt(1+gamma);limit=8*math.sqrt(1+gamma)
                    threshold(model,row,save,step,limit)
                except (RuntimeError,np.linalg.LinAlgError) as error:
                    row['failure']=dict(type=type(error).__name__,message=str(error))
                finally:
                    row['wall_seconds']=time.monotonic()-tick;save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['trace','roots','candidate']}),flush=True)
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    args=sys.argv[1:];retry='--retry-failed' in args
    if args and args[0]=='--pilot':fixed_pilot(args[1:])
    elif args in [['--worker'],['--retry-failed','--worker']]:main(retry)
    elif args in [[],['--retry-failed']]:
        name='born_sweep_retry.json' if retry else 'born_sweep.json'
        if Path(__file__).with_name(name).exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        raise SystemExit(run_with_deadline([sys.executable,str(Path(__file__).resolve()),*args,'--worker'],1800))
    else:raise SystemExit('Usage: born_sweep.py [--retry-failed]')
