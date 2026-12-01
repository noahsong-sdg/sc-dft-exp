"""Seek a positive32x32 lower endpoint from the retained profile."""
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
    root=Path(__file__).parent;output=root/'nb_lower_018.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_angles_017.json';parent=json.loads(source.read_text())
    low=1.5125;high=parent['cases'][0]['qs']
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        inherited_qs_bracket=[low,high],sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['nb_lower_018.py','stability.py','response.f90']},cases=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('130-second lower-endpoint control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(130)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-upper-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            for old in [parent['cases'][0]]:
                if (old['cells'],old['angles'],old['qs'])!=(64,32,high):raise ValueError('Unexpected32x32 seed.')
                label='angular32';cells=64;angles=32;target=low
                model=HalfSpace(Transport(library,angles,64),cells,8,.2,KAPPA,2)
                seed=np.array(old['state']);seed[cells:]*=target/old['qs']
                case=dict(label=label,cells=cells,angles=angles,qs=target,modes=[])
                result['cases'].append(case);save()
                start=time.monotonic();profile=model.solve(target,seed)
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
