"""Isolate the 32-to-64 Matsubara cutoff shift at selected crossing states."""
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
    root=Path(__file__).parent;output=root/'frequency_control_008.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    sources=['local_crossing_008.json','angular_control_006.json']
    data=[json.loads((root/name).read_text()) for name in sources]
    result=dict(inputs={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in sources},
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['frequency_control_008.py','stability.py','response.f90']},trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('180-second frequency-control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(180)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-frequency-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            transport=Transport(library,24,64)
            bracket=data[0]['qs_bracket']
            selected=[('stack',next(row for row in data[0]['trace'] if row['qs']==value),2.5) for value in bracket]
            selected.append(('bulk',next(row for row in data[1]['trace'] if row['case']=='bulk'),.25))
            for case,old,wave in selected:
                if case=='stack':model=Stack(transport,3,36,72,film_grading=3,substrate_grading=3)
                else:
                    kappa=KAPPA*3.75**2*2.7
                    model=HalfSpace(transport,64,8*kappa,.2*9.25/18,kappa,6)
                if 'state' in old:seed=np.array(old['state'])
                else:seed=np.r_[old['gap'][:-1],old['q'][1:-1]]
                solved=model.solve(old['qs'],seed)
                row=dict(case=case,qs=old['qs'],field=solved['field'],old_field=old['field'],angles=24,
                    frequencies=64,wave=wave,history=solved['history'],modes=[],state=solved['state'].tolist())
                for key in ['gap','q']:
                    if key in solved:row[key]=solved[key].tolist()
                for key in ['film','substrate']:
                    if key in solved:row[key]={k:v.tolist() for k,v in solved[key].items()}
                result['trace'].append(row);save()
                row['modes']=[transport.signature(m)[0] for m in model.matrices(solved,wave)];save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['state','film','substrate','gap','q']}),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
