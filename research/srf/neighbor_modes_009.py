"""Saved-state neighboring and outer-wave controls at the matched higher cutoff."""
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
    root=Path(__file__).parent;output=root/'neighbor_modes_009.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    inputs=['frequency_lower_008.json','frequency_control_008.json']
    receipts=[json.loads((root/name).read_text()) for name in inputs]
    low=receipts[0]['trace'][0]
    high=next(row for row in receipts[1]['trace'] if row['case']=='stack' and row['qs']==7.55625)
    result=dict(inputs={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in inputs},
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['neighbor_modes_009.py','stability.py','response.f90']},
        angles=24,frequencies=64,cells=[36,72],trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('400-second neighboring-mode control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(400)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-neighbors-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=Stack(Transport(library,24,64),3,36,72,film_grading=3,substrate_grading=3)
            tasks=[('coating',low,[2,2.25,2.75,3]),('coupled',low,[0]),
                   ('substrate',low,[.25,.5,1,2,3,4]),
                   ('coating',low,[.5,1,1.5,3.5,4,5]),
                   ('coating',high,[2,2.25,2.75,3])]
            for block,old,waves in tasks:
                profile=dict(qs=old['qs'],state=np.array(old['state']),
                    film={k:np.array(v) for k,v in old['film'].items()},
                    substrate={k:np.array(v) for k,v in old['substrate'].items()})
                for wave in waves:
                    if block=='coating':matrix=model.film.stability(profile['film'],wave*model.xi_ratio)
                    elif block=='substrate':matrix=model.substrate.stability(profile['substrate'],wave)
                    else:matrix=model.matrices(profile,0)[0]
                    sign,log=model.transport.signature(matrix)
                    row=dict(qs=old['qs'],field=old['field'],block=block,wave=wave,sign=sign,logabs=log)
                    result['trace'].append(row);save();print(json.dumps(row),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
