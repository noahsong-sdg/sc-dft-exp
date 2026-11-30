"""Finish only the unresolved coating block on the retained coupled background."""
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import Stack, Transport


def main():
    root=Path(__file__).parent;output=root/'coating_retry_008.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'frequency_lower_008.json';old=json.loads(source.read_text())['trace'][0]
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['coating_retry_008.py','stability.py','response.f90']},
        qs=old['qs'],field=old['field'],angles=24,frequencies=64,wave=2.5,block='coating')
    started=time.monotonic()
    def timeout(signum,frame):raise TimeoutError('12-second coating-only retry control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(12)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-coating-mode-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=5)
            model=Stack(Transport(library,24,64),3,36,72,film_grading=3,substrate_grading=3)
            profile={k:np.array(v) for k,v in old['film'].items()}
            matrix=model.film.stability(profile,2.5*model.xi_ratio)
            result['sign'],result['logabs']=model.transport.signature(matrix)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0)
    result['wall_seconds']=time.monotonic()-started
    output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
