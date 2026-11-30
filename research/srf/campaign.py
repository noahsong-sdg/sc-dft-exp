"""A bounded adaptive onset search. Outputs are provisional until refinement."""
import argparse
import hashlib
import json
import signal
import sys
from pathlib import Path
import subprocess
import tempfile
import time
import numpy as np
from stability import Transport,HalfSpace,Stack,KAPPA


def onset(model,qs_values,waves,iterations=4,trace=None):
    transport=model.transport
    baseline=None;previous=None;started=time.monotonic()
    if trace is None:trace=[]
    profiles={}
    def solve(qs,seed=None):
        if qs not in profiles:profiles[qs]=model.solve(qs,seed)
        return profiles[qs]
    def signatures(profile):
        signs=[];singular=[]
        for wave in waves:
            matrices=model.matrices(profile,wave)
            signs.append([transport.signature(m)[0] for m in matrices])
            singular.append([float(np.linalg.svd(m,compute_uv=False)[-1]) for m in matrices])
        return signs,singular
    for qs in qs_values:
        profile=solve(qs,None if previous is None else previous['state'])
        signs,singular=signatures(profile)
        trace.append(dict(qs=qs,field=profile['field'],signs=signs,singular=singular,
                          nonlinear_residual=profile['history'][-1]))
        if baseline is None:baseline=signs
        crossings=[i for i in range(len(waves)) if signs[i]!=baseline[i]]
        if crossings:
            roots=[]
            for index in crossings:
                low,high=previous,profile
                for _ in range(iterations):
                    mid=solve((low['qs']+high['qs'])/2,low['state'])
                    current=[transport.signature(m)[0] for m in model.matrices(mid,waves[index])]
                    if current==baseline[index]:low=mid
                    else:high=mid
                matrix=model.matrices(low,waves[index])
                roots.append(dict(wave=waves[index],qs_bracket=[low['qs'],high['qs']],
                    field_bracket=[low['field'],high['field']],
                    profile_low={name:low[name] for name in ['gap','q','film','substrate'] if name in low},
                    singular_low=[float(np.linalg.svd(m,compute_uv=False)[-1]) for m in matrix]))
            best=min(roots,key=lambda r:sum(r['qs_bracket']))
            return dict(status='bracketed',best=best,roots=roots,waves=waves,trace=trace,
                        wall_seconds=time.monotonic()-started)
        previous=profile
    return dict(status='no_crossing',waves=waves,trace=trace,wall_seconds=time.monotonic()-started)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--case',choices=['bare','coating','stack'],required=True)
    parser.add_argument('--cells',type=int,default=32)
    parser.add_argument('--film-cells',type=int,default=12)
    parser.add_argument('--angles',type=int,default=8)
    parser.add_argument('--frequencies',type=int,default=32)
    parser.add_argument('--reduced-temperature',type=float,help='Single-material T/Tc override.')
    parser.add_argument('--kappa',type=float,help='Single-material kappa0 override.')
    parser.add_argument('--length',type=float,help='Single-material depth in xi0.')
    parser.add_argument('--thickness',type=float,default=2.)
    parser.add_argument('--refine',type=int,default=4)
    parser.add_argument('--qs',help='Comma-separated increasing continuation momenta.')
    parser.add_argument('--waves',help='Comma-separated nonnegative wave numbers.')
    parser.add_argument('--max-seconds',type=int,default=180)
    args=parser.parse_args()
    if args.output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic()
    with tempfile.TemporaryDirectory(prefix='srf-onset-') as tmp:
        library=Path(tmp)/'response.so'
        build=['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
               str(Path(__file__).with_name('response.f90')),'-o',str(library)]
        build+=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(build,check=True,capture_output=True,text=True,timeout=30)
        transport=Transport(library,args.angles,args.frequencies)
        if args.case=='bare':
            model=HalfSpace(transport,args.cells,args.length or 8,args.reduced_temperature or .2,
                            args.kappa or KAPPA,grading=2)
            momenta=[.2,1.,1.3,1.4,1.5,1.6,1.7,1.8]
            waves=[0,.125,.25,.5,1.,2.,4.,8.]
        elif args.case=='coating':
            kappa=KAPPA*(120/32)**2*(.54/.2)
            model=HalfSpace(transport,args.cells,args.length or 8*kappa,
                            args.reduced_temperature or .2*9.25/18,args.kappa or kappa,3)
            momenta=[.05,.4,.5,.55,.6,.625,.65,.675,.7,.75,.8]
            waves=[0,.025,.05,.1,.2,.4,.8]
        else:
            if any(value is not None for value in [args.reduced_temperature,args.kappa,args.length]):
                raise ValueError('Single-material overrides cannot describe a stack.')
            model=Stack(transport,args.thickness,args.film_cells,args.cells)
            momenta=[.5,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.]
            waves=[0,.125,.25,.5,1.,2.,4.,8.]
        if args.qs:momenta=[float(x) for x in args.qs.split(',')]
        if args.waves:waves=[float(x) for x in args.waves.split(',')]
        if len(momenta)<2 or any(b<=a for a,b in zip(momenta,momenta[1:])):
            raise ValueError('Increasing continuation momenta required.')
        if not waves or min(waves)<0:raise ValueError('Nonnegative wave numbers required.')
        result=dict(arguments=vars(args)|{'output':str(args.output)},completed_trace=[],
                    sources={name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                             for name in ['campaign.py','stability.py','response.f90']})
        def timeout(signum,frame):raise TimeoutError('Scientific phase wall limit reached.')
        signal.signal(signal.SIGALRM,timeout);signal.alarm(args.max_seconds)
        try:
            result['onset']=onset(model,momenta,waves,args.refine,result['completed_trace'])
        except Exception as error:
            result['failure']=dict(type=type(error).__name__,message=str(error))
        signal.alarm(0)
        if 'onset' in result:result.pop('completed_trace')
        result['total_wall_seconds']=time.monotonic()-started
        encoded=json.dumps(result,indent=2,default=lambda value:value.tolist())
        args.output.write_text(encoded+'\n')
        print(encoded,flush=True)
        if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
