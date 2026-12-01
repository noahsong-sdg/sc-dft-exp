"""Coarse field/wave crossing reconnaissance with exact retained evidence reuse."""
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace, Transport, KAPPA


def main():
    root=Path(__file__).parent;output=root/'nb_search_023.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    inputs={name:json.loads((root/name).read_text()) for name in ['nb_reference_011.json','nb_modes_012.json']}
    parent=inputs['nb_reference_011.json'];retained=inputs['nb_modes_012.json']
    pins={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in inputs}
    sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ['nb_search_023.py','stability.py','response.f90']}
    if retained['seed_sha256']!=pins['nb_reference_011.json']:raise ValueError('Changed retained profile.')
    for item in inputs.values():
        for name in ['stability.py','response.f90']:
            if item['sources'][name]!=sources[name]:raise ValueError('Changed retained operator.')
    if [parent[key] for key in ['cells','grading','length','angles','frequencies','ratio','kappa0']] != [64,2,8,16,64,.2,KAPPA]:
        raise ValueError('Unexpected retained discretization.')
    low,high=parent['qs_bracket'];mid=(low+high)/2
    if retained['qs']!=low:raise ValueError('Unexpected retained wave state.')
    waves=[.015625,.03125,.0625,.125,.25,.5,1,2]
    result=dict(inputs=pins,sources=sources,settings={key:parent[key] for key in ['cells','grading','length','angles','frequencies','ratio','kappa0']},
        searched_waves=waves,qs_interval=[low,high],zero_field={},states=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        output.write_text(json.dumps(result,indent=2)+'\n')
    def timeout(signum,frame):raise TimeoutError('260-second field/wave search limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(260)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-nb-search-') as tmp:
            library=Path(tmp)/'response.so';libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=HalfSpace(Transport(library,16,64),64,8,.2,KAPPA,2)
            old_low=next(row for row in parent['trace'] if row['qs']==low)
            old_high=next(row for row in parent['trace'] if row['qs']==high)
            def signature(profile,wave):
                start=time.monotonic();sign,log=model.transport.signature(model.stability(profile,wave))
                return dict(sign=sign,logabs=log,wall_seconds=time.monotonic()-start)
            zero=dict(gap=np.full(65,model.bulk),q=np.zeros(65))
            cached={row['wave']:row for row in retained['modes']}
            baseline_path=root/'nb_search_023_failed.json';baselines=json.loads(baseline_path.read_text())
            if baselines['inputs']!=pins:raise ValueError('Changed baseline inputs.')
            for name in ['stability.py','response.f90']:
                if baselines['sources'][name]!=sources[name]:raise ValueError('Changed baseline operator.')
            result['baseline_receipt_sha256']=hashlib.sha256(baseline_path.read_bytes()).hexdigest()
            for wave in waves:
                if str(wave) in baselines['zero_field']:entry=dict(baselines['zero_field'][str(wave)],reused=True)
                elif wave in cached:entry=dict(cached[wave]['zero_field'],reused=True)
                else:entry=signature(zero,wave)
                result['zero_field'][str(wave)]=entry;save()
            for qs in [low,mid,high]:
                if qs==mid:
                    seed=np.array(old_low['state']);seed[64:]*=mid/low
                    solved=model.solve(mid,seed)
                    row=dict(qs=mid,field_bc0=solved['field'],field_bct=solved['field']/parent['bc_t_over_bc0'],
                        gap=solved['gap'].tolist(),q=solved['q'].tolist(),state=solved['state'].tolist(),history=solved['history'],modes=[])
                else:
                    original=old_low if qs==low else old_high
                    row={key:original[key] for key in ['qs','field_bc0','field_bct','gap','q','state','history']};row['modes']=[]
                result['states'].append(row);save();profile={key:np.array(row[key]) for key in ['gap','q']}
                if qs==mid:mode=dict(wave=0,**signature(profile,0))
                else:mode=dict(next(m for m in (old_low if qs==low else old_high)['modes'] if m['wave']==0),reused=True)
                row['modes'].append(mode);save()
                for wave in waves:
                    if qs==low and wave in cached:mode=dict(wave=wave,**cached[wave]['loaded'],reused=True)
                    else:mode=dict(wave=wave,**signature(profile,wave))
                    mode['relative_sign']=mode['sign']*result['zero_field'][str(wave)]['sign']
                    row['modes'].append(mode);save()
                print(json.dumps(dict(qs=qs,field_bc0=row['field_bc0'],signs=[(m['wave'],m['sign']) for m in row['modes']])),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:signal.alarm(0);save()
    if 'failure' in result:raise SystemExit(1)


if __name__=='__main__':main()
