"""Separate spatial/angular bare-Nb controls, retaining partial evidence."""
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Transport, KAPPA


def main():
    root=Path(__file__).parent;output=root/'nb_refinement_013.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_reference_011.json';parent=json.loads(source.read_text())
    if [parent[key] for key in ['cells','grading','length','angles','frequencies','ratio']] != [64,2,8,16,64,.2]:
        raise ValueError('Unexpected seed discretization.')
    low,high=parent['qs_bracket'];old=next(row for row in parent['trace'] if row['qs']==low)
    x=8*np.expm1(2*np.linspace(0,1,65))/np.expm1(2)
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        inherited_qs_bracket=[low,high],bc_t_over_bc0=parent['bc_t_over_bc0'],
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
        ['nb_refinement_013.py','stability.py','response.f90']},cases=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('280-second Nb refinement limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(280)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-refinement-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            models=[]
            for label,cells,angles in [('spatial',96,16),('angular',64,24)]:
                model=HalfSpace(Transport(library,angles,64),cells,8,.2,KAPPA,2)
                case=dict(label=label,cells=cells,angles=angles,frequencies=64,length=8,grading=2,ratio=.2,kappa0=KAPPA,states=[])
                result['cases'].append(case);save()
                seed=np.r_[np.interp(model.x,x,old['gap'])[:-1],np.interp(model.x,x,old['q'])[1:-1]]
                profile=model.solve(low,seed)
                row=dict(qs=low,field_bc0=profile['field'],field_bct=profile['field']/parent['bc_t_over_bc0'],
                    history=profile['history'],gap=profile['gap'].tolist(),q=profile['q'].tolist(),state=profile['state'].tolist(),modes=[])
                case['states'].append(row);save()
                for wave in [0,.125,.5]:
                    start=time.monotonic();sign,log=model.transport.signature(model.stability(profile,wave))
                    row['modes'].append(dict(wave=wave,sign=sign,logabs=log,wall_seconds=time.monotonic()-start));save()
                    print(json.dumps(dict(case=label,qs=low,field_bc0=profile['field'],mode=row['modes'][-1])),flush=True)
                models.append((model,case,profile))
            for model,case,previous in models:
                seed=previous['state'].copy();seed[model.cells:]*=high/low
                profile=model.solve(high,seed)
                row=dict(qs=high,field_bc0=profile['field'],field_bct=profile['field']/parent['bc_t_over_bc0'],
                    history=profile['history'],gap=profile['gap'].tolist(),q=profile['q'].tolist(),state=profile['state'].tolist(),modes=[])
                case['states'].append(row);save()
                sign,log=model.transport.signature(model.stability(profile,0))
                row['modes'].append(dict(wave=0,sign=sign,logabs=log));save()
                print(json.dumps(dict(case=case['label'],qs=high,field_bc0=profile['field'],mode=row['modes'][-1])),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
