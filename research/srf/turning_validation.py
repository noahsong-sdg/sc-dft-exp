"""Compare constrained k=0 zero modes to reconverged field turning points."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Transport, KAPPA


def main():
    root=Path(__file__).parent;output=root/'turning_validation.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic();source=root/'quadrature_validation.json'
    parent=json.loads(source.read_text())
    if hashlib.sha256((root/'response.f90').read_bytes()).hexdigest()!=parent['sources']['response.f90']:
        raise ValueError('Changed retained profile kernel.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['turning_validation.py','stability.py','response.f90']},cases=[])
    def save():
        result['wall_seconds']=time.monotonic()-started
        temporary=output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    def record(profile,tangent,qs):
        return dict(qs=float(qs),field=float(profile['field']),slope=tangent['field_slope'],
            interior_tangent_residual=tangent['interior_residual'],
            profile={key:np.asarray(profile[key]).tolist() for key in ['gap','q','state','history']})
    try:
        with tempfile.TemporaryDirectory(prefix='srf-turning-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            for old in parent['bare_nb']:
                if old['nmu'] not in [16,24]:continue
                model=HalfSpace(Transport(library,old['nmu'],64,azimuths=32),64,8,.2,KAPPA,2)
                profile={key:np.array(value) for key,value in old['profile'].items()}
                qs=old['qs'];tangent=model.branch_tangent(profile)
                row=dict(nmu=old['nmu'],azimuths=32,initial=record(profile,tangent,qs),differences=[],iterations=[])
                result['cases'].append(row);save()
                step=1e-4
                for offset in [-step,step]:
                    p=model.solve(qs+offset,profile['state'])
                    row['differences'].append(dict(qs=qs+offset,field=float(p['field']),
                        profile={key:np.asarray(p[key]).tolist() for key in ['gap','q','state','history']}));save()
                low,high=[entry['field'] for entry in row['differences']]
                row['finite_difference_slope']=(high-low)/(2*step)
                curvature=(high-2*float(profile['field'])+low)/step**2
                row['finite_difference_curvature']=curvature;save()
                if curvature>=0:raise ValueError('The sampled branch is not locally concave in field.')
                for _ in range(3):
                    if abs(tangent['field_slope'])<5e-8:break
                    target=qs-tangent['field_slope']/curvature
                    if not 1.49<target<1.55:raise ValueError('Local turning-point proposal left the stated study interval.')
                    profile=model.solve(target,profile['state']);qs=target
                    tangent=model.branch_tangent(profile)
                    row['iterations'].append(record(profile,tangent,qs));save()
                if abs(tangent['field_slope'])>=5e-8:raise ValueError('Local field-slope correction did not converge.')
                modes=model.eigenmodes(profile,0);i=int(np.argmin(np.abs(modes['values'])))
                value=modes['values'][i];vector=modes['vectors'][:,i]
                branch=np.r_[tangent['gap'][:-1],tangent['q'][:-1]]
                row['turning_point']=record(profile,tangent,qs)
                row['zero_mode']=dict(real=float(value.real),imag=float(value.imag),
                    branch_overlap=float(abs(np.vdot(vector,branch))/np.linalg.norm(branch)),
                    backward_error=float(modes['backward_errors'][i]),constraint_error=modes['constraint_error'],
                    smallest_singular=modes['smallest_singular'])
                save();print(json.dumps({k:row[k] for k in ['nmu','finite_difference_slope','finite_difference_curvature','zero_mode']}),flush=True)
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    if sys.argv[1:]==['--worker']:main()
    else:
        if Path(__file__).with_name('turning_validation.json').exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        raise SystemExit(run_with_deadline([sys.executable,str(Path(__file__).resolve()),'--worker'],1800))
