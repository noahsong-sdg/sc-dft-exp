"""Biorthogonal continuation pilot on three finite waves, not a global search."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Transport, KAPPA, biorthogonal_match, assess_mode_match


def audit():
    root=Path(__file__).parent;source=root/'mode_continuation.json'
    output=root/'mode_continuation_admission.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    raw=json.loads(source.read_text())
    if 'failure' in raw or [row['wave'] for row in raw['trace']]!=[.03125,.0625,.125]:
        raise ValueError('A complete successful three-wave pilot is required.')
    rows=[]
    for previous,current in zip(raw['trace'],raw['trace'][1:]):
        before=np.array(previous['values_real'])+1j*np.array(previous['values_imag'])
        after=np.array(current['values_real'])+1j*np.array(current['values_imag'])
        match=assess_mode_match(before,after,previous['index'],current['match']['scores'])
        rows.append(dict(wave=current['wave'],index=match['index'],contrast=match['contrast'],
            cluster=match['cluster'],previous_cluster=match['previous_cluster'],ambiguous=match['ambiguous']))
    accepted=all(not row['ambiguous'] for row in rows) and all(
        row['basis_condition']<=1e12 and row['biorthogonality_error']<=1e-8 for row in raw['trace'])
    result=dict(input=source.name,input_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['mode_continuation.py','stability.py']},matches=rows,
        pilot_admitted=accepted,scope='Only the saved finite-wave anchor and sampled steps; no k=0 connection, root order or global minimum.')
    temporary=output.with_suffix('.tmp');temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    print(json.dumps(result,indent=2))


def main():
    root=Path(__file__).parent;output=root/'mode_continuation.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'turning_validation.json';parent=json.loads(source.read_text())
    if hashlib.sha256((root/'response.f90').read_bytes()).hexdigest()!=parent['sources']['response.f90']:
        raise ValueError('Changed retained kernel.')
    old=next(row for row in parent['cases'] if row['nmu']==24);point=old['turning_point']
    if max(point['profile']['history'][-1],abs(point['slope']))>1e-8:
        raise ValueError('Unqualified retained field maximum.')
    started=time.monotonic()
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest()
                 for name in ['mode_continuation.py','stability.py','response.f90']},
        nmu=24,nphi=32,qs=point['qs'],field=point['field'],trace=[],
        anchor='Smallest-absolute pencil eigenvalue at the first finite wave; k=0 connection not assumed.')
    def save():
        result['wall_seconds']=time.monotonic()-started
        tmp=output.with_suffix('.tmp');tmp.write_text(json.dumps(result,indent=2)+'\n');tmp.replace(output)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-dual-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=30)
            model=HalfSpace(Transport(library,24,64,azimuths=32),64,8,.2,KAPPA,2)
            profile={key:np.array(value) for key,value in point['profile'].items()};previous=None;index=None
            for wave in [.03125,.0625,.125]:
                current=model.eigenmodes(profile,wave,duals=True)
                match=None if previous is None else biorthogonal_match(previous,current,index)
                chosen=int(np.argmin(np.abs(current['values']))) if match is None else match['index']
                value=current['values'][chosen]
                row=dict(wave=wave,index=chosen,value_real=float(value.real),value_imag=float(value.imag),
                    basis_condition=current['basis_condition'],biorthogonality_error=current['biorthogonality_error'],
                    backward_error=float(current['backward_errors'].max()),constraint_error=current['constraint_error'],
                    values_real=current['values'].real.tolist(),values_imag=current['values'].imag.tolist(),
                    vector_real=current['vectors'][:,chosen].real.tolist(),vector_imag=current['vectors'][:,chosen].imag.tolist(),
                    dual_real=current['dual_vectors'][:,chosen].real.tolist(),dual_imag=current['dual_vectors'][:,chosen].imag.tolist(),
                    match=None if match is None else dict(index=chosen,contrast=match['contrast'],
                        ambiguous=match['ambiguous'],scores=match['scores'].tolist()))
                result['trace'].append(row);save();print(json.dumps({k:row[k] for k in ['wave','index','value_real','basis_condition','biorthogonality_error']}),flush=True)
                if current['biorthogonality_error']>1e-8 or current['basis_condition']>1e12:
                    raise ValueError('Dual frame conditioning fails the stated pilot admission limits.')
                if match is not None and match['ambiguous']:
                    raise ValueError('Individual branch match ambiguous; refine or track the unresolved cluster.')
                previous=current;index=chosen
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error));raise
    finally:save()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit',action='store_true',help='Reassess saved match scores without native recomputation.')
    parser.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
    args=parser.parse_args()
    if args.audit:audit()
    elif args.worker:main()
    else:
        if Path(__file__).with_name('mode_continuation.json').exists():raise SystemExit('Existing receipt retained.')
        from stack_modes_025 import run_with_deadline
        raise SystemExit(run_with_deadline([sys.executable,str(Path(__file__).resolve()),'--worker'],1800))
