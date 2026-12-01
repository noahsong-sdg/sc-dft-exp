"""Milestone-one profile controls; no determinant-based stability acceptance."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Transport, KAPPA
from bcs_reference import free_energy_field_ratio
from gl_reference import GL


def main():
    root=Path(__file__).parent
    output=root/'quadrature_validation.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic()
    result={'sources':{name:hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ['quadrature_validation.py','response.f90','stability.py','gl_reference.py','bcs_reference.py']},
        'azimuths':32,'bare_nb':[],'near_tc':[],
        'acceptance':'Profile and quadrature controls only; instability convergence requires milestone two.'}
    def save():
        result['wall_seconds']=time.monotonic()-started
        temporary=output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    def record(profile):
        return {key:np.asarray(profile[key]).tolist() for key in ['gap','q','state','history','field']}
    try:
        with tempfile.TemporaryDirectory(prefix='srf-quadrature-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            source=root/'nb_upper_014.json';old=json.loads(source.read_text())
            result['seed_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
            seed=np.array(next(row for row in old['cases'] if row['label']=='angular')['state'])
            for nmu in [12,16,24]:
                model=HalfSpace(Transport(library,nmu,64,azimuths=32),64,8,.2,KAPPA,2)
                profile=model.solve(1.51875,seed);seed=profile['state']
                result['bare_nb'].append(dict(nmu=nmu,qs=1.51875,profile=record(profile)))
                save();print('bare Nb',nmu,profile['field'],flush=True)
            # Compare independently discretized GL backgrounds at matched physical Q.
            # xi_GL(T)/xi0 = (Delta0/kTc)*sqrt(7*zeta(3)/48)/sqrt(1-T/Tc).
            kappa_gl=26.578125
            for ratio in [.98,.99]:
                xi_gl=math.pi/math.exp(.5772156649015329)*math.sqrt(7*1.2020569031595943/48)/math.sqrt(1-ratio)
                scale=math.sqrt((1-ratio)/.02)
                model=HalfSpace(Transport(library,16,32,azimuths=32),128,1120/scale,
                    ratio,KAPPA*(120/32)**2*2.7,6)
                gl=GL(192,kappa_gl);seed=None
                for qs in [.08*scale,.13125*scale]:
                    profile=model.solve(qs,seed);seed=profile['state']
                    reference=gl.solve(qs*xi_gl)
                    field=profile['field']/free_energy_field_ratio(ratio,model.bulk)
                    result['near_tc'].append(dict(ratio=ratio,qs=qs,qs_gl=qs*xi_gl,
                        field_bct=field,gl_field_bct=reference['field'],
                        relative_field_difference=field/reference['field']-1,profile=record(profile)))
                    save();print('near Tc',ratio,qs,field,reference['field'],flush=True)
    except Exception as error:
        result['failure']={'type':type(error).__name__,'message':str(error)}
        raise
    finally:save()


if __name__=='__main__':
    if sys.argv[1:]==['--worker']:main()
    else:
        output=Path(__file__).with_name('quadrature_validation.json')
        if output.exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        raise SystemExit(run_with_deadline([sys.executable,str(Path(__file__).resolve()),'--worker'],1800))
