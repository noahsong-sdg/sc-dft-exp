"""Bounded local crossing search on the retained fine-depth, higher-angle stack."""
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
    root=Path(__file__).parent;output=root/'local_crossing_008.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    inputs=['fine_angular_007.json','finish_mode_008.json']
    receipts={name:json.loads((root/name).read_text()) for name in inputs}
    result=dict(inputs={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in inputs},
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['local_crossing_008.py','stability.py','response.f90']},
        angles=24,frequencies=32,cells=[36,72],waves=[2.25,2.5,2.75,3],trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('360-second local-crossing limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(360)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-local-crossing-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=Stack(Transport(library,24,32),3,36,72,film_grading=3,substrate_grading=3)
            old=next(row for row in receipts[inputs[0]]['trace'] if row['qs']==7.5375)
            completed=dict(zip(old['waves'],old['modes']))
            finish=receipts[inputs[1]]['trace'][0]
            completed.update(zip(finish['waves'],finish['modes']))
            if any(completed[wave]!=[1,1] for wave in result['waves']):
                raise ValueError('Retained lower endpoint is not positive at every requested wave.')
            cache={old['qs']:dict(qs=old['qs'],field=old['field'],history=old['history'],
                state=np.array(old['state']),film={k:np.array(v) for k,v in old['film'].items()},
                substrate={k:np.array(v) for k,v in old['substrate'].items()})}
            result['retained_lower']=dict(qs=old['qs'],field=old['field'],modes=completed)
            def evaluate(qs):
                nearest=min(cache,key=lambda q:abs(q-qs));seed=cache[nearest]['state'].copy()
                seed[model.ng:]*=qs/nearest
                solved=model.solve(qs,seed);cache[qs]=solved
                row=dict(qs=qs,field=solved['field'],history=solved['history'],modes=[],
                    state=solved['state'].tolist(),film={k:v.tolist() for k,v in solved['film'].items()},
                    substrate={k:v.tolist() for k,v in solved['substrate'].items()})
                result['trace'].append(row);save()
                for wave in result['waves']:
                    signatures=[model.transport.signature(matrix) for matrix in model.matrices(solved,wave)]
                    row['modes'].append(dict(wave=wave,signs=[s[0] for s in signatures],logabs=[s[1] for s in signatures]));save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['state','film','substrate']}),flush=True)
                return all(mode['signs']==[1,1] for mode in row['modes'])
            low=old['qs'];high=None
            for qs in [7.575,7.6125,7.65]:
                if evaluate(qs):low=qs
                else:high=qs;break
            if high is None:result['bracket_failure']='No sampled crossing within the fixed local continuation range.'
            else:
                for _ in range(3):
                    middle=(low+high)/2
                    if evaluate(middle):low=middle
                    else:high=middle
                    result['qs_bracket']=[low,high]
                    result['field_bracket_nb']=[cache[q]['field'] for q in [low,high]];save()
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
