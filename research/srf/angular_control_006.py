"""Isolate angular sensitivity at the closest matched-grid comparison endpoints."""
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Stack, Transport, KAPPA


def main():
    root=Path(__file__).parent;output=root/'angular_control_006.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic();result=dict(trace=[],sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['angular_control_006.py','stability.py','response.f90']})
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('130-second angular-control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(130)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-angular-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            transport=Transport(library,24,32)
            for case in ['bulk','stack']:
                source=root/f'matched_{case}_005.json';receipt=json.loads(source.read_text())
                if case=='bulk':
                    kappa=KAPPA*3.75**2*2.7
                    old=HalfSpace(transport,64,8*kappa,.2*9.25/18,kappa,6)
                    model=HalfSpace(transport,64,8*kappa,.2*9.25/18,kappa,6)
                    waves=[.15,.2,.225,.25,.275,.3]
                else:
                    old=Stack(transport,3,24,48,film_grading=3,substrate_grading=3)
                    model=Stack(transport,3,24,48,film_grading=3,substrate_grading=3)
                    waves=[1.5,2,2.5,3,3.5]
                for value in [receipt['qs_bracket'][1 if case=='bulk' else 0]]:
                    profile=next(row for row in receipt['trace'] if row['qs']==value)
                    if case=='bulk':
                        gap=np.interp(model.x,old.x,profile['gap']);q=np.interp(model.x,old.x,profile['q'])
                        seed=np.r_[gap[:-1],q[1:-1]]
                    else:
                        gc=np.interp(model.film.x,old.film.x,profile['film']['gap'])
                        gs=np.interp(model.substrate.x,old.substrate.x,profile['substrate']['gap'])
                        qc=np.interp(model.film.x,old.film.x,profile['film']['q'])/model.xi_ratio
                        qs=np.interp(model.substrate.x,old.substrate.x,profile['substrate']['q'])
                        seed=np.r_[gc,gs[:-1],np.r_[qc,qs[1:]][1:-1]]
                    solved=model.solve(value,seed)
                    row=dict(case=case,seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                        qs=value,field=solved['field'],old_field=profile['field'],history=solved['history'],
                        waves=waves,modes=[],angles=24,frequencies=32,cells=64 if case=='bulk' else [24,48])
                    for key in ['gap','q','state']:
                        if key in solved:row[key]=solved[key].tolist()
                    for key in ['film','substrate']:
                        if key in solved:row[key]={k:v.tolist() for k,v in solved[key].items()}
                    result['trace'].append(row);save()
                    for wave in waves:
                        row['modes'].append([transport.signature(matrix)[0] for matrix in model.matrices(solved,wave)])
                        save()
                    print(json.dumps({k:v for k,v in row.items() if k not in ['gap','q','state','film','substrate']}),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
