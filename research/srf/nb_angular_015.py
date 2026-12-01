"""Extend the angular zero-wave bracket from its retained upper state."""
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
    root=Path(__file__).parent;output=root/'nb_angular_015.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_upper_014.json';parent=json.loads(source.read_text())
    low=parent['inherited_qs_bracket'][1];high=1.525
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        inherited_qs_bracket=[low,high],sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['nb_angular_015.py','stability.py','response.f90']},cases=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('115-second angular-bracket control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(115)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-upper-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            for previous in parent['cases']:
                if previous['label']!='angular':continue
                label=previous['label'];cells=previous['cells'];angles=previous['angles']
                if (cells,angles,previous['qs'])!=(64,24,low):raise ValueError('Unexpected angular seed.')
                old=previous
                model=HalfSpace(Transport(library,angles,64),cells,8,.2,KAPPA,2)
                seed=np.array(old['state']);seed[cells:]*=high/low
                case=dict(label=label,cells=cells,angles=angles,qs=high,modes=[])
                result['cases'].append(case);save()
                start=time.monotonic();profile=model.solve(high,seed)
                case.update(field_bc0=profile['field'],field_bct=profile['field']/(old['field_bc0']/old['field_bct']),
                    solve_seconds=time.monotonic()-start,history=profile['history'],gap=profile['gap'].tolist(),
                    q=profile['q'].tolist(),state=profile['state'].tolist());save()
                start=time.monotonic();sign,log=model.transport.signature(model.stability(profile,0))
                case['modes'].append(dict(wave=0,sign=sign,logabs=log,wall_seconds=time.monotonic()-start));save()
                print(json.dumps({key:value for key,value in case.items() if key not in ['gap','q','state']}),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
