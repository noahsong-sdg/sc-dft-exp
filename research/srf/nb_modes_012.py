"""Finite-wave controls on the retained low-temperature bare-Nb state."""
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
    root=Path(__file__).parent;output=root/'nb_modes_012.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_reference_011.json';parent=json.loads(source.read_text())
    if [parent[key] for key in ['cells','grading','length','angles','frequencies','ratio']] != [64,2,8,16,64,.2]:
        raise ValueError('Unexpected retained Nb discretization.')
    row=next(item for item in parent['trace'] if item['qs']==parent['qs_bracket'][0])
    if row['modes'][0]['sign']!=1:raise ValueError('Expected positive lower k=0 endpoint.')
    profile={key:np.array(row[key]) for key in ['gap','q']}
    if any(value.shape!=(65,) for value in profile.values()):raise ValueError('Expected 65 profile nodes.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),qs=row['qs'],
        field_bc0=row['field_bc0'],field_bct=row['field_bct'],settings={key:parent[key] for key in
        ['cells','grading','length','angles','frequencies','ratio','kappa0']},
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
        ['nb_modes_012.py','stability.py','response.f90']},modes=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('100-second finite-wave control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(100)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-modes-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=HalfSpace(Transport(library,16,64),64,8,.2,KAPPA,2)
            if not np.isclose(parent['kappa0'],KAPPA,rtol=0,atol=1e-14):raise ValueError('Changed kappa convention.')
            zero=dict(gap=np.full(65,model.bulk),q=np.zeros(65))
            save()
            for wave in [.0625,.125,.25,.5,1,2]:
                mode=dict(wave=wave);result['modes'].append(mode);save()
                for name,state in [('loaded',profile),('zero_field',zero)]:
                    start=time.monotonic();sign,log=model.transport.signature(model.stability(state,wave))
                    mode[name]=dict(sign=sign,logabs=log,wall_seconds=time.monotonic()-start);save()
                mode['relative_sign']=mode['loaded']['sign']*mode['zero_field']['sign'];save()
                print(json.dumps(mode),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
