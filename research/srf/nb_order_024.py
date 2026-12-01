"""Complete two signatures on the retained adaptive coarse profile."""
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
    root=Path(__file__).parent;output=root/'nb_order_024.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'nb_order_023.json';parent=json.loads(source.read_text());row=parent['cases'][0]
    if (row['cells'],row['angles'],row['qs'])!=(64,16,1.5171875) or row['history'][-1]>=1e-8:
        raise ValueError('Expected converged adaptive coarse profile.')
    profile={key:np.array(row[key]) for key in ['gap','q']}
    if any(value.shape!=(65,) for value in profile.values()):raise ValueError('Expected65-node profile.')
    sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ['nb_order_024.py','stability.py','response.f90']}
    for name in ['stability.py','response.f90']:
        if parent['sources'][name]!=sources[name]:raise ValueError('Changed retained operator.')
    baseline_path=root/'nb_search_023.json';baseline=json.loads(baseline_path.read_text())
    for name in ['stability.py','response.f90']:
        if baseline['sources'][name]!=sources[name]:raise ValueError('Changed baseline operator.')
    if parent['seed_sha256']!=hashlib.sha256(baseline_path.read_bytes()).hexdigest():raise ValueError('Changed baseline receipt.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),sources=sources,
        baseline_receipt_sha256=parent['seed_sha256'],qs=row['qs'],field_bc0=row['field_bc0'],field_bct=row['field_bct'],modes=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('35-second retained-signature limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(35)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-order-') as tmp:
            library=Path(tmp)/'response.so';libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=HalfSpace(Transport(library,16,64),64,8,.2,KAPPA,2);save()
            for wave in [0,.0625]:
                start=time.monotonic();sign,log=model.transport.signature(model.stability(profile,wave))
                mode=dict(wave=wave,sign=sign,logabs=log,wall_seconds=time.monotonic()-start)
                if wave:mode['relative_sign']=sign*baseline['zero_field'][str(wave)]['sign']
                result['modes'].append(mode);save();print(json.dumps(mode),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
