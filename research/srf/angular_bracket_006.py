"""Resolve the newly negative stack mode with fixed-grid angular controls."""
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
    root=Path(__file__).parent;output=root/'angular_bracket_006.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'matched_stack_005.json';receipt=json.loads(source.read_text())
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),trace=[],
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['angular_bracket_006.py','stability.py','response.f90']})
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('45-second bracket-control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(45)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-angular-bracket-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            for angles,qs,waves in [(16,7.5375,[2.5]),(24,7.5,[2,2.5,3])]:
                model=Stack(Transport(library,angles,32),3,24,48,film_grading=3,substrate_grading=3)
                old=next(row for row in receipt['trace'] if row['qs']==qs)
                profile=model.solve(qs,np.array(old['state']))
                row=dict(angles=angles,qs=qs,field=profile['field'],history=profile['history'],waves=waves,modes=[],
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
