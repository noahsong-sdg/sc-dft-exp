"""Complete the shifted-endpoint baseline and a neighboring small-wave pair."""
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
    root=Path(__file__).parent;output=root/'nb_modes_016.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_upper_014.json';parent=json.loads(source.read_text())
    row=next(case for case in parent['cases'] if case['label']=='angular')
    if (row['cells'],row['angles'],row['qs'],len(row['modes']))!=(64,24,parent['inherited_qs_bracket'][1],0):
        raise ValueError('Expected retained angular upper endpoint without a signature.')
    profile={key:np.array(row[key]) for key in ['gap','q']}
    if any(value.shape!=(65,) for value in profile.values()) or row['history'][-1]>=1e-8:
        raise ValueError('Expected converged 65-node profile.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        qs=row['qs'],field_bc0=row['field_bc0'],field_bct=row['field_bct'],
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
        ['nb_modes_016.py','stability.py','response.f90']})
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('85-second small-wave control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(85)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-finish-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=HalfSpace(Transport(library,24,64),64,8,.2,KAPPA,2);save()
            retained_path=root/'nb_mode_015.json';retained=json.loads(retained_path.read_text())
            if retained['seed_sha256']!=result['seed_sha256'] or retained['wave']!=.125:
                raise ValueError('Changed retained profile or wave.')
            for name in ['stability.py','response.f90']:
                if retained['sources'][name]!=result['sources'][name]:raise ValueError('Changed retained operator.')
            result['retained_mode_sha256']=hashlib.sha256(retained_path.read_bytes()).hexdigest()
            result['modes']=[dict(wave=.125,loaded=retained['modes']['loaded'],loaded_reused=True),dict(wave=.0625)]
            zero=dict(gap=np.full(65,model.bulk),q=np.zeros(65));save()
            for index,label,state in [(0,'zero_field',zero),(1,'loaded',profile),(1,'zero_field',zero)]:
                mode=result['modes'][index];start=time.monotonic()
                sign,log=model.transport.signature(model.stability(state,mode['wave']))
                mode[label]=dict(sign=sign,logabs=log,wall_seconds=time.monotonic()-start)
                if 'loaded' in mode and 'zero_field' in mode:
                    mode['relative_sign']=mode['loaded']['sign']*mode['zero_field']['sign']
                save();print(json.dumps(mode),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
