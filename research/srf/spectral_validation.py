"""Milestone-two constrained spectra; does not use determinant parity."""
import argparse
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
from gl_reference import GL
from bcs_reference import free_energy_field_ratio


def main(folds=False):
    root=Path(__file__).parent;output=root/('fold_wave_validation.json' if folds else 'spectral_validation.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic();source=root/('turning_validation.json' if folds else 'quadrature_validation.json')
    parent=json.loads(source.read_text())
    if hashlib.sha256((root/'response.f90').read_bytes()).hexdigest()!=parent['sources']['response.f90']:
        raise ValueError('Changed retained profile kernel.')
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
                 ['spectral_validation.py','stability.py','response.f90','gl_reference.py','bcs_reference.py']},
        bare_nb=[],near_tc=[],folds=folds)
    def save():
        result['wall_seconds']=time.monotonic()-started
        temporary=output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    def spectrum(model,profile,wave):
        modes=model.eigenmodes(profile,wave);values=modes['values'];vectors=modes['vectors']
        row=dict(wave=wave,values_real=values.real.tolist(),values_imag=values.imag.tolist(),
            backward_error=float(modes['backward_errors'].max()),constraint_error=modes['constraint_error'],
            mass_condition=modes['mass_condition'],smallest_singular=modes['smallest_singular'],
            lowest_vectors_real=vectors[:,:4].real.tolist(),lowest_vectors_imag=vectors[:,:4].imag.tolist())
        return row
    try:
        with tempfile.TemporaryDirectory(prefix='srf-spectrum-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            if folds:
                # Reuse only converged, kernel-matched field-maximum profiles.
                for old in parent['cases']:
                    point=old['turning_point']
                    if max(point['profile']['history'][-1],abs(point['slope']))>1e-8:
                        raise ValueError('Unqualified retained field maximum.')
                    model=HalfSpace(Transport(library,old['nmu'],64,azimuths=32),64,8,.2,KAPPA,2)
                    profile={key:np.array(value) for key,value in point['profile'].items()}
                    row=dict(nmu=old['nmu'],qs=point['qs'],field=point['field'],modes=[])
                    result['bare_nb'].append(row)
                    for wave in [.03125,.0625,.125]:
                        mode=spectrum(model,profile,wave);row['modes'].append(mode);save()
                        print('fold',old['nmu'],wave,mode['values_real'][:3],mode['values_imag'][:3],flush=True)
                return
            for old in parent['bare_nb']:
                model=HalfSpace(Transport(library,old['nmu'],64,azimuths=32),64,8,.2,KAPPA,2)
                profile={key:np.array(value) for key,value in old['profile'].items()}
                row=dict(nmu=old['nmu'],qs=old['qs'],field=old['profile']['field'],modes=[])
                result['bare_nb'].append(row)
                for wave in [0.,.0625]:
                    mode=spectrum(model,profile,wave);row['modes'].append(mode);save()
                    print('Nb',old['nmu'],wave,mode['values_real'][:3],mode['values_imag'][:3],flush=True)
            kappa_gl=26.578125
            for old in parent['near_tc']:
                if old['qs_gl']<.6:continue
                ratio=old['ratio'];scale=math.sqrt((1-ratio)/.02)
                xi_gl=old['qs_gl']/old['qs'];wave=10/(kappa_gl*xi_gl)
                model=HalfSpace(Transport(library,16,32,azimuths=32),128,1120/scale,
                    ratio,KAPPA*(120/32)**2*2.7,6)
                seed=np.array(old['profile']['state']);gl=GL(192,kappa_gl)
                for factor in [1.,1.02]:
                    qs=old['qs']*factor
                    profile={key:np.array(value) for key,value in old['profile'].items()} if factor==1 else model.solve(qs,seed)
                    reference=gl.solve(qs*xi_gl)
                    row=dict(ratio=ratio,qs=qs,qs_gl=qs*xi_gl,
                        field_bct=float(profile['field'])/free_energy_field_ratio(ratio,model.bulk),
                        gl_field_bct=reference['field'],gl_wave=10.,gl_eigenvalue=gl.eigenvalue(reference,10.),
                        profile={key:np.asarray(profile[key]).tolist() for key in ['gap','q','state','history','field']},
                        mode=spectrum(model,profile,wave))
                    result['near_tc'].append(row);save()
                    print('GL',ratio,qs,row['mode']['values_real'][:3],row['gl_eigenvalue'],flush=True)
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--folds',action='store_true',help='Check retained field maxima at three small finite waves.')
    parser.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
    args=parser.parse_args()
    if args.worker:main(args.folds)
    else:
        output='fold_wave_validation.json' if args.folds else 'spectral_validation.json'
        if Path(__file__).with_name(output).exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        command=[sys.executable,str(Path(__file__).resolve()),'--worker']
        if args.folds:command.append('--folds')
        raise SystemExit(run_with_deadline(command,1800))
