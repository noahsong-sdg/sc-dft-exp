"""Matched low-temperature surface-grid controls using retained warm starts."""
import argparse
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
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=['bulk','stack'],required=True)
    parser.add_argument('--max-seconds',type=int,default=180)
    args=parser.parse_args()
    root=Path(__file__).parent
    output=root/f'matched_{args.case}_005.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/('onset_coating_angular_003.json' if args.case=='bulk' else 'onset_stack_d3_smallsteps_003.json')
    retained=json.loads(source.read_text())['onset']['best']
    profile=retained['profile_low'];old_qs=retained['qs_bracket'][0]
    result=dict(case=args.case,seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                         for name in ['matched_grid_probe.py','stability.py','response.f90']},
                angles=16,frequencies=32,trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('Stage wall-time allowance reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(args.max_seconds)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-matched-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            transport=Transport(library,16,32)
            if args.case=='bulk':
                kappa=KAPPA*3.75**2*2.7
                old=HalfSpace(transport,48,8*kappa,.2*9.25/18,kappa,3)
                model=HalfSpace(transport,64,8*kappa,.2*9.25/18,kappa,6)
                gap=np.interp(model.x,old.x,profile['gap']);q=np.interp(model.x,old.x,profile['q'])
                seed=np.r_[gap[:-1],q[1:-1]]
                qslice=slice(model.cells,None)
                waves=[0,.1,.15,.2,.25,.3]
                points=[.70,.755,.78]
                result.update(cells=64,grading=6,first_cell=float(model.x[1]),field_to_nb=2.7)
            else:
                old=Stack(transport,3,12,24)
                model=Stack(transport,3,24,48,film_grading=3,substrate_grading=3)
                gc=np.interp(model.film.x,old.film.x,profile['film']['gap'])
                gs=np.interp(model.substrate.x,old.substrate.x,profile['substrate']['gap'])
                qc=np.interp(model.film.x,old.film.x,profile['film']['q'])/model.xi_ratio
                qs=np.interp(model.substrate.x,old.substrate.x,profile['substrate']['q'])
                potential=np.r_[qc,qs[1:]]
                seed=np.r_[gc,gs[:-1],potential[1:-1]]
                qslice=slice(model.ng,None)
                waves=[0,.25,.5,1,2,3,4]
                points=[7.5,7.8,8.]
                result.update(film_cells=24,substrate_cells=48,film_grading=3,substrate_grading=3,
                              film_first_cell=float(model.film.x[1]),substrate_first_cell=float(model.substrate.x[1]),field_to_nb=1.)
            result['waves']=waves
            def modes(solved):
                return [[transport.signature(matrix)[0] for matrix in model.matrices(solved,wave)] for wave in waves]
            baseline=model.solve(0.)
            signs=modes(baseline);result['zero_field_signs']=signs;save()
            cache={}
            def evaluate(value):
                nonlocal seed,old_qs
                trial=seed.copy();trial[qslice]*=value/old_qs
                solved=model.solve(value,trial)
                seed=solved['state'];old_qs=value
                row=dict(qs=value,field=solved['field'],history=solved['history'],modes=[])
                for key in ['gap','q','state']:
                    if key in solved:row[key]=solved[key].tolist()
                for key in ['film','substrate']:
                    if key in solved:row[key]={k:v.tolist() for k,v in solved[key].items()}
                result['trace'].append(row);save()
                row['modes']=modes(solved);save()
                cache[value]=row
                print(json.dumps(dict(qs=value,field=row['field'],modes=row['modes'])),flush=True)
                return row['modes']==signs
            low=None;high=None
            for value in points:
                if evaluate(value):low=value
                else:
                    high=value
                    break
            if low is not None and high is not None:
                for _ in range(3):
                    middle=(low+high)/2
                    if evaluate(middle):low=middle
                    else:high=middle
                result['qs_bracket']=[low,high]
                result['field_bracket_nb']=[cache[v]['field']*result['field_to_nb'] for v in [low,high]]
            else:result['bracket_failure']='No sampled first sign-change bracket.'
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:
        signal.alarm(0);save()
    print(json.dumps({k:v for k,v in result.items() if k not in ['trace','sources']}),flush=True)
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
