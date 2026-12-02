"""Fixed-state dirty bulk field check after the pointwise collision repair."""
import argparse,hashlib,json,math,subprocess,sys,tempfile,time
from pathlib import Path
import numpy as np
from stability import Transport,HalfSpace,KAPPA,matsubara_rule

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refined',action='store_true')
    parser.add_argument('--cells',type=int);parser.add_argument('--grading',type=float)
    parser.add_argument('--qs',type=float,nargs='+');parser.add_argument('--output',type=Path)
    parser.add_argument('--waves',type=float,nargs='+',default=[.8,1.6])
    parser.add_argument('--frequencies',type=int,default=16)
    parser.add_argument('--tail-order',type=int,default=0);parser.add_argument('--tail-cutoff',type=int,default=8192)
    parser.add_argument('--gamma',type=float,default=math.pi/.06)
    parser.add_argument('--lambda-ratio',type=float,default=3.75)
    parser.add_argument('--angles',type=int,default=6)
    parser.add_argument('--azimuths',type=int,default=12)
    parser.add_argument('--seed',type=Path);args=parser.parse_args()
    if not math.isfinite(args.lambda_ratio) or args.lambda_ratio<=0:parser.error('Positive finite clean-limit lambda ratio required.')
    root=Path(__file__).parent;output=args.output or root/('born_bulk_spatial_refined.json' if args.refined else 'born_bulk_spatial.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    tick=time.monotonic();result=dict(sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['response.f90','stability.py',Path(__file__).name]},cases=[])
    def save():
        result['wall_seconds']=time.monotonic()-tick;output.write_text(json.dumps(result,indent=2)+'\n')
    gamma=args.gamma;kappa=KAPPA*args.lambda_ratio**2*2.7;ratio=.2*9.25/18
    result['settings']=dict(gamma=gamma,kappa=kappa,ratio=ratio,cells=args.cells if args.cells is not None else (32 if args.refined else 16),grading=args.grading if args.grading is not None else (8 if args.refined else 4),frequencies=args.frequencies,angles=args.angles,azimuths=args.azimuths)
    rule=matsubara_rule(args.frequencies,args.tail_cutoff,args.tail_order) if args.tail_order else None
    if rule is not None:result['frequency_rule']=dict(cutoff=args.tail_cutoff,order=args.tail_order,indices=rule[0].tolist(),weights=rule[1].tolist())
    seed=None
    if args.seed:
        previous=json.loads(args.seed.read_text())
        if any(previous['settings'][k]!=v for k,v in result['settings'].items() if k not in ['frequencies','angles','azimuths']):raise ValueError('Seed settings differ')
        seed=np.array(previous['cases'][-1]['profile']['state']);result['seed_sha256']=hashlib.sha256(args.seed.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix='srf-bulk-spatial-') as tmp:
        library=Path(tmp)/'response.so';libs=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
            str(root/'response.f90'),'-o',str(library),*libs],check=True)
        model=HalfSpace(Transport(library,args.angles,args.frequencies,azimuths=args.azimuths,gamma=gamma,frequency_rule=rule),result['settings']['cells'],8*kappa*math.sqrt(1+2*gamma/math.pi),ratio,kappa,result['settings']['grading'])
        for qs in (args.qs if args.qs is not None else ([4.6] if args.refined else [3.8,4.2,4.6])):
            row=dict(qs=qs);result['cases'].append(row);save()
            try:
                p=model.solve(qs,seed);seed=p['state'];row.update(field=p['field'],gap_surface=float(p['gap'][0]),history=p['history'])
                row['profile']={key:np.asarray(p[key]).tolist() for key in ['state','gap','q']};save()
                row['modes']={}
                for k in args.waves:
                    modes=model.eigenmodes(p,k);values=modes['values'];real=values.real[abs(values.imag)<1e-8]
                    row['modes'][str(k)]=dict(value=float(min(real)),closest=float(min(abs(values))),complex_count=int(sum(abs(values.imag)>=1e-8)),backward_error=float(max(modes['backward_errors'])))
            except (RuntimeError,np.linalg.LinAlgError) as error:row['failure']=str(error)
            save();print(json.dumps({k:v for k,v in row.items() if k!='profile'}),flush=True)
    save()
