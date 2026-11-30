"""Finish one retained upper-state mode without repeating the nonlinear solve."""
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
    root=Path(__file__).parent;output=root/'finish_mode_008.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'fine_angular_007.json';receipt=json.loads(source.read_text())
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),trace=[],
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['finish_mode_008.py','stability.py','response.f90']})
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('45-second saved-mode control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(45)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-saved-mode-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            for angles,qs,waves in [(24,7.5375,[3])]:
                model=Stack(Transport(library,angles,32),3,36,72,film_grading=3,substrate_grading=3)
                old=next(row for row in receipt['trace'] if row['qs']==qs)
                profile=dict(qs=qs,field=old['field'],history=old['history'],state=np.array(old['state']),
                    film={k:np.array(v) for k,v in old['film'].items()},
                    substrate={k:np.array(v) for k,v in old['substrate'].items()})
                row=dict(angles=angles,frequencies=32,cells=[36,72],qs=qs,field=profile['field'],history=profile['history'],waves=waves,modes=[],
                         state=profile['state'].tolist(),film={k:v.tolist() for k,v in profile['film'].items()},
                         substrate={k:v.tolist() for k,v in profile['substrate'].items()})
                result['trace'].append(row);save()
                for wave in waves:
                    row['modes'].append([model.transport.signature(m)[0] for m in model.matrices(profile,wave)]);save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['state','film','substrate']}),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
