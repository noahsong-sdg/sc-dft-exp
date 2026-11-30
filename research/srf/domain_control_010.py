"""Extend distant boundaries while preserving every original depth node."""
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Stack, Transport, KAPPA, difference


def main():
    root=Path(__file__).parent;output=root/'domain_control_010.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    inputs=['frequency_lower_008.json','matched_controls_009.json']
    data=[json.loads((root/name).read_text()) for name in inputs]
    result=dict(inputs={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in inputs},
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['domain_control_010.py','stability.py','response.f90']},trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('320-second domain-control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(320)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-domain-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            transport=Transport(library,24,64)
            selected=[('stack',data[0]['trace'][0],[2.5,2.75]),
                      ('bulk',next(row for row in data[1]['trace'] if row['case']=='bulk'),[.25])]
            for case,old,waves in selected:
                if case=='stack':
                    reference=Stack(transport,3,36,72,film_grading=3,substrate_grading=3)
                    model=Stack(transport,3,36,76,film_grading=3,substrate_grading=0)
                    part=model.substrate;old_x=reference.substrate.x
                    part.length=12.;part.x=np.r_[old_x,[9.,10.,11.,12.]]
                    part.first,part.second=difference(part.x)
                    gap=np.r_[old['substrate']['gap'],np.full(4,part.bulk)]
                    q=np.r_[old['substrate']['q'],np.zeros(4)]
                    potential=np.r_[np.array(old['film']['q'])/model.xi_ratio,q[1:]]
                    seed=np.r_[old['film']['gap'],gap[:-1],potential[1:-1]]
                else:
                    kappa=KAPPA*3.75**2*2.7
                    reference=HalfSpace(transport,64,8*kappa,.2*9.25/18,kappa,6)
                    model=HalfSpace(transport,68,12*kappa,reference.ratio,kappa)
                    part=model;old_x=reference.x
                    part.x=np.r_[old_x,old_x[-1]+kappa*np.arange(1,5)]
                    part.first,part.second=difference(part.x)
                    gap=np.r_[old['gap'],np.full(4,part.bulk)]
                    q=np.r_[old['q'],np.zeros(4)]
                    seed=np.r_[gap[:-1],q[1:-1]]
                np.testing.assert_array_equal(part.x[:len(old_x)],old_x)
                assert len(part.x)==part.size and np.isclose(part.x[-1],part.length,rtol=0,atol=1e-12*part.length)
                if case=='bulk':
                    weak=model.solve(0.)
                    result['bulk_zero_field_sign']=transport.signature(model.stability(weak,.25))[0];save()
                solved=model.solve(old['qs'],seed)
                row=dict(case=case,qs=old['qs'],field=solved['field'],old_field=old['field'],angles=24,
                    frequencies=64,old_length=float(old_x[-1]),length=part.length,x=part.x.tolist(),
                    waves=waves,history=solved['history'],modes=[],state=solved['state'].tolist())
                for key in ['gap','q']:
                    if key in solved:row[key]=solved[key].tolist()
                for key in ['film','substrate']:
                    if key in solved:row[key]={k:v.tolist() for k,v in solved[key].items()}
                result['trace'].append(row);save()
                for wave in waves:
                    if case=='stack':matrix=model.film.stability(solved['film'],wave*model.xi_ratio)
                    else:matrix=model.stability(solved,wave)
                    sign,log=model.transport.signature(matrix)
                    row['modes'].append(dict(wave=wave,sign=sign,logabs=log));save()
                print(json.dumps({k:v for k,v in row.items() if k not in ['state','film','substrate','gap','q','x']}),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
