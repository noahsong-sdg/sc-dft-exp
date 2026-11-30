"""Warm-start bare-Nb low-temperature k=0 crossing and finite-wave reference gate."""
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
    root=Path(__file__).parent;output=root/'nb_reference_011.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    from bcs_reference import free_energy_field_ratio
    source=root/'meissner_refinement_results.json'
    old=json.loads(source.read_text())['runs'][-1]
    if old['case']!=[64,16,16,64,1.5,8]:raise ValueError('Unexpected retained Nb seed settings.')
    profile=np.array([[float(x) for x in row.split()] for row in old['stdout'].split('profile: x gap Q current field_signed\n')[1].splitlines() if row.strip()])
    if profile.shape!=(65,5):raise ValueError('Retained Nb profile requires 65 five-column nodes.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        reference='https://arxiv.org/html/2606.10420v3',cells=64,grading=2,length=8,angles=16,frequencies=64,
        ratio=.2,kappa0=KAPPA,sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['nb_reference_011.py','stability.py','response.f90','bcs_reference.py']},trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('205-second Nb reference-control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(205)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-reference-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=HalfSpace(Transport(library,16,64),64,8,.2,KAPPA,2)
            result['bc_t_over_bc0']=free_energy_field_ratio(.2,model.bulk)
            gap=np.interp(model.x,profile[:,0],profile[:,1]);q=np.interp(model.x,profile[:,0],profile[:,2])
            seed=np.r_[gap[:-1],q[1:-1]];cache={};rows={}
            def evaluate(qs):
                if cache:
                    nearest=min(cache,key=lambda value:abs(qs-value));trial=cache[nearest]['state'].copy()
                    trial[model.cells:]*=qs/nearest
                else:trial=seed.copy();trial[model.cells:]*=qs/1.5
                solved=model.solve(qs,trial);cache[qs]=solved
                row=dict(qs=qs,field_bc0=solved['field'],field_bct=solved['field']/result['bc_t_over_bc0'],
                    history=solved['history'],gap=solved['gap'].tolist(),q=solved['q'].tolist(),state=solved['state'].tolist(),modes=[])
                result['trace'].append(row);rows[qs]=row;save()
                matrix=model.stability(solved,0);sign,log=model.transport.signature(matrix)
                row['modes'].append(dict(wave=0,sign=sign,logabs=log));save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['state','gap','q']}),flush=True)
                return sign
            low,high=1.5,1.55
            low_sign=evaluate(low);high_sign=evaluate(high)
            if low_sign!=1 or high_sign!=-1:raise ValueError('Retained reference interval no longer brackets k=0.')
            result['qs_bracket']=[low,high];save()
            for _ in range(3):
                mid=(low+high)/2
                if evaluate(mid)==low_sign:low=mid
                else:high=mid
                result['qs_bracket']=[low,high]
                result['field_endpoints_bc0']=[cache[value]['field'] for value in [low,high]];save()
            row=rows[low]
            for wave in [.0625,.125,.25,.5,1,2]:
                sign,log=model.transport.signature(model.stability(cache[low],wave))
                row['modes'].append(dict(wave=wave,sign=sign,logabs=log));save()
                print(json.dumps(dict(qs=low,wave=wave,sign=sign)),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
