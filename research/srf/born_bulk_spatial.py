"""Fixed-state dirty bulk field check after the pointwise collision repair."""
import hashlib,json,math,subprocess,sys,tempfile,time
from pathlib import Path
import numpy as np
from stability import Transport,HalfSpace,KAPPA,bulk_gap
from dirty_bulk_reference import local_dirty_bulk
from usadel_reference import uniform

if __name__=='__main__':
    root=Path(__file__).parent;output=root/('born_bulk_spatial_refined.json' if '--refined' in sys.argv else 'born_bulk_spatial.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    tick=time.monotonic();result=dict(sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['response.f90','stability.py','born_sweep.py','dirty_bulk_reference.py',Path(__file__).name]},cases=[])
    def save():
        result['wall_seconds']=time.monotonic()-tick;output.write_text(json.dumps(result,indent=2)+'\n')
    gamma=math.pi/.06;kappa=KAPPA*3.75**2*2.7;ratio=.2*9.25/18
    result['settings']=dict(gamma=gamma,kappa=kappa,ratio=ratio,cells=32 if '--refined' in sys.argv else 16,grading=8 if '--refined' in sys.argv else 4,frequencies=16,angles=6,azimuths=12)
    result['usadel_matched_cutoff']=local_dirty_bulk(16,341)
    with tempfile.TemporaryDirectory(prefix='srf-bulk-spatial-') as tmp:
        library=Path(tmp)/'response.so';libs=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
            str(root/'response.f90'),'-o',str(library),*libs],check=True)
        wave=math.sqrt(12*320*.1)/math.pi;x=np.linspace(0,math.pi/wave,9);direction=np.cos(wave*x)
        transport=Transport(library,8,32,azimuths=16,gamma=320.)
        normal=transport.evaluate(np.full(9,.8),np.zeros(9),x[-1],film=True,coordinates=x)[2][:,:9]@direction
        parallel=transport.evaluate(np.full(9,.8),np.zeros(9),x[-1],wave=wave,film=True,coordinates=x)[2][:,:9].sum(axis=1)
        result['rotation_check']=dict(gamma=320.,cells=8,frequencies=32,normal=float(normal@direction/(direction@direction)),
            parallel=float(parallel.mean()),usadel=uniform(.8,0.,.2,320.,32,bulk_gap(.2),wave)['gap_tangent'])
        save()
        model=HalfSpace(Transport(library,6,16,azimuths=12,gamma=gamma),result['settings']['cells'],8*kappa*math.sqrt(1+2*gamma/math.pi),ratio,kappa,result['settings']['grading'])
        seed=None
        for qs in ([4.6] if '--refined' in sys.argv else [3.8,4.2,4.6]):
            row=dict(qs=qs);result['cases'].append(row);save()
            try:
                p=model.solve(qs,seed);seed=p['state'];row.update(field=p['field'],gap_surface=float(p['gap'][0]),history=p['history'])
                row['profile']={key:np.asarray(p[key]).tolist() for key in ['state','gap','q']};save()
                row['modes']={}
                for k in [.8,1.6]:
                    values=model.eigenmodes(p,k)['values'];real=values.real[abs(values.imag)<1e-8]
                    row['modes'][str(k)]=dict(value=float(min(real)),closest=float(min(abs(values))))
            except (RuntimeError,np.linalg.LinAlgError) as error:row['failure']=str(error)
            save();print(json.dumps({k:v for k,v in row.items() if k!='profile'}),flush=True)
    save()
